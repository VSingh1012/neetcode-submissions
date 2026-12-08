class Solution:
    def partition(self, s: str) -> List[List[str]]:

        res = []
        word = []

        def isPalindrome(word):
            l, r = 0, len(word) - 1
            while l < r:
                if word[l] != word[r]: 
                    return False
                l += 1
                r -= 1
            return True

        def dfs(i, j):
            # base case
            if i == len(s):
                res.append(word.copy())
                return 
            # if palindrome, keeping moving on
            if isPalindrome(s[i : j + 1]):
                word.append(s[i : j + 1])
                dfs(j + 1, j + 1)
                word.pop()
           
            if j + 1 < len(s):
                dfs(i, j + 1)

        # word = []
        # i = 0
        # j = 1
        # res = [["a", "a", "b"], ["aa", "b"]]            
        dfs(0, 0)
        return res






            



            


