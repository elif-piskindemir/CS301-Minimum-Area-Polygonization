# Member 2 — Heuristic Algorithm

## 2.2 Heuristic Algorithm

### 2.2.1 Overview

Our deterministic heuristic consists of a greedy construction phase followed by a bounded local search. It is inspired by the greedy insertion and vertex-relocation approach of Crombez, da Fonseca, and Gerard [1], but is a simplified independent implementation designed for the coursework. It uses the minimum-area objective only.

The input consists of at least three distinct points that are not all collinear. The generator in the project produces integer coordinates in general position (no three collinear points). The algorithm returns a cyclic ordering of the points and the absolute area calculated using the shoelace formula; the last-to-first edge is implicit.

The greedy phase selects the lexicographically smallest point p, its nearest neighbor q, and a noncollinear point r minimizing the sum of its distances to p and q. The initial triangle is oriented counterclockwise. Remaining points are processed in increasing distance from p, breaking ties lexicographically. For each point v, the algorithm evaluates all current edges (a,b) using the cost

    cost(a,b,v) = ΔA + αD [d(a,v) + d(v,b) - d(a,b)]

where ΔA is the signed change in area, d is Euclidean distance, D is the bounding-box diagonal, and α defaults to 1/90. Scaling the length penalty by D makes the area and length contributions comparable across coordinate scales. Candidates with nonpositive resulting signed area are discarded. The remaining candidates are tried in ascending cost order, accepting the first whose new edges do not cause an intersection or overlap. Unlike the global point-edge candidate search in [1], we fix one uninserted point per iteration. If no insertion for that point is possible, we construct a complete simple polygon by angular sorting around an extreme input point, reversing the order of points on the final ray to prevent an overlapping closing edge.

Local search removes a vertex v between prev and next and reinserts it into a different existing edge (a,b). A prospective move replaces three edges with three others. The signed area change is computed from the corresponding cross products. To avoid unnecessary intersection checks, we first check whether the edge (prev,next) conflicts with too many remaining edges to admit a valid relocation. Moves are ranked by negative area change; at most the 256 most promising candidates per iteration are tested for simplicity. An accepted move strictly decreases the positive area. The procedure terminates after at most 10 accepted moves, or if none of the tested candidates improves the current solution. These limits may be overridden by arguments, but they must be kept fixed across comparable experiments.

The algorithm is a heuristic. No constant approximation ratio is claimed; the quality experiments in Section 6 compare the result with the exact solution.

### 2.2.2 Pseudocode

    HEURISTIC(points, alpha, K, C):
        P ← GREEDY(points, alpha)
        P ← LOCAL_SEARCH(P, K, C)
        RETURN P, AREA(P)

    GREEDY(points, alpha):
        validate input
        choose initial noncollinear triangle P and orient CCW
        sort remaining points by distance to the initial anchor
        FOR each remaining point v:
            compute cost and signed area change for every edge of P
            examine candidates by ascending cost
            insert v into the first feasible edge
            IF no feasible edge exists:
                RETURN ANGULAR_POLYGON(points)
        RETURN P

    LOCAL_SEARCH(P, K, C):
        validate P and orient CCW
        REPEAT at most K times:
            compute improving relocations using signed area changes
            skip relocations that cannot have a feasible reconnecting edge
            select at most C moves with greatest area reduction
            FOR each selected move, best first:
                IF the new edges preserve simplicity AND area decreases:
                    apply the move
                    BREAK
            IF no move is accepted:
                BREAK
        RETURN P

## 3.2 Heuristic Algorithm Analysis

### 3.2.1 Correctness Analysis

**Claim.** For distinct non-all-collinear input points with exact integer geometry, the algorithm returns a simple positive-area polygon containing each input point exactly once.

**Greedy construction.** The initial noncollinear triangle is simple and contains three distinct input points. Assume the current partial polygon is simple. Each accepted insertion replaces only edge (a,b) by (a,v) and (v,b), with v not previously in the polygon. All intersections involving either new edge are checked, including collinear overlaps; existing edges do not change. The resulting polygon is simple and contains exactly one additional input point. Its signed area stays positive. By induction, if construction completes, the resulting polygon contains every point exactly once.

**Fallback.** Let p be the leftmost point, breaking ties by the lowest y-coordinate. Every other point lies in a half-plane relative to p. Angular sorting joins consecutive rays by segments lying in their respective angular wedges, whose interiors are disjoint. Points on the same ray are visited in increasing distance, except the final ray, which is visited in decreasing distance before returning to p; this prevents overlaps along the closing edge. Because the input is not all collinear, the resulting polygon has positive area. Every input point occurs once. Thus greedy failure still yields a feasible polygon.

**Local search.** Each move removes and reinserts exactly the same vertex, so the input vertex set and cardinality are retained. Unchanged edges were already nonintersecting and all introduced edges are tested against each other and unchanged edges. We accept only moves with a strictly smaller positive area. Therefore every accepted move preserves feasibility, and the final polygon is valid and no larger in area than the initial solution. The loop has a finite iteration bound. This proof establishes feasibility, not optimality.

### 3.2.2 Time Complexity

Let n be the number of input points, K the maximum number of local search iterations and C the candidate-check limit.

- Initial triangle selection is O(n), and sorting the uninserted points is O(n log n).
- At a greedy iteration with m vertices, constructing scores is O(m), sorting is O(m log m), and testing at most m candidates against m existing edges is O(m²). Summing over m = 3,...,n-1 yields O(n³). The fallback costs O(n log n).
- Local search initially verifies simplicity in O(n²). Per iteration, the reconnecting-edge screening and enumeration take O(n²). Selecting the smallest C entries from at most O(n²) candidates takes O(n² log(C+1)) for fixed C using a heap; checking at most C moves, each against O(n) edges, takes O(Cn) when C does not exceed the number of candidates.
- Overall worst-case time is O(n³ + K[n² log(C+1) + Cn]). With fixed K=10 and C=256, the bound is O(n³). This is an upper bound, not a claim that every input needs cubic time.

### 3.2.3 Space Complexity

The greedy phase stores the polygon, remaining points and one iteration's candidates, using O(n) additional space. Local search stores up to O(n²) candidate relocations and O(n) edges, so the overall auxiliary space is O(n²).

## 7. Experimental Analysis of the Correctness of the Implementation (Functional Testing)

The functional suite uses boundary-value cases, invalid-input equivalence classes, deterministic regression cases, seeded randomized cases, and a forced fallback test. It checks preservation of the vertex set and cardinality, simplicity, positive area, shoelace consistency, non-increasing area during optimization, and deterministic behavior without mutating the input.

| Test | Expected outcome | Observed |
|---|---|---|
| Triangle | Area = 6 | Pass |
| Square | Area = 16 | Pass |
| Square plus interior point | Area = 12 | Pass |
| Partially collinear input | Simple positive-area polygon | Pass |
| Seeded random instances (5–100 points) | Valid result; final area does not exceed greedy area | Pass |
| Forced greedy failure | Valid angular fallback | Pass |
| Known improvable initial polygon | Strictly reduced area | Pass |
| Zero local search iterations | Greedy result preserved | Pass |
| Invalid inputs | ValueError for too few, duplicated, all-collinear, and non-finite points | Pass |
| Repeated invocation | Same result and input remains unchanged | Pass |
| Self-intersecting local-search input | ValueError | Pass |

The 11 tests passed in the standalone implementation using Python's unittest runner. The suite can also be run using pytest after repository integration. These tests provide evidence of functional correctness on the selected cases, not an exhaustive proof of implementation correctness. Sections 5 and 6 must report separate performance and quality experiments performed by the responsible members.

## Reference

[1] L. Crombez, G. D. da Fonseca, and Y. Gerard, “Greedy and Local Search Heuristics to Build Area-Optimal Polygons,” ACM Journal of Experimental Algorithmics, vol. 27, 2022. https://doi.org/10.1145/3503999. Preprint: https://arxiv.org/abs/2106.14728.
