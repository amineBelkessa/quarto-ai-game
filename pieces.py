class Piece:
    def __init__(self, height, shape, filling, color, piece_id):
        self.height = height  # True for tall, False for short
        self.shape = shape    # True for round, False for square
        self.filling = filling  # True for solid, False for hollow
        self.color = color    # True for light, False for dark
        self.id = piece_id

    def get_attributes(self):
        return [self.height, self.shape, self.filling, self.color]

    def __str__(self):
        height_str = "tall" if self.height else "short"
        shape_str = "round" if self.shape else "square"
        filling_str = "solid" if self.filling else "hollow"
        color_str = "light" if self.color else "dark"
        return f"{height_str}-{shape_str}-{filling_str}-{color_str} (ID: {self.id})"

    def __eq__(self, other):
        if other is None:
            return False
        return (self.height == other.height and
                self.shape == other.shape and
                self.filling == other.filling and
                self.color == other.color)

def create_all_pieces():
    pieces = []
    piece_id = 0
    for height in [True, False]:
        for shape in [True, False]:
            for filling in [True, False]:
                for color in [True, False]:
                    pieces.append(Piece(height, shape, filling, color, piece_id))
                    piece_id += 1
    return pieces
