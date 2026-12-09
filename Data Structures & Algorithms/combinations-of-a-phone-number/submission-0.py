class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        if not digits:
            return []


        mapp = {
            "2" : "abc", 
            "3" : "def", 
            "4" : "ghi", 
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv", 
            "9" : "wxyz"
        } 

        res = []
        curr_word = []

        def dfs(index):
            if index == len(digits):
                res.append("".join(curr_word))
                return 

            for letter in mapp[digits[index]]:
                curr_word.append(letter)
                dfs(index + 1)
                curr_word.pop()

            # curr_word : ["e", ]
            # res : ["dg", "dh", "di", "eg", "eh", "ei", "fg", "fh", "fi"]
            # index : 0
    
        dfs(0)
        return res

            
            


        