class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0 for _ in range(len(temperatures))]
        for i in range(len(temperatures)):
            current_temp = temperatures[i]
             
            while stack and current_temp > temperatures[stack[-1]]:
                prev_index = stack.pop(-1)
                result[prev_index] = i - prev_index
            
            stack.append(i)

        
        return result

