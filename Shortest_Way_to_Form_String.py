# Time Complexity : O(S + T log S)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# We use a greedy two-pointer approach to find the minimum number of subsequences of source required to form target. 
# First, we build a character set from source to detect characters that cannot be matched.
# We use pointer i to traverse source and pointer j to traverse target.
# If both characters match, we advance both pointers; otherwise, we advance only the source pointer. 
# Whenever we reach the end of source or target, we increment the subsequence count and reset the source pointer to zero. 
# If any target character is not present in the set, we return -1. Once the entire target is matched, we return the count.
# Another approach is we use a hashmap and binary search to find the minimum number of subsequences of source required to form target. 
# First, we build a hashmap that stores the sorted occurrence indices of each character in source. 
# We use pointer sp to represent the next available source index and pointer i to traverse target. 
# For each target character, we perform binary search on its occurrence list to find the smallest source index greater than or equal to sp. 
# If no valid occurrence exists, we increment the subsequence count, reset sp to zero, and retry the same target character. Otherwise, we advance sp to one position after the matched source index and increment i. 
# Whenever source is exhausted or target is completely matched, we increment the subsequence count and reset sp. 
# If any target character is missing from the hashmap, we return -1. Finally, we return count.


class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        chset = set()
        for i in range(len(source)):
            chset.add(source[i])
        i = 0
        j = 0
        count = 0
        while j < len(target):
            if target[j] not in chset:
                return -1
            if target[j] == source[i]:
                i += 1
                j += 1
            else:
                i += 1
            if i == len(source) or j == len(target):
                i = 0
                count += 1
        return count

class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        chdict = {}
        for i in range(len(source)):
            if source[i] not in chdict:
                chdict[source[i]] = [i]
            else:
                chdict[source[i]].append(i)
        i = 0
        sp = 0
        count = 0
        while i < len(target):
            key = target[i]
            if key not in chdict:
                return -1
            else:
                value = chdict[key]
                index = self.binarySearch(value, sp, len(value)-1)
            if index == len(value):
                sp = 0
                count += 1
            else:
                sp = value[index] + 1
                i += 1
            if sp == len(source) or i == len(target):
                count += 1
                sp = 0
        return count

    def binarySearch(self, arr, target, right):
        left = 0
        while left <= right:
            mid = left + (right-left) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        return left