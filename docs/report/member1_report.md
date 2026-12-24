# Member 1 — Problem Description, Brute Force and Quality Analysis

## 1. Problem Description

### 1.1 Overview

The Minimum Area Polygonization problem aims to construct a simple polygon with the smallest possible enclosed area from a given set of points in a two-dimensional plane. Every input point must be used as a vertex exactly once, and polygon edges must not intersect except at the common endpoints of consecutive edges.

Different orderings of the same points may produce polygons with different areas. The main challenge is finding the vertex ordering that minimizes the enclosed area while maintaining a valid polygon.

### 1.2 Decision Problem

Given a set of n distinct integer-coordinate points in a two-dimensional plane and a nonnegative rational area threshold K, determine whether there exists a simple polygon that uses all the given points exactly once and has an enclosed area less than or equal to K.

The answer to this decision problem is either Yes or No.

### 1.3 Optimization Problem

The objective is to find a valid ordering of all input points that produces a simple polygon with the minimum possible area.

The area of a polygon is calculated using the shoelace formula:

    A(P) = (1/2) × |Σ (xi × yi+1 − xi+1 × yi)|

where (xi, yi) represents the coordinates of the ith vertex, and the vertex following the last vertex is the first vertex.

Among all valid polygonizations, the polygon with the smallest area is selected as the optimal solution.

### 1.4 Example Illustration

Consider the following five points:

- A = (0, 0)
- B = (6, 0)
- C = (6, 6)
- D = (0, 6)
- E = (2, 1)

Two possible polygonizations are:

| Polygon | Vertex Order | Area |
|---|---|---:|
| Polygon 1 | A → E → B → C → D → A | 33 |
| Polygon 2 | A → B → C → E → D → A | 21 |

Both polygons use every input point exactly once and satisfy the simplicity constraint. However, Polygon 2 has a smaller enclosed area.

The brute force algorithm confirms that 21 is the minimum possible area for this example. This illustrates how changing the vertex ordering affects the area of a polygon.

### 1.5 Real World Applications

Minimum Area Polygonization is a computational geometry problem that can be relevant to geographic information systems, spatial modeling, and geometric shape representation.

For example, when constructing a region using a set of required points, minimizing the enclosed area may be useful when reducing spatial coverage is an objective.

However, real-world applications may require additional constraints to ensure realistic boundaries.

### 1.6 Hardness of the Problem

**Theorem.** The general Minimum Area Polygonization optimization problem is NP-hard, and its decision version with integer-coordinate points and a rational threshold is NP-complete.

Fekete [2] proved that the GRID-EMPTY polygonization problem is NP-complete. According to Pick's theorem, a simple polygon with n given lattice vertices contains no additional lattice points on its boundary or in its interior exactly when its area is n/2 − 1.

Therefore, the GRID-EMPTY problem can be expressed as a minimum area decision problem using this area threshold.

The decision version also belongs to NP because a proposed polygon ordering can be verified in polynomial time by checking vertex membership, edge intersections, and the area threshold.

Consequently, the general decision problem is NP-complete, and the corresponding optimization problem is NP-hard.

This computational difficulty motivates the use of heuristic algorithms for larger problem instances. Although our experimental generator produces points in general position, the hardness result stated here concerns the general problem.

## 2.1 Brute Force Algorithm

### 2.1.1 Overview

Our exact algorithm uses exhaustive search to examine possible polygonizations of the input points.

The algorithm fixes the first input point and generates permutations of the remaining n − 1 points. Fixing the first point prevents equivalent polygonizations from being examined multiple times due to cyclic rotations.

Additionally, a polygon and its reversed ordering represent the same geometric boundary. Therefore, one of the two traversal directions is skipped.

For each remaining candidate, the algorithm checks whether the polygon is simple using geometric intersection tests. Invalid polygonizations are discarded. For valid polygonizations, the area is calculated using the shoelace formula.

The algorithm stores the candidate with the smallest area encountered during the search and returns it after all candidates have been examined.

The implementation compares doubled polygon areas using integer arithmetic to avoid unnecessary floating-point calculations.

The following geometry helper functions are used:

- orientation: determines the relative orientation of three points.
- on_segment: checks whether a point lies on a line segment.
- segments_intersect: detects intersections between two line segments.
- double_area: calculates twice the unsigned polygon area.
- polygon_area: calculates the unsigned polygon area.
- is_simple_polygon: checks whether a polygon satisfies the simplicity constraints.

Unlike the heuristic approach, brute force guarantees an optimal result for feasible inputs. However, its factorial search space makes it computationally expensive for large instances.

### 2.1.2 Pseudocode

    BRUTE_FORCE(points):
        validate input
        fix the first input point
        best_polygon ← NONE
        best_area2 ← INFINITY

        FOR each permutation q of the remaining point indices:
            IF q[first] > q[last]:
                CONTINUE

            candidate ← first point followed by q

            IF IS_SIMPLE_POLYGON(candidate):
                area2 ← DOUBLE_AREA(candidate)

                IF area2 < best_area2:
                    best_area2 ← area2
                    best_polygon ← candidate

        IF best_polygon is NONE:
            REPORT infeasible input

        RETURN best_polygon, best_area2 / 2

## 3.1 Brute Force Algorithm Analysis

### 3.1.1 Correctness Analysis

**Claim.** Given a feasible set of distinct integer-coordinate input points, the brute force algorithm returns a simple polygon with the minimum possible area.

**Proof.** Every feasible polygon can be represented as an ordering of the input vertices.

Fixing the first input vertex does not eliminate any geometrically distinct polygon because every polygon can be cyclically rotated to start at that vertex without changing its boundary or area.

Similarly, reversing a polygon's vertex ordering does not change its enclosed area. Therefore, skipping one of the two traversal directions does not eliminate any distinct geometric solution.

The algorithm examines a representation of every feasible polygon and rejects candidates that violate the simplicity constraints.

For each accepted candidate, the shoelace formula calculates its area. The minimum area and its corresponding polygon are updated whenever a better solution is found.

Suppose the returned polygon is not optimal. Then another feasible polygon with a smaller area must exist. Since the algorithm examines every distinct feasible polygon, this smaller polygon would have been considered and would have replaced the recorded solution.

This contradicts the assumption that the returned polygon is not optimal.

Therefore, the brute force algorithm returns an optimal solution.

### 3.1.2 Time Complexity

Let n represent the number of input points.

Fixing the first point reduces the number of generated permutations from n! to (n − 1)!.

Eliminating reversed polygonizations leaves (n − 1)! / 2 candidates for full validation.

For each candidate:

- Constructing the polygon requires O(n) time.
- Checking polygon simplicity requires at most O(n²) edge intersection operations.
- Calculating the area using the shoelace formula requires O(n) time.

Therefore, the overall worst-case time complexity is bounded by:

    O(n² × (n − 1)!)

This is a worst-case upper bound under the unit-cost arithmetic model. Some invalid candidates are rejected early, so not every candidate requires a quadratic number of operations.

For example:

| Number of Points (n) | Candidate Polygonizations |
|---:|---:|
| 4 | 3 |
| 5 | 12 |
| 6 | 60 |
| 8 | 2,520 |
| 10 | 181,440 |

The number of candidate polygonizations grows factorially, which makes brute force unsuitable for large problem instances.

### 3.1.3 Space Complexity

The algorithm generates permutations one at a time instead of storing all possible permutations simultaneously.

It stores the input points, current candidate polygon, best polygon, permutation iterator state, and temporary geometry data.

Each of these requires at most O(n) space. Therefore, the overall auxiliary space complexity is:

    O(n)

## 6. Experimental Analysis of the Quality

### 6.1 Experimental Methodology

The purpose of the quality experiments is to evaluate how close the heuristic algorithm's solutions are to the optimal solutions obtained by brute force.

Six different input sizes were considered:

    n = 3, 4, 5, 6, 7, 8

For each input size, 20 random instances were generated using the project's random instance generator. A fixed seed of 42 was used to derive reproducible instance seeds.

Both algorithms were executed using the same input points for each instance.

The heuristic used its default parameters: alpha = 1/90, a maximum of 10 local search iterations, and a candidate limit of 256.

Before comparing the areas, both solutions were checked to ensure that they contained every input point exactly once and formed simple polygons. Their areas were independently recalculated using the shoelace formula.

A total of 120 experiments were successfully completed.

### 6.2 Quality Metrics

Since Minimum Area Polygonization is a minimization problem, the observed area ratio was calculated as:

    R = Heuristic Area / Optimal Area

An area ratio of 1 indicates that the heuristic found an optimal solution.

Values greater than 1 indicate that the heuristic produced a larger polygon area than the exact solution.

The relative percentage gap was calculated as:

    Relative Gap (%) = (R − 1) × 100

The percentage of instances in which the heuristic achieved the exact optimal area was also recorded.

These measurements represent empirical solution quality rather than a theoretical approximation guarantee.

### 6.3 Experimental Results

| Input Size | Trials | Mean Ratio | Maximum Ratio | Mean Gap (%) | Optimal Rate (%) |
|---:|---:|---:|---:|---:|---:|
| 3 | 20 | 1.0000 | 1.0000 | 0.00 | 100 |
| 4 | 20 | 1.0000 | 1.0000 | 0.00 | 100 |
| 5 | 20 | 1.0074 | 1.1473 | 0.74 | 95 |
| 6 | 20 | 1.0428 | 1.8562 | 4.28 | 95 |
| 7 | 20 | 1.0268 | 1.3780 | 2.68 | 90 |
| 8 | 20 | 1.0412 | 1.2517 | 4.12 | 75 |

The heuristic achieved the optimal solution in 111 out of the 120 experiments, corresponding to an overall optimal solution rate of 92.5%.

Across all experiments, the mean area ratio was approximately 1.0197. Therefore, the heuristic's polygon area was, on average, approximately 1.97% larger than the optimal area.

The median observed ratio was 1.0 for every tested input size.

Figure: Heuristic Solution Quality — results/plots/quality_ratio.png

The figure compares the mean and maximum observed area ratios for each input size against the optimal benchmark of 1.0.

### 6.4 Analysis and Discussion

The results demonstrate that the heuristic algorithm performed well on the tested random instances.

For input sizes of three and four points, the heuristic achieved the optimal solution in every experiment.

As the number of input points increased, the percentage of optimal solutions generally decreased. The optimal solution rate reached 75% for eight-point instances.

The largest observed ratio was 1.8562 for an instance with six points. In this case, the heuristic produced an area approximately 85.62% larger than the optimal area.

This demonstrates that although the heuristic performs well on average, certain input configurations may lead to significantly worse solutions.

The mean area ratio did not increase monotonically with input size. This suggests that solution quality depends not only on the number of points but also on their geometric configuration.

Overall, the heuristic achieved near-optimal results on average for the tested inputs. However, these experimental findings do not establish a theoretical approximation bound or guarantee similar performance on larger or differently distributed instances.

The complete experimental data and summary statistics are provided in:

- results/quality_raw.csv
- results/quality_results.csv
- results/plots/quality_ratio.png

## Reference

[2] S. P. Fekete, “On Simple Polygonalizations with Optimal Area,” Discrete & Computational Geometry, vol. 23, pp. 73–110, 2000. https://doi.org/10.1007/s004549910005