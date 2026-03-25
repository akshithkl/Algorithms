class Solution:
    def decrement_sum(self, num):
        if num <= 0:
            return num
         
        else:
            return 10 + self.decrement_sum(num - 1)
            
        



sol = Solution()
num = 5

print(sol.decrement_sum(num))


# decrement_sum(0) returns 0

# decrement_sum(1) returns 10 + 0 = 10

# decrement_sum(2) returns 10 + 10 = 20

# decrement_sum(3) returns 10 + 20 = 30

# decrement_sum(4) returns 10 + 30 = 40

# decrement_sum(5) returns 10 + 40 = 50