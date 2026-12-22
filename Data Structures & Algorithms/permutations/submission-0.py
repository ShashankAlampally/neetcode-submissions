class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        final = []

        def Permutations(path,used):

            if(len(path) == len(nums)):
                final.append(path.copy())
                return

            
            for i in range(len(nums)):

                if(used[i]):
                    continue
                
                path.append(nums[i])
                used[i] = True

                Permutations(path,used)

                path.pop()
                used[i] = False

        
        Permutations([],[False]*len(nums))

        return final