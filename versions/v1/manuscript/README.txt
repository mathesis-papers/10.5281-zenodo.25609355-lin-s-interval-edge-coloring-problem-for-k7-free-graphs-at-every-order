Lin's interval edge-coloring problem for K7-free graphs at every order
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
All references and equations are in note.tex.

Theorem 1 corresponds to IntervalColoring.isGreatest_cliqueFree_seven_all_orders
at https://github.com/the-omega-institute/trureturing/blob/2d7c6bf35376f20166b105de3cfd02fb14e2f369/D5/S3/Combinatorics/Graph/EdgeColouring/IntervalColoring/CliqueFreeSixAllOrders.lean
Section 5 links the definitions and the result for multiples of three.
The series calculation, connectivity, Corollary 2 and Proposition 3 have written proofs.

Run python3 check.py with Python 3.9 or newer and assertions enabled.
Each list entry is one color class, in increasing order starting at 1.
The checker constructs maximum-span witnesses for n = 2,...,302 and
computes the floor in Section 2 by rational arithmetic. It then constructs
a witness for every span allowed by Corollary 2 at n = 2,...,60 and every
bound b = 1,...,n. It checks simple edges, the full palette, distinct
consecutive colors at each vertex, the class size bound, connectivity
and absence of a seven-vertex clique. For all these parameters satisfying
2 <= w <= n-1, it also checks the tree in Proposition 3 with m = n-1.
The tree must have n-1 edges, maximum degree at most three and exactly
two leaves for even w or max(2, n-b*(w-1)) leaves for odd w.
These tests examine the constructed witnesses. The all-order bounds
and minimality of the leaf count follow from the proofs in the note.

Expected output
All 301 maximum-span colorings at orders 2 through 302 attain the rounded bound.
Checked 108984 connected colorings for orders 2 through 60 and caps 1 through n.
Checked leaf counts and degree bounds for 65351 trees at orders 3 through 60.
