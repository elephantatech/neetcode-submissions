class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col = collections.defaultdict(set)
        row = collections.defaultdict(set)
        sq = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                curr = board[r][c]
                sqi = (r//3, c//3)
                if ( curr in row[r] or 
                    curr in col[c] or
                    curr in sq[sqi]
                    ):
                    return False
                
                col[c].add(curr)
                row[r].add(curr)
                sq[sqi].add(curr)
        return True

