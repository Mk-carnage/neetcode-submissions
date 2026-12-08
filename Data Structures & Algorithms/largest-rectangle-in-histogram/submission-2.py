class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []

        for i in range(len(heights) +1):
            current_height = heights[i] if i < len(heights) else 0

            while stack and heights[stack[-1]] > current_height:

                poped_index = stack.pop()
                height = heights[poped_index]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] -1
                
                area = height * width
                max_area = max(max_area,area)
            stack.append(i)
        return max_area