#!/usr/bin/env python3
"""Check a concept graph and build its HTML fragment for the visualize skill.

Usage: concept_graph.py <graph.json> <fragment.html>

The graph format is in ../concept-graph.md. The script prints every rule the
graph breaks and exits with status 1, or writes the fragment and prints its path.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "concept-graph.html"
PLACEHOLDER = "__GRAPH_DATA__"

MIN_NODES = 6
MAX_NODES = 20
MAX_TITLE = 60
MAX_NAME = 32
MIN_TEXT = 20
MAX_TEXT = 180
MAX_RELATION = 40
ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def is_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def check(graph: object) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the graph."""
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(graph, dict):
        return ["The top level must be an object with title, focus, nodes, and edges."], warnings

    title = graph.get("title")
    if not is_text(title):
        errors.append("title: give a short title.")
    elif len(title) > MAX_TITLE:
        errors.append(f"title: {len(title)} characters; the limit is {MAX_TITLE}.")

    nodes = graph.get("nodes")
    edges = graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        errors.append("nodes and edges must be lists.")
        return errors, warnings

    if not MIN_NODES <= len(nodes) <= MAX_NODES:
        errors.append(
            f"nodes: {len(nodes)} nodes; a concept graph has {MIN_NODES} to {MAX_NODES}. "
            "With fewer, use Mermaid or prose. With more, narrow the subject."
        )

    ids: set[str] = set()
    names: set[str] = set()
    for position, node in enumerate(nodes):
        where = f"nodes[{position}]"
        if not isinstance(node, dict):
            errors.append(f"{where}: must be an object with id, name, and text.")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not ID_PATTERN.match(node_id):
            errors.append(f"{where}.id: use lowercase words joined by hyphens.")
        elif node_id in ids:
            errors.append(f"{where}.id: '{node_id}' is used twice.")
        else:
            ids.add(node_id)
            where = f"node '{node_id}'"
        name = node.get("name")
        if not is_text(name):
            errors.append(f"{where}.name: give the term.")
        else:
            if len(name) > MAX_NAME:
                errors.append(f"{where}.name: {len(name)} characters; the limit is {MAX_NAME}.")
            if name.lower() in names:
                errors.append(f"{where}.name: '{name}' is used twice.")
            names.add(name.lower())
        text = node.get("text")
        if not is_text(text):
            errors.append(f"{where}.text: give the explanation.")
        elif not MIN_TEXT <= len(text) <= MAX_TEXT:
            errors.append(
                f"{where}.text: {len(text)} characters; write {MIN_TEXT} to {MAX_TEXT}."
            )

    focus = graph.get("focus")
    if focus not in ids:
        errors.append("focus: must be the id of the subject node.")

    pairs: set[frozenset[str]] = set()
    links: dict[str, set[str]] = {node_id: set() for node_id in ids}
    for position, edge in enumerate(edges):
        where = f"edges[{position}]"
        if not isinstance(edge, dict):
            errors.append(f"{where}: must be an object with from, to, and relation.")
            continue
        start, end = edge.get("from"), edge.get("to")
        relation = edge.get("relation")
        if not is_text(relation):
            errors.append(f"{where}.relation: give the verb phrase that joins the two terms.")
        elif len(relation) > MAX_RELATION:
            errors.append(
                f"{where}.relation: {len(relation)} characters; the limit is {MAX_RELATION}."
            )
        if start not in ids or end not in ids:
            errors.append(f"{where}: from and to must be node ids.")
            continue
        if start == end:
            errors.append(f"{where}: a node cannot relate to itself.")
            continue
        pair = frozenset((start, end))
        if pair in pairs:
            errors.append(
                f"{where}: '{start}' and '{end}' already have an edge. Keep one edge for each pair."
            )
            continue
        pairs.add(pair)
        links[start].add(end)
        links[end].add(start)

    if ids and focus in ids:
        reached = {focus}
        queue = [focus]
        while queue:
            for neighbor in links[queue.pop()]:
                if neighbor not in reached:
                    reached.add(neighbor)
                    queue.append(neighbor)
        for node_id in sorted(ids - reached):
            errors.append(f"node '{node_id}': no path of edges joins it to the focus.")

    if not errors and len(pairs) == len(ids) - 1:
        warnings.append(
            "The graph is a tree: no cross-links. If the subject has true cross-links, "
            "add them. If it has none, a Mermaid tree is the smaller view."
        )

    return errors, warnings


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    source, target = Path(argv[1]), Path(argv[2])
    try:
        graph = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"Cannot read {source}: {error}", file=sys.stderr)
        return 1

    errors, warnings = check(graph)
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    payload = {
        "title": graph["title"],
        "focus": graph["focus"],
        "nodes": [
            {"id": node["id"], "name": node["name"].strip(), "text": node["text"].strip()}
            for node in graph["nodes"]
        ],
        "edges": [
            {"from": edge["from"], "to": edge["to"], "relation": edge["relation"].strip()}
            for edge in graph["edges"]
        ],
    }
    # "</" must not appear inside the script element that carries the data.
    encoded = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        print(f"{TEMPLATE} must contain {PLACEHOLDER} exactly once.", file=sys.stderr)
        return 1
    target.write_text(template.replace(PLACEHOLDER, encoded), encoding="utf-8")
    print(target.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
