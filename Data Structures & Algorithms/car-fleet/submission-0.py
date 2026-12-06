class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        car = sorted(zip(position,speed),reverse=True)

        no_of_fleet = 0

        slowest_speed = 0.0

        for pos,speed in car:
            time = ((target-pos)/speed)
            if time > slowest_speed:
                no_of_fleet +=1
                slowest_speed = time
                
        return no_of_fleet