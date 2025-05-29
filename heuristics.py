def evaluate_board(board, game_logic):
    if game_logic.check_win(board):
        return 100
    score = 0
    for row in range(4):
        score += evaluate_line(board.get_row(row), game_logic)
    for col in range(4):
        score += evaluate_line(board.get_column(col), game_logic)
    score += evaluate_line(board.get_diagonal(True), game_logic)
    score += evaluate_line(board.get_diagonal(False), game_logic)
    if game_logic.difficulty_level >= 2:
        for row in range(3):
            for col in range(3):
                square_pieces = []
                for i in range(2):
                    for j in range(2):
                        square_pieces.append(board.get_piece((row+i, col+j)))
                score += evaluate_line(square_pieces, game_logic)
    if game_logic.difficulty_level >= 3:
        for row in range(2):
            for col in range(2):
                corner_pieces = [
                    board.get_piece((row, col)),
                    board.get_piece((row, col+2)),
                    board.get_piece((row+2, col)),
                    board.get_piece((row+2, col+2))
                ]
                score += evaluate_line(corner_pieces, game_logic)
    if game_logic.difficulty_level >= 4:
        for row in range(1, 3):
            for col in range(1, 3):
                rotating_pieces = [
                    board.get_piece((row-1, col)),
                    board.get_piece((row, col+1)),
                    board.get_piece((row+1, col)),
                    board.get_piece((row, col-1))
                ]
                score += evaluate_line(rotating_pieces, game_logic)
                rotating_pieces = [
                    board.get_piece((row-1, col-1)),
                    board.get_piece((row-1, col+1)),
                    board.get_piece((row+1, col+1)),
                    board.get_piece((row+1, col-1))
                ]
                score += evaluate_line(rotating_pieces, game_logic)
    return score

def evaluate_line(pieces, game_logic):
    filled_count = sum(1 for piece in pieces if piece is not None)
    if filled_count == 0 or filled_count == 4:
        return 0
    score = 0
    attribute_counts = analyze_attributes(pieces)
    for attr, count in attribute_counts.items():
        if count >= 3:
            score += 5
        elif count == 2:
            score += 1
    return score

def analyze_attributes(pieces):
    attribute_counts = {}
    valid_pieces = [p for p in pieces if p is not None]
    if not valid_pieces:
        return attribute_counts
    for i, piece in enumerate(valid_pieces):
        attrs = piece.get_attributes()
        for j, attr_val in enumerate(attrs):
            attr_key = f"{j}_{attr_val}"
            if attr_key not in attribute_counts:
                attribute_counts[attr_key] = 0
            attribute_counts[attr_key] += 1
    return attribute_counts

def evaluate_piece_choice(board, piece, game_logic):
    score = 0
    for position in board.get_empty_positions():
        new_board = board.copy()
        new_board.place_piece(position, piece)
        if game_logic.check_win(new_board):
            return 1000
        potential = evaluate_board(new_board, game_logic)
        score += potential
    return score
