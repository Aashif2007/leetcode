class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack=[]
        largest=0
        for i,height in enumerate(heights+[0]):
            while stack and heights[stack[-1]] > height:
                h=heights[stack.pop()]
                left=stack[-1]if stack else -1
                width=i-left-1
                largest=max(largest,h*width)
            stack.append(i)
        return largest