'''Given a string s, return the longest substring of s that is a palindrome.

A palindrome is a string that reads the same forward and backward.

If there are multiple palindromic substrings that have the same length, return any one of them.

Example 1:

Input: s = "ababd"

Output: "bab"
Explanation: Both "aba" and "bab" are valid answers.

Example 2:

Input: s = "abbc"

Output: "bb"
Constraints:

1 <= s.length <= 1000
s contains only digits and English letters.
'''

#dp
class Solution:
    def longestPlalindrome(self, s: str) -> str:
        resIdex, resLen = 0, 0
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    if resLen < j - i + 1:
                        resLen = j - i + 1
                        resIdex = i
        return s[resIdex: resIdex + resLen]
#time complexity: O(n^2) where n is the length of s
#space complexity: O(n^2) where n is the length of s


#manacher's algorithm
class Solution:
    def longestPalindrome(self, s: str) -> str:
        def manacher(s):
            t = '#' + '#'.join(s) + '#'
            n = len(t)
            p = [0] * n
            l, r = 0, 0
            for i in range(n):
                p[i] = min(r - i, p[l + r - i]) if i < r else 0
                while i + p[i] + 1 < n and i - p[i] - 1 >= 0 and t[i + p[i] + 1] == t[i - p[i] - 1]:
                    p[i] += 1
                if i + p[i] > r:
                    l, r = i - p[i], i + p[i]
            return p
        p = manacher(s)
        maxLen, centerIdx = max((v, i) for i, v in enumerate(p))
        resIdx = (centerIdx - maxLen) // 2
        return s[resIdx: resIdx + maxLen]
#time complexity: O(n) where n is the length of s
#space complexity: O(n) where n is the length of s