'''You are given a 2-D integer array points, where points[i] = [x_i, y_i]. Each points[i] represents a distinct point on a 2-D plane.

The cost of connecting two points [x_i, y_i] and [x_j, y_j] is the manhattan distance between the two points, i.e. |x_i - x_j| + |y_i - y_j|.

Return the minimum cost to connect all points together, such that there exists exactly one path between each pair of points.

Example 1:



Input: points = [[0,0],[2,2],[3,3],[2,4],[4,2]]

Output: 10
Constraints:

1 <= points.length <= 1000
-1,000,000 <= x_i, y_i <= 1,000,000
All pairs (x_i, y_i) are distinct.
'''

#prims op
from typing import List
import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n, node = len(points), 0
        dist = [100000000] * n
        visit = [False] * n
        edges, res = 0, 0
        while edges < n - 1:
            visit[node] = True
            nextNode = -1
            for i in range(n):
                if visit[i]:
                    continue
                curDist = abs(points[node][0] - points[i][0]) + abs(points[node][1] - points[i][1])
                dist[i] = min(dist[i], curDist)
                if nextNode == -1 or dist[i] < dist[nextNode]:
                    nextNode = i
            res += dist[nextNode]
            node = nextNode
            edges += 1
        return res
#time complexity: O(N^2) where N is the number of points
#space complexity: O(N) where N is the number of points