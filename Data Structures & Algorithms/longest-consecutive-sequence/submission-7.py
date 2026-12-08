class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #declare available variable
        available = set(nums)
        longest = 0
        
        #loop for the lowest number
        for number in available :
            if number -1 not in available :
                count = 1
        #if case the previous variable has a exactly 1 greater than the previous element
                while number +1 in available :
                    number += 1
                    count += 1  
                longest = max(longest,count)
        #return the result 
        return longest

            