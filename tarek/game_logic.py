class GameLogic:
    def __init__(self, difficulty_level=1):
        self.difficulty_level = difficulty_level
        self.available_pieces = set(range(16))

    def set_difficulty(self, level):
        if 1 <= level <= 4:
            self.difficulty_level = level

    def check_common_attribute(self, pieces):
        if None in pieces or len(pieces) < 4:
            return False
        for attr_index in range(4):
            common = True
            attr_value = pieces[0].get_attributes()[attr_index]
            for piece in pieces[1:]:
                if piece.get_attributes()[attr_index] != attr_value:
                    common = False
                    break
            if common:
                return True
        return False

    def check_line_win(self, board):
        for row in range(4):
            pieces = board.get_row(row)
            if None not in pieces and self.check_common_attribute(pieces):
                return True
        for col in range(4):
            pieces = board.get_column(col)
            if None not in pieces and self.check_common_attribute(pieces):
                return True
        main_diag = board.get_diagonal(True)
        anti_diag = board.get_diagonal(False)
        if None not in main_diag and self.check_common_attribute(main_diag):
            return True
        if None not in anti_diag and self.check_common_attribute(anti_diag):
            return True
        return False

    def check_small_square_win(self, board):
        if self.difficulty_level < 2:
            return False
        for row in range(3):
            for col in range(3):
                square_pieces = []
                valid_square = True
                for i in range(2):
                    for j in range(2):
                        piece = board.get_piece((row+i, col+j))
                        if piece is None:
                            valid_square = False
                        square_pieces.append(piece)
                if valid_square and self.check_common_attribute(square_pieces):
                    return True
        return False

    def check_large_square_win(self, board):
        if self.difficulty_level < 3:
            return False
        for row in range(2):
            for col in range(2):
                corner_pieces = [
                    board.get_piece((row, col)),
                    board.get_piece((row, col+2)),
                    board.get_piece((row+2, col)),
                    board.get_piece((row+2, col+2))
                ]
                if None not in corner_pieces and self.check_common_attribute(corner_pieces):
                    return True
        return False

    def check_rotating_square_win(self, board):
        if self.difficulty_level < 4:
            return False
        for row in range(1, 3):
            for col in range(1, 3):
                rotating_pieces = [
                    board.get_piece((row-1, col)),
                    board.get_piece((row, col+1)),
                    board.get_piece((row+1, col)),
                    board.get_piece((row, col-1))
                ]
                if None not in rotating_pieces and self.check_common_attribute(rotating_pieces):
                    return True
        for row in range(1, 3):
            for col in range(1, 3):
                rotating_pieces = [
                    board.get_piece((row-1, col-1)),
                    board.get_piece((row-1, col+1)),
                    board.get_piece((row+1, col+1)),
                    board.get_piece((row+1, col-1))
                ]
                if None not in rotating_pieces and self.check_common_attribute(rotating_pieces):
                    return True
        return False

    def check_win(self, board):
        if self.check_line_win(board):
            return True
        if self.difficulty_level >= 2 and self.check_small_square_win(board):
            return True
        if self.difficulty_level >= 3 and self.check_large_square_win(board):
            return True
        if self.difficulty_level >= 4 and self.check_rotating_square_win(board):
            return True
        return False

    def mark_piece_used(self, piece_id):
        if piece_id in self.available_pieces:
            self.available_pieces.remove(piece_id)

    def get_available_pieces(self):
        return list(self.available_pieces)

    def is_draw(self, board):
        return board.is_full() and not self.check_win(board)

    def reset(self):
        self.available_pieces = set(range(16))
