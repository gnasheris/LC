class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        dictionary = {"2": 'abc', 
                    "3": 'def',
                    "4": 'ghi', 
                    "5": 'jkl', 
                    "6": 'mno', 
                    "7": 'pqrs', 
                    "8": 'tuv', 
                    "9": 'wxyz'
                    }
            
        result = []
                        
        def backtrack(index, current_string):
            if index == len(digits):
                result.append(current_string)
                return 
                
            letters = dictionary[digits[index]]
            # made the keys string because digits is a string

            for letter in letters:
                current_string += letter
                backtrack(index + 1, current_string)
                current_string = current_string[:-1]
                
        if not digits:
            return []
        
        backtrack(0, "")
        return result


