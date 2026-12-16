'''You are given a connected undirected graph with n nodes labeled from 1 to n. Initially, it contained no cycles and consisted of n-1 edges.

We have now added one additional edge to the graph. The edge has two different vertices chosen from 1 to n, and was not an edge that previously existed in the graph.

The graph is represented as an array edges of length n where edges[i] = [a_i, b_i] represents an edge between nodes a_i and b_i in the graph.

Return an edge that can be removed so that the graph is still a connected non-cyclical graph. If there are multiple answers, return the edge that appears last in the input edges.


Example 1:



Input: edges = [[1,2],[1,3],[3,4],[2,4]]

Output: [2,4]

Example 2:



Input: edges = [[1,2],[1,3],[1,4],[3,4],[4,5]]

Output: [3,4]

Constraints:

n == edges.length
3 <= n <= 1000
1 <= edges[i][0] < edges[i][1] <= edges.length
There are no repeated edges and no self-loops in the input.'''

#topological sort
from typing import List
from collections import defaultdict, deque
class Solution:
    def findRedundant(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        indegree = [0] * (n + 1)
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            indegree[u] += 1
            indegree[v] += 1
            adj[u].append(v)
            adj[v].append(u)
        q = deque()
        for i in range(1, n + 1):
            if indegree[i] == 1:
                q.append(i)
        while q:
            node = q.popleft()
            indegree[node] -= 1
            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 1:
                    q.append(nei)
        for u, v in reversed(edges):
            if indegree[u] > 1 and indegree[v] > 1:
                return [u, v]
        return []
#time complexity: O(V+E) where V is the number of nodes and E is the number of edges
#space complexity: O(V+E) where V is the number of nodes and E is the number of edges