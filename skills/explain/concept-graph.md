# Concept graph

A concept graph is a network of the terms that a subject is built from. Each node is one term with its explanation. Each edge is one relation between two terms. The user selects a node to read its explanation and its relations. The user can move each node.

The graph closes the **inferential distance**: the explanation steps between the **common ground** (what the user knows now) and the subject.

## Steps

1. Find the common ground. Use the conversation and `GLOSSARY.md`. When they do not show it, assume the knowledge that the user's role gives, and tell the user that assumption in one sentence. Terms in the common ground need no node.

2. Write the subject as the first node. Its id is the `focus`. A `name` has 32 characters at most.

3. Unpack each node. Write its `text` in one or two sentences, 180 characters at most. A term that the same `text` explains needs no node. For each term in that text that is outside the common ground, add a node for the term or use a simpler word. Unpack the new nodes the same way.

   Done when every `text` uses only common-ground words and the names of other nodes, and the graph has 6 to 20 nodes. With more than 20, narrow the subject. With fewer than 6, return to `SKILL.md` and use Mermaid or prose.

4. Relate the nodes. Add one edge for each relation that you can state as a fact. Write `relation` as a verb phrase of 40 characters at most, so that `from.name` + `relation` + `to.name` reads as a sentence: "Chunking lowers Cognitive load". Give each pair of nodes one edge at most. Include the cross-links between branches: a cross-link is the information that a tree hides.

   Done when a path of edges joins every node to the focus, and each edge is true for the subject.

5. Write the graph as JSON, then build the fragment:

   ```json
   {
     "title": "How a hash table stores keys",
     "focus": "hash-table",
     "nodes": [
       { "id": "hash-table", "name": "Hash table", "text": "An array of buckets. A hash function selects the bucket for each key." },
       { "id": "hash-function", "name": "Hash function", "text": "A function that changes a key into a number of fixed size." }
     ],
     "edges": [
       { "from": "hash-table", "to": "hash-function", "relation": "finds a bucket with a" }
     ]
   }
   ```

   ```
   Bash(python3 <skill-dir>/scripts/concept_graph.py path/to/graph.json path/to/explain-{description}.html)
   ```

   The script writes an HTML fragment for the `visualize` skill. It reports each rule that the graph breaks. Correct the graph until the script prints the path of the fragment. A tree warning means the graph has no cross-links: add the true cross-links, or return to `SKILL.md` and use a Mermaid tree.

6. Show the fragment with the `visualize` skill. Load that skill and apply its inline HTML output contract to the fragment as written: wrap, preview at widths 728 and 390, render.

   Done when each preview has an empty `consoleMessages` list, labels that do not touch each other, and the focus node selected.

7. Below the graph, write two sentences. First, the reading order: the two or three nodes to select next, in order, from the term nearest the common ground toward the subject. Second, the controls: select a node to read it, drag a node to move it.
