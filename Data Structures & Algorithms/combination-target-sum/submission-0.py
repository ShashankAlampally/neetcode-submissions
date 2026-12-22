class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()

        final  = []

        n = len(nums)

        def Combination(start,current,path):

            if(current == target):
                final.append(path.copy())
                return

            
            for i in range(start,n):

                
                if(current + nums[i] > target):
                    break
                path.append(nums[i])
                current += nums[i]

                Combination(i,current,path)

                current -= nums[i]

                path.pop()

        Combination(0,0,[])
        return final