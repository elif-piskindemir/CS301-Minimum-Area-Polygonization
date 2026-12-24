## 8. Discussion

The brute force algorithm guarantees an optimal solution, but its factorial growth limits its use to small point sets. The heuristic algorithm provides a faster alternative through greedy insertion and local search.

The heuristic processed 1,000 points in approximately 4.22 seconds on average. All seven input sizes satisfied the confidence interval requirement. In the quality experiments, the heuristic found the optimal solution in 92.5% of the 120 tested instances.

The theoretical worst-case time complexity of the heuristic is O(n³), while the experimental runtime model showed a growth rate proportional to n^1.6399. This difference is expected because the theoretical analysis considers the worst case, whereas the experiments measure performance on randomly generated inputs.

The main limitation of the quality experiments is that the optimal solution could only be calculated for small point sets. Additionally, the generated inputs contain no collinear triples. Different point distributions may affect the performance and solution quality.

The results show that the heuristic is a practical alternative to brute force for larger inputs, although it does not guarantee an optimal solution.