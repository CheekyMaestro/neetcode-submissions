class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
       #declare variable pakai stack
        result = []
        #for loop
        for num in tokens:

            #kalau ketemu angka operand push 
            if num not in ["+","-","*","/"]:
                result.append(int(num))
            #kalau ketemu operand jumlahkan
            else:
                a = result.pop()
                b = result.pop()

                if num == "+":
                    tempresult = a + b
                elif num == "-":
                    tempresult = b - a
                elif num == "*":
                    tempresult = a * b
                elif num == "/":
                    tempresult = int(b / a)

                result.append(tempresult)
        
        #return final variable
        return result.pop()