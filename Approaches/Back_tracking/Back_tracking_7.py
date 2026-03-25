class Solution(object):
    def addOperators(self, num, target):
        result = []

        def backtrack(index, path, evaluated, multed):
            if index == len(num):
                if evaluated == target:
                    result.append(path)
                return

            for i in range(index, len(num)):
               
                if i != index and num[index] == '0':
                    break

                current_str = num[index:i+1]
                current = int(current_str)

                if index == 0:
                   
                    backtrack(i+1, current_str, current, current)
                else:
                    backtrack(i+1, path + "+" + current_str, evaluated + current, current)

                    backtrack(i+1, path + "-" + current_str, evaluated - current, -current)
                    backtrack(i+1, path + "*" + current_str,
                              evaluated - multed + multed * current,
                              multed * current)

        backtrack(0, "", 0, 0)
        return result


s = Solution()
print(s.addOperators("123", 6))     