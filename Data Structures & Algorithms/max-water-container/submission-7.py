class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #Variable for two pointer and max of all iteration area
        left = 0
        right = len(heights) - 1

        maxarea = 0
        #loop in the array 
        while left < right:
            height = min(heights[right],heights[left])
            width = right - left

        #make a formula
            area = height * width
        #store the maxarea from all iteration
            maxarea = max(maxarea,area)

            if heights[left]<heights[right]:
                left += 1
            else:
                right -=1
        #return the value
        return maxarea
           