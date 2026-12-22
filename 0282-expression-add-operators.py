class Solution(object):
    def addOperators(self, num, target):
        result = []

        def dfs(index, expr, total, prev):
            if index == len(num):
                if total == target:
                    result.append(expr)
                return

            for j in range(index, len(num)):
                if j > index and num[index] == '0':
                    break

                curr = int(num[index:j + 1])

                if index == 0:
                    dfs(j + 1, str(curr), curr, curr)
                else:
                    dfs(j + 1, expr + "+" + str(curr),
                        total + curr, curr)

                    dfs(j + 1, expr + "-" + str(curr),
                        total - curr, -curr)

                    dfs(j + 1, expr + "*" + str(curr),
                        total - prev + prev * curr,
                        prev * curr)

        dfs(0, "", 0, 0)
        return result
