
class Solution(object):
    def diffWaysToCompute(self, expression):
        memo = {}

        def solve(s):
            if s in memo:
                return memo[s]

            result = []

            for i, ch in enumerate(s):
                if ch in "+-*":
                    left = solve(s[:i])
                    right = solve(s[i + 1:])

                    for a in left:
                        for b in right:
                            if ch == "+":
                                result.append(a + b)
                            elif ch == "-":
                                result.append(a - b)
                            else:
                                result.append(a * b)

            if not result:
                result = [int(s)]

            memo[s] = result
            return result

        return solve(expression)
