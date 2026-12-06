# Counting Inversions and Runtime Experiments

**Python · CCOM 4006 · 2024 · University of Puerto Rico at Arecibo**

Divide-and-conquer inversion counting and timing experiments on generated arrays.

## Source and usage

- [count_inversions.py](count_inversions.py)
- Run `python count_inversions.py` and select a menu option. Use the included `sample.txt` for file input (one integer per line). Press Ctrl+C to exit.

## Status

Historical undergraduate coursework. Original program logic retained; comments and blank lines condensed. Not comprehensively tested.

**Known limitations:** recursive calls do not return sorted halves to the merge step, and equal values may be counted as inversions. The program can produce incorrect counts for some inputs.
