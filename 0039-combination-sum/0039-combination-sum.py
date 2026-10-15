class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        result = []
        
        def dfs(idx, path, current_sum):
            if current_sum == target:
                result.append(list(path))
                return
            if current_sum > target or idx == len(candidates):
                return

            path.append(candidates[idx])
            dfs(idx, path, current_sum + candidates[idx])
            
            path.pop()
            dfs(idx + 1, path, current_sum)
            
        dfs(0, [], 0)
        return result
