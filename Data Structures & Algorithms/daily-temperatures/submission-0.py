class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures:
            return []
        else:
            answer = [0] * len(temperatures)
            monotonic_stack = []

            for index,temp in enumerate(temperatures):
                if index == 0:
                    monotonic_stack.append(index)
                    continue
                
                while monotonic_stack and temperatures[monotonic_stack[-1]] < temp:
                    last_digit = monotonic_stack.pop()
                    answer[last_digit] = index - last_digit

                monotonic_stack.append(index)
            
            return answer