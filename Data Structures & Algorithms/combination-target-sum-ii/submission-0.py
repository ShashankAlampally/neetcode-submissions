class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        final = []
        def Combinations(start,current,path):

            if(current == target):
                final.append(path.copy())
                
                return
             

            i = start
            
            while(i < len(candidates)):
                if(current + candidates[i] > target):
                    break
                path.append(candidates[i])
                current += candidates[i]
                
                Combinations(i + 1,current,path)

                path.pop()
                current -= candidates[i]

                while(i < len(candidates) - 1 and candidates[i] == candidates[i + 1]):
                    i += 1
                i += 1
        Combinations(0,0,[])

        return final