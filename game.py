from pieces import Piece, generate_pieces

class QuartoGame:
    def __init__(self):
        self.board = [[None for _ in range(4)] for _ in range(4)]
        self.pieces = generate_pieces()
        self.current_piece = None
        self.player_turn = True
        self.level = 1
        self.winner = None
        print(f"Initialized game with {len(self.pieces)} pieces")

    def place_piece(self, row, col):
        if 0 <= row < 4 and 0 <= col < 4 and self.board[row][col] is None and self.current_piece:
            self.board[row][col] = self.current_piece
            self.pieces.remove(self.current_piece)
            print(f"Placed {self.current_piece} at ({row}, {col}), pieces left: {len(self.pieces)}")
            self.current_piece = None
            return True
        print(f"Cannot place piece at ({row}, {col})")
        return False

    def choose_piece(self, piece):
        if piece in self.pieces:
            self.current_piece = piece
            print(f"Chosen piece: {piece}")
            return True
        print(f"Piece {piece} not available")
        return False

    def check_winner(self):
        for row in self.board:
            if self.check_line(row):
                return True
        for col in range(4):
            column = [self.board[row][col] for row in range(4)]
            if self.check_line(column):
                return True
        diag1 = [self.board[i][i] for i in range(4)]
        diag2 = [self.board[i][3 - i] for i in range(4)]
        if self.check_line(diag1) or self.check_line(diag2):
            return True
        if self.level >= 2:
            for i in range(3):
                for j in range(3):
                    square = [
                        self.board[i][j], self.board[i][j + 1],
                        self.board[i + 1][j], self.board[i + 1][j + 1]
                    ]
                    if None not in square and self.check_line(square):
                        return True
        return False

    def check_line(self, line):
        if None in line:
            return False
        return any(
            all(piece.attrs[attr] == line[0].attrs[attr] for piece in line)
            for attr in ["height", "shape", "fill", "color"]
        )

    def is_full(self):
        return all(self.board[i][j] is not None for i in range(4) for j in range(4))
