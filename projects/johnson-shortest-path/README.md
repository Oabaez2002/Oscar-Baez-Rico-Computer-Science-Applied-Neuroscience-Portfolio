# Johnson’s Algorithm

**Python · CCOM 4006 · 2024 · University of Puerto Rico at Arecibo**

All-pairs shortest paths on weighted directed graphs using Bellman–Ford reweighting and repeated Dijkstra searches. Includes a negative-cycle check.

## Implementation notes

The original program uses an adjacency list and an interactive-free sample graph input. The graph loader omits vertices that have no outgoing edges; such graphs can raise a `KeyError`.

## Status

Historical undergraduate coursework. Source-code publication is pending; the implementation has not been comprehensively tested.
