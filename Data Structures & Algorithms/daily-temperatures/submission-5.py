class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        #store the variable
        res = [0]*len(temperatures)
        stack = []

        #for loop ing to the array 
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = i - stackInd
            stack.append((t, i))
        return res
           
            
            
#for i in range(len(temperatres)):
    #for j in range(len(i+1,temperatures)):
        #if temperatures[j] > temperatures[i]
