from collections import deque
from heapq import heappush, heappop 

def shortest_shortest_path(graph, source):
    """
    Params: 
      graph.....a graph represented as a dict where each key is a vertex
                and the value is a set of (vertex, weight) tuples (as in the test case)
      source....the source node
      
    Returns:
      a dict where each key is a vertex and the value is a tuple of
      (shortest path weight, shortest path number of edges). See test case for example.
    """
    ### TODO
    distances = {source: (0, 0)}
    pq = [(0, 0, source)]

    while pq:
        weight, edges, node = heappop(pq)

        # Skip outdated priority-queue entries.
        if distances.get(node) != (weight, edges):
            continue

        for neighbor, edge_weight in graph[node]:
            candidate = (weight + edge_weight, edges + 1)

            # Compare weight first, then number of edges.
            if (neighbor not in distances
                    or candidate < distances[neighbor]):
                distances[neighbor] = candidate
                heappush(
                    pq,
                    (candidate[0], candidate[1], neighbor)
                )
    return distances
    pass

def bfs_path(graph, source):
    """
    Returns:
      a dict where each key is a vertex and the value is the parent of 
      that vertex in the shortest path tree.
    """
    ###TODO
    parents = {}
    visited = {source}
    queue = deque([source])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    return parents

    pass
    
def get_path(parents, destination):
    """
    Returns:
      The shortest path from the source node to this destination node 
      (excluding the destination node itself). See test_get_path for an example.
    """
    ###TODO
    path = []
    node = destination

    while node in parents:
        node = parents[node]
        path.append(node)

    path.reverse()
    return ''.join(path)
    pass
