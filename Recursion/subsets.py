class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            # Base case: we've made a pick/not-pick decision for every element
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # Branch 1: "Pick" the current element
            subset.append(nums[i])
            dfs(i + 1)
            
            # Branch 2: "Not Pick" the current element
            subset.pop()  # Remove the element we just added to backtrack
            dfs(i + 1)
            
        dfs(0)
        return res


# reference : https://leetcode.com/problems/subsets/
