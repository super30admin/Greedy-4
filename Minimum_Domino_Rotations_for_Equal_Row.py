# Time Complexity : O(N)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# We use a greedy approach by considering only two possible candidates, tops[0] and bottoms[0], since the final common value must be present in the first domino. 
# For each candidate, we use a helper function to traverse all dominoes and count the rotations required to make either the top row or the bottom row equal to the target. 
# If neither side of any domino contains the target, we return -1 because that candidate is invalid. 
# Otherwise, we return the minimum of the top and bottom rotation counts. 
# If the first candidate is valid, we return its result immediately because if both distinct candidates are valid, their minimum rotation counts must be identical.
# If the first candidate is invalid, we check the second candidate.

class Solution:
    def minDominoRotations(self, tops: list[int], bottoms: list[int]) -> int:
        re = self.helper(tops, bottoms, tops[0])
        if re != -1:
            return re
        return self.helper(tops, bottoms, bottoms[0])

    def helper(self, tops, bottoms, target):
        topR = 0
        botR = 0

        for i in range(len(tops)):
            if tops[i] != target and bottoms[i] != target:
                return -1
            if tops[i] == target and bottoms[i] == target:
                continue
            if tops[i] != target:
                topR += 1
            if bottoms[i] != target:
                botR += 1

        return min(topR, botR)