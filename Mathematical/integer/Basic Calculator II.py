class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        sign = '+'
        
        for i, ch in enumerate(s):
            
            if ch.isdigit():
                num = num * 10 + int(ch)
            
            # If current char is operator (not digit and not space)
            if ch in '+-*/' or i == len(s) - 1:
                
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    stack.append(int(stack.pop() / num))   # truncate toward 0
                
                sign = ch
                num = 0
        
        return sum(stack)


# Test
s = "3+2*2"
solution = Solution()
print(solution.calculate(s))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Expression Evaluation        |
# | **Array Type**       | String                       |
# | **Algorithm**        | Greedy + Stack               |
# | **Approach**         | Stack-based Evaluation       |
# | **Technique**        | Greedy Operator Handling     |
# | **Time Complexity**  | `O(n)`                       |
# | **Space Complexity** | `O(n)`                       |
