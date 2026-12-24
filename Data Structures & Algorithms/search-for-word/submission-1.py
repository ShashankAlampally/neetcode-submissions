class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        r = len(board)
        c = len(board[0])
        final = False
        def search(i,x,y):
            nonlocal final

            if(final):
                return
            if(i == len(word)):
                final = True
                return 
            
            if(x > 0 and board[x-1][y] == word[i]):
                board[x-1][y] = "#"
                search(i+1,x-1,y)
                board[x-1][y] = word[i]
            
            if(x < r - 1 and board[x+1][y] == word[i]):
                board[x+1][y] = "#"
                search(i+1,x+1,y)
                board[x+1][y] = word[i]
            
            if(y > 0 and board[x][y-1] == word[i]):
                board[x][y-1] = "#"
                search(i+1,x,y-1)
                board[x][y-1] = word[i]
            
            if(y < c - 1 and board[x][y+1] == word[i]):
                board[x][y+1] = "#"
                search(i+1,x,y+1)
                board[x][y+1] = word[i]

            return

        for a in range(r):
            for b in range(c):
                if(final):
                    return final
                if(board[a][b] == word[0]):
                    
                    
                        
                    board[a][b] = "#"
                    search(1,a,b)
                    board[a][b] = word[0]
        
        return final

                

            


            
