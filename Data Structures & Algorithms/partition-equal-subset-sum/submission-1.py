class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        if(len(nums) == 1):
            return False
        if(len(nums) == 2):
            return nums[0] == nums[1]
        q = deque([[[nums[0],nums[1]]]])
        obj = {

        }
        j = 2
        while(q and j < len(nums)):
            temp = q.popleft()
            arr = []
            for i in temp:
                x,y = i
                if(j == len(nums)-1):
                    if(x+nums[j] == y or x == y+nums[j] or x+y == nums[j]):
                        return True
                if((x+nums[j],y) not in obj):

                    arr.append([x+nums[j],y])
                    obj[(x+nums[j],y)] = 1
                if((x,y+nums[j]) not in obj):

                    arr.append([x,y+nums[j]])
                    obj[(x,y+nums[j])] = 1
                
                if((x+y,nums[j]) not in obj):

                    arr.append([x+y,nums[j]])
                    obj[(x+y,nums[j])] = 1
            q.append(arr)
            j += 1
        
        return False


