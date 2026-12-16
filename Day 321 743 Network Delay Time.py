'''You are given a network of n directed nodes, labeled from 1 to n. You are also given times, a list of directed edges where times[i] = (u_i, v_i, t_i).

u_i is the source node (an integer from 1 to n)
v_i is the target node (an integer from 1 to n)
t_i is the time it takes for a signal to travel from the source to the target node (an integer greater than or equal to 0).
You are also given an integer k, representing the node that we will send a signal from.

Return the minimum time it takes for all of the n nodes to receive the signal. If it is impossible for all the nodes to receive the signal, return -1 instead.

Example 1:



Input: times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]], n = 4, k = 1

Output: 3
Example 2:

Input: times = [[1,2,1],[2,3,1]], n = 3, k = 2

Output: -1
Constraints:

1 <= k <= n <= 100
1 <= times.length <= 1000
'''

#dfs
from collections import defaultdict
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))
        dist = {node: float('inf') for node in range(1, n + 1)}
        def dfs(node, time):
            if time >= dist[node]:
                return
            dist[node] = time
            for nei, w in adj[node]:
                dfs(nei, time + w)
        dfs(k, 0)
        res = max(dist.values())
        return res if res < float('inf') else -1
#time complexity: O(E + V) where E is the number of edges and V is the number of vertices
#space complexity: O(V) where V is the number of vertices

#bellman-ford
from typing import List
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = [float('inf')] * n
        dist[k - 1] = 0
        for _ in range(n - 1):
            for u, v, w in times:
                if dist[u - 1] + w < dist[v - 1]:
                    dist[v - 1] = dist[u - 1] + w
        maxDist = max(dist)
        return maxDist if maxDist < float('inf') else -1
#time complexity: O(V * E) where V is the number of vertices and E is the number of edges
#space complexity: O(V) where V is the number of vertices