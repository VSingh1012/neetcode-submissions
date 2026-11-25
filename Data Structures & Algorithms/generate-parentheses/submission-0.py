class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr_str = []

        def dfs(num_open, num_closed): 
            if len(curr_str) == 2 * n:
                res.append("".join(curr_str))
                return

            # check your options

            if (num_open < n):
                curr_str.append("(")
                dfs(num_open + 1, num_closed)
                curr_str.pop()
            
            if (num_closed < num_open):
                curr_str.append(")")
                dfs(num_open, num_closed + 1)
                curr_str.pop()



        dfs(0,0)

        return res

