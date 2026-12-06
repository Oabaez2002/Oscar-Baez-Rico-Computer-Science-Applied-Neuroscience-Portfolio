# Johnson’s Algorithm

**Python · CCOM 4006 · 2024 · University of Puerto Rico at Arecibo**

All-pairs shortest paths on weighted directed graphs using Bellman–Ford reweighting and repeated Dijkstra searches. Includes a negative-cycle check.

## Source and usage

- [johnson.py](johnson.py)
- Run `python johnson.py` in this directory with the included synthetic graph.

## Status

Historical undergraduate coursework. Original program logic retained; comments and blank lines condensed. Not comprehensively tested.

**Known limitation:** the graph loader omits vertices that have no outgoing edges; such graphs can raise a `KeyError`. The included example has outgoing edges for every vertex.
