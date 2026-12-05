# CMPS 2200 Assignment 6
## Answers

**Name:**__Srikanya Balaji Garuda_______________________


Place all written answers from `assignment-06.md` here for easier grading.


**1. Shortest shortest paths**

- **1b. (2 pts)** Work and span of `shortest_shortest_path`
Work = $O(|E| \log |V|)$
Span = $O(|E| \log |V|)$

**3. Improving Dijkstra**

- **3a. (4 pts)** What is the maximum
depth of a $d$-ary heap?

Each level can contain around d times as many elements as the previous level.
Depth = $O(log |V|/\log d)$


- **3b. (4 pts)** What is the work done by
`delete-min` and `insert` operations in a $d$-ary heap?

Insert work: $O(\log_d \V\)$
Delete-min work: $O(d \log_d |V|)$

- **3c. (5 pts)** What is the work done by Dijkstra's algorithm using a $d$-ary heap?

$O(|V|)$ delete-min operations and $O(|E|)$ insert operations

Work: $O(|V| d \log_d |V| + |E| \log_d |V|)$

- **3d. (6 pts)** What value of $d$ yields an overall running time of $O(|E|)$?

$|E| = |V|^(1+epsilon)$, where 0 < epsilon < 1.

Choose $d = |V|^epsilon$. Then

$|V|d = |V| * |V|^epsilon = |V|^(1+epsilon) = |E|$

$log_d |V| = \log(|V|) / \log(|V|^epsilon) = 1/epsilon$

epsilon is a fixed positive constant, so $\log_d |V|$ is constant.

Substitute

$O((|V|d + |E|) \log_d |V|) = O(|E|)$.

then, choosing $d = |V|^epsilon yields O(|E|)$ work

**4. Spanning trees**

- **4a. (3 pts)** Is a solution to MST guaranteed to be a solution to MMET?

Yes. Suppose an MST has a maximum edge weight w. If another spanning tree had every edge strictly lighter than w, all its edges would also have weight less than w. Replacing the MST's maximum-weight edge with an appropriate edge from that tree would produce a spanning tree with lower total weight, thus violating the MST property, so an MST minimzes the max edge weight as well.

- **4b. (3 pts)** Describe algorithm for next best MST.

Let T be a given MST.

1. For every edge (u, v, w) not in T, temporarily add this edge to T, creating a cycle
2. Find the max-weight edge on the unique path between u and v in T.
3. Remove that max-weight edge from the cycle to get a different spanning tree.
4. Calculate the different tree's weight as:

   weight = MST weight + w - max path-edge weight.

5. Repeat for every edge not in T and return the candidate tree with the smallest weight.

- **4c. (2 pts)** What is the work of your algorithm?

Work = $O(|V||E|)$