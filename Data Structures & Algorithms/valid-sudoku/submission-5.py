from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        grid = defaultdict(set)
        for r in range(len(board)):
            for c in range(len(board[r])):
                num = board[r][c]
                if num == ".":
                    continue
                if num in rows[r]:
                    return False
                if num in cols[c]:
                    return False
                if num in grid[(r // 3, c // 3)]:
                    return False
                rows[r].add(num)
                cols[c].add(num)
                grid[(r // 3, c // 3)].add(num)
        return True

        