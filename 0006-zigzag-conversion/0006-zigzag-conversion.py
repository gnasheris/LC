class Solution:
    def convert(self, s: str, numRows: int) -> str:
        output = []
        returning_string = ""
        
        # checker
        if numRows == 1:
            return s

        for i in range(0, numRows):
            output.append([])
        
        current_row = 0
        traversing_var = 0

        # 0 means down 1 means up 
        for i in range(0,len(s)):
            # switching traversing_var 
            if (current_row == numRows - 1 and traversing_var == 0):
                output[current_row].append(s[i])
                traversing_var = 1
                current_row -= 1
        
            elif (current_row == 0):
                output[current_row].append(s[i])
                if traversing_var == 0:
                    current_row += 1
                else:
                    traversing_var = 0
                    current_row += 1
            
            else: 
                output[current_row].append(s[i])
                if traversing_var == 0:
                    current_row += 1
                else:
                    current_row -= 1

                
        for i in range(0, numRows):
            for j in range(0, len(output[i])):
                returning_string += output[i][j]

        return returning_string

        
        