class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # (row / 3) * 3 + (col / 3)
        box = set()
        row = set()
        col = set()

        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    continue
                if str(i)+board[i][j] in row or str(j)+board[i][j] in col or str(i//3)+str(j//3)+board[i][j] in box:
                    return False
                row.add(str(i)+board[i][j])
                col.add(str(j)+board[i][j])
                box.add(str(i//3)+str(j//3)+board[i][j])

        return True


        