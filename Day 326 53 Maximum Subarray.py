'''Given an array of integers nums, find the subarray with the largest sum and return the sum.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:

Input: nums = [2,-3,4,-2,2,1,-1,4]

Output: 8
Explanation: The subarray [4,-2,2,1,-1,4] has the largest sum 8.

Example 2:

Input: nums = [-1]

Output: -1
Constraints:

1 <= nums.length <= 100,000
-10,000 <= nums[i] <= 10,000
'''

#dp
from typing import List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0] * 2 for _ in range(n)]
        dp[n - 1][1] = dp[n - 1][0] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            dp[i][1] = max(dp[i + 1][1] + nums[i], nums[i])
            dp[i][0] = max(dp[i + 1][0], dp[i][1])
        return dp[0][0]
#time complexity: O(n) where n is the length of nums
#space complexity: O(n) where n is the length of nums