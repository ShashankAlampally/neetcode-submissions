class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        final = [[]]
        def Combinations(start,path):

            if(len(path) == n or start == n):
                return

            
            path.append(nums[start])

            final.append(path.copy())
            Combinations(start+1,path)
            path.pop()
            Combinations(start+1,path)
        Combinations(0,[])
        return final