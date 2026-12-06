class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = 0
        for i in piles:
            right = max(i,right)
        valid = right
        while(left <= right):
            mid = (left + right)//2
            count = 0
            for i in piles:
                
                tim = -(-i//mid)
                count += tim
            if(count <= h):
                valid = min(valid,mid)
                right = mid - 1
            elif(count > h):
                left = mid + 1
        return valid