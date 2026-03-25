class Solution:
    def uniquepath(self, n, m):
        memo = {}

        def dp(i, j):
            if i <= 0 or j <= 0:
                return 1
            if (i,j) in memo:
                return memo[(i,j)]
            
            memo[(i,j)] = dp(i,j-1) + dp(i-1, j)
            return memo[(i,j)] 
        
        return dp(m-1, n-1)
        
n = 4
m = 4
s = Solution()
print(s.uniquepath(n, m))  
