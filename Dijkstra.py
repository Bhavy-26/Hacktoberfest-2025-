import heapq
from typing import Dict, List, Tuple, Optional

INF = 10**18

def dijkstra(adj: Dict[int, List[Tuple[int,int]]], source: int) -> Tuple[Dict[int,int], Dict[int,Optional[int]]]:
    """
    adj: adjacency list as {u: [(v, weight), ...], ...}
    source: starting node
    Returns:
      dist: dict mapping node -> shortest distance from source (INF if unreachable)
      parent: dict mapping node -> previous node on shortest path (None for source or unreachable)
    """
    dist = {u: INF for u in adj}
    parent = {u: None for u in adj}

    dist[source] = 0
    pq = [(0, source)]  # (distance, node)

    while pq:
        d, u = heapq.heappop(pq)
        # stale entry check
        if d != dist[u]:
            continue
        # relax edges
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(pq, (nd, v))

    return dist, parent

def reconstruct_path(parent: Dict[int,Optional[int]], target: int) -> List[int]:
    """Reconstruct path from source to target using the parent map. Returns list of nodes (empty if unreachable)."""
    path = []
    cur = target
    # if parent doesn't contain target (not in graph) -> return empty
    if target not in parent:
        return []
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    # If the first node has no parent but is not source, it might indicate unreachable;
    # caller should check distances for INF to confirm reachability.
    return path

# Example standalone runner: read graph from stdin
# Input format example:
# n m s
# then m lines: u v w   (directed edges; for undirected add both directions)
#
# nodes are assumed to be 1..n. If some nodes have no outgoing edges still include them in adj.

if __name__ == "__main__":
    import sys
    data = sys.stdin.read().strip().split()
    if not data:
        # small demo graph if no stdin provided
        # graph:
        # 1 -> 2 (7), 1 -> 3 (9), 1 -> 6 (14)
        # 2 -> 3 (10), 2 -> 4 (15)
        # 3 -> 4 (11), 3 -> 6 (2)
        # 4 -> 5 (6)
        # 5 -> 6 (9)
        n = 6
        adj = {i: [] for i in range(1, n+1)}
        edges = [
            (1,2,7),(1,3,9),(1,6,14),
            (2,3,10),(2,4,15),
            (3,4,11),(3,6,2),
            (4,5,6),
            (5,6,9)
        ]
        for u,v,w in edges:
            adj[u].append((v,w))
            adj[v].append((u,w))  # make undirected for this demo
        src = 1
    else:
        it = iter(data)
        n = int(next(it))
        m = int(next(it))
        src = int(next(it))
        adj = {i: [] for i in range(1, n+1)}
        for _ in range(m):
            u = int(next(it)); v = int(next(it)); w = int(next(it))
            adj[u].append((v,w))
            # if graph is undirected, also do: adj[v].append((u,w))

    dist, parent = dijkstra(adj, src)
    # print distances
    print("Distances from", src)
    for u in sorted(adj.keys()):
        d = dist[u]
        print(u, ":" , ("INF" if d >= INF else d))
    # print example path to node n
    target = n
    path = reconstruct_path(parent, target)
    if path and dist[target] < INF:
        print("Path from", src, "to", target, ":", " -> ".join(map(str,path)))
    else:
        print("No path from", src, "to", target)
