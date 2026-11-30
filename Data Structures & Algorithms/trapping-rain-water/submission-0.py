class Solution:
    def trap(self, height: List[int]) -> int:
        left_wall = 0
        right_wall = len(height) -1

        max_right = 0
        max_left = 0

        water = 0

        while left_wall < right_wall:
            
            max_left = max(max_left,height[left_wall])
            max_right = max(max_right,height[right_wall])

            if height[left_wall] < height[right_wall]:
                water += max(0,max_left - height[left_wall])
                left_wall+=1
            else:
                water += max(0,max_right - height[right_wall])
                right_wall-=1

        return water