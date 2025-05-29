class Board:
    def __init__(self):
        self.grid = [[None for _ in range(4)] for _ in range(4)]

    def place_piece(self, position, piece):
        row, col = position
        if self.is_valid_position(position) and self.grid[row][col] is None:
            self.grid[row][col] = piece
            return True
        return False

    def get_piece(self, position):
        row, col = position
        if self.is_valid_position(position):
            return self.grid[row][col]
        return None

    def is_valid_position(self, position):
        row, col = position
        return 0 <= row < 4 and 0 <= col < 4

    def is_empty(self, position):
        row, col = position
        return self.is_valid_position(position) and self.grid[row][col] is None

    def get_empty_positions(self):
        empty_positions = []
        for row in range(4):
            for col in range(4):
                if self.grid[row][col] is None:
                    empty_positions.append((row, col))
        return empty_positions

    def is_full(self):
        return len(self.get_empty_positions()) == 0

    def get_row(self, row_index):
        return self.grid[row_index]

    def get_column(self, col_index):
        return [self.grid[row][col_index] for row in range(4)]

    def get_diagonal(self, is_main_diagonal=True):
        if is_main_diagonal:
            return [self.grid[i][i] for i in range(4)]
        else:
            return [self.grid[i][3-i] for i in range(4)]

    def get_small_square(self, top_left):
        row, col = top_left
        if not (0 <= row < 3 and 0 <= col < 3):
            return []
        pieces = []
        for i in range(2):
            for j in range(2):
                pieces.append(self.grid[row+i][col+j])
        return pieces

    def get_large_square(self, top_left):
        row, col = top_left
        if not (0 <= row < 2 and 0 <= col < 2):
            return []
        pieces = []
        for i in range(3):
            for j in range(3):
                if i == 1 and j == 1:
                    continue
                pieces.append(self.grid[row+i][col+j])
        return pieces

    def get_rotating_square(self, center):
        row, col = center
        if not (0 < row < 3 and 0 < col < 3):
            return []
        return [
            self.grid[row-1][col],
            self.grid[row][col+1],
            self.grid[row+1][col],
            self.grid[row][col-1]
        ]

    def reset(self):
        self.grid = [[None for _ in range(4)] for _ in range(4)]

    def copy(self):
        new_board = Board()
        for row in range(4):
            for col in range(4):
                new_board.grid[row][col] = self.grid[row][col]
        return new_board
