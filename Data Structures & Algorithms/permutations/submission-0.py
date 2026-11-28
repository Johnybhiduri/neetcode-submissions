import copy
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        used = [False for i in range(len(nums))]
        def backtrack(path):
            if len(path) == len(nums):
                result.append(path.copy())
                return
            
            for i, n in enumerate(nums):
                if used[i]:
                    continue
                
                path.append(n)
                used[i] = True

                backtrack(path)

                used[i] = False
                path.remove(n)
            
        backtrack([])

        return result


