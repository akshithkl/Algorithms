class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        res = 0
        num = 0
        sign = 1

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch in ['+', '-']:
                res += sign * num
                num = 0
                sign = 1 if ch == '+' else -1
            elif ch == '(':
                stack.append(res)
                stack.append(sign)
                res = 0
                sign = 1
            elif ch == ')':
                res += sign * num
                num = 0
                res *= stack.pop()  # multiply by sign before '('
                res += stack.pop()  # add previous result
        
        res += sign * num
        return res
    
s = "(1+(4+5+2)-3)+(6+8)"
solution = Solution()
print(solution.calculate(s))  # Output: 23

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Expression Evaluation        |
# | **Array Type**       | String                       |   
# | **Algorithm**        | Stack                        |
# | **Approach**         | Stack-based Evaluation       |
# | **Technique**         | Greedy Operator Handling     |
# | **Time Complexity**  | `O(n)`                       |
# | **Space Complexity** | `O(n)`                       |