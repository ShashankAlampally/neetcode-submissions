class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        final = [[]]
        def combinations(start,path):

            if(start >= len(nums)):
                return

            
            i = start

            while(i < len(nums)):
                path.append(nums[i])
                
                final.append(path.copy())
                combinations(i + 1,path)
                
                path.pop()
                
                while(i < len(nums)-1 and nums[i] == nums[i+1]):
                    i += 1
                i += 1
                


            
        
        combinations(0,[])

        return final