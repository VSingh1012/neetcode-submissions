class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        seen = set()

        def validPos(row, col):
            return (col >= 0 and col < len(board[0])) and (row >= 0 and row < len(board))


        def dfs(row, col, i):
            if i == len(word):
                return True

            if not validPos(row, col) or (row, col) in seen or board[row][col] != word[i]:
                return False

            # backtracking begins 
            seen.add((row, col))

            res = dfs(row - 1, col, i + 1) or dfs(row + 1, col, i + 1) or dfs(row, col + 1, i + 1) or dfs(row, col - 1, i + 1) 

            seen.remove((row, col))

            return res

        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(r, c, 0):
                    return True
        return False




            
            


