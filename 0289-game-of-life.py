class Solution(object):
    def gameOfLife(self, board):
        rows = len(board)
        cols = len(board[0])

        for i in range(rows):
            for j in range(cols):
                live = 0

                for x in range(max(0, i - 1), min(rows, i + 2)):
                    for y in range(max(0, j - 1), min(cols, j + 2)):
                        live += board[x][y] & 1

                if board[i][j] == 1:
                    if live in (3, 4):
                        board[i][j] |= 2
                elif live == 3:
                    board[i][j] |= 2

        for i in range(rows):
            for j in range(cols):
                board[i][j] >>= 1
