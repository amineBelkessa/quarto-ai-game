import random
import heuristics
from pieces import create_all_pieces
from queue import PriorityQueue

class BaseAI:
    def __init__(self, game_logic):
        self.game_logic = game_logic
        self.all_pieces = list(range(16))

    def select_piece(self, board):
        raise NotImplementedError("This method must be implemented by subclasses")

    def get_best_move(self, board, piece):
        raise NotImplementedError("This method must be implemented by subclasses")

    def _get_piece_by_id(self, piece_id):
        return create_all_pieces()[piece_id]

class RandomAI(BaseAI):
    def __init__(self, game_logic):
        super().__init__(game_logic)

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        return random.choice(empty_positions)

class GreedyAI(BaseAI):
    def __init__(self, game_logic):
        super().__init__(game_logic)

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        for piece_id in available_pieces:
            piece = self._get_piece_by_id(piece_id)
            can_win = False
            for position in board.get_empty_positions():
                test_board = board.copy()
                test_board.place_piece(position, piece)
                if self.game_logic.check_win(test_board):
                    can_win = True
                    break
            if not can_win:
                self.game_logic.mark_piece_used(piece_id)
                return piece
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        for position in empty_positions:
            test_board = board.copy()
            test_board.place_piece(position, piece)
            if self.game_logic.check_win(test_board):
                return position
        return random.choice(empty_positions)

class MinimaxAI(BaseAI):
    def __init__(self, game_logic, max_depth=3):
        super().__init__(game_logic)
        self.max_depth = max_depth

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        if len(available_pieces) > 12:
            chosen_piece_id = random.choice(available_pieces)
            self.game_logic.mark_piece_used(chosen_piece_id)
            return self._get_piece_by_id(chosen_piece_id)
        best_score = float('inf')
        best_piece_id = None
        for piece_id in available_pieces:
            self.game_logic.mark_piece_used(piece_id)
            score = heuristics.evaluate_piece_choice(board, self._get_piece_by_id(piece_id), self.game_logic)
            self.game_logic.available_pieces.add(piece_id)
            if score < best_score:
                best_score = score
                best_piece_id = piece_id
        if best_piece_id is not None:
            self.game_logic.mark_piece_used(best_piece_id)
            return self._get_piece_by_id(best_piece_id)
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        best_score = float('-inf')
        best_move = None
        for position in empty_positions:
            new_board = board.copy()
            new_board.place_piece(position, piece)
            if self.game_logic.check_win(new_board):
                return position
            score = self._minimax(new_board, self.max_depth, False)
            if score > best_score:
                best_score = score
                best_move = position
        return best_move if best_move is not None else random.choice(empty_positions)

    def _minimax(self, board, depth, is_maximizing, alpha=float('-inf'), beta=float('inf')):
        if self.game_logic.check_win(board):
            return 100 if is_maximizing else -100
        if board.is_full() or depth == 0:
            return heuristics.evaluate_board(board, self.game_logic)
        available_pieces = self.game_logic.get_available_pieces()
        if len(available_pieces) == 0:
            return 0
        if is_maximizing:
            max_score = float('-inf')
            for position in board.get_empty_positions():
                if available_pieces:
                    piece_id = random.choice(available_pieces)
                    piece = self._get_piece_by_id(piece_id)
                    new_board = board.copy()
                    new_board.place_piece(position, piece)
                    score = self._minimax(new_board, depth - 1, False, alpha, beta)
                    max_score = max(max_score, score)
                    alpha = max(alpha, score)
                    if beta <= alpha:
                        break
            return max_score
        else:
            min_score = float('inf')
            for position in board.get_empty_positions():
                if available_pieces:
                    piece_id = random.choice(available_pieces)
                    piece = self._get_piece_by_id(piece_id)
                    new_board = board.copy()
                    new_board.place_piece(position, piece)
                    score = self._minimax(new_board, depth - 1, True, alpha, beta)
                    min_score = min(min_score, score)
                    beta = min(beta, score)
                    if beta <= alpha:
                        break
            return min_score

class AlphaBetaAI(BaseAI):
    def __init__(self, game_logic, max_depth=4):
        super().__init__(game_logic)
        self.max_depth = max_depth

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        if len(available_pieces) > 12:
            chosen_piece_id = random.choice(available_pieces)
            self.game_logic.mark_piece_used(chosen_piece_id)
            return self._get_piece_by_id(chosen_piece_id)
        best_score = float('inf')
        best_piece_id = None
        for piece_id in available_pieces:
            self.game_logic.mark_piece_used(piece_id)
            score = heuristics.evaluate_piece_choice(board, self._get_piece_by_id(piece_id), self.game_logic)
            self.game_logic.available_pieces.add(piece_id)
            if score < best_score:
                best_score = score
                best_piece_id = piece_id
        if best_piece_id is not None:
            self.game_logic.mark_piece_used(best_piece_id)
            return self._get_piece_by_id(best_piece_id)
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        best_score = float('-inf')
        best_move = None
        alpha = float('-inf')
        beta = float('inf')
        for position in empty_positions:
            new_board = board.copy()
            new_board.place_piece(position, piece)
            if self.game_logic.check_win(new_board):
                return position
            score = self._alpha_beta(new_board, self.max_depth, alpha, beta, False)
            if score > best_score:
                best_score = score
                best_move = position
            alpha = max(alpha, best_score)
        return best_move if best_move is not None else random.choice(empty_positions)

    def _alpha_beta(self, board, depth, alpha, beta, is_maximizing):
        if self.game_logic.check_win(board):
            return 100 if is_maximizing else -100
        if board.is_full() or depth == 0:
            return heuristics.evaluate_board(board, self.game_logic)
        available_pieces = self.game_logic.get_available_pieces()
        if len(available_pieces) == 0:
            return 0
        if is_maximizing:
            value = float('-inf')
            for position in board.get_empty_positions():
                if available_pieces:
                    piece_id = available_pieces[depth % len(available_pieces)]
                    piece = self._get_piece_by_id(piece_id)
                    new_board = board.copy()
                    new_board.place_piece(position, piece)
                    value = max(value, self._alpha_beta(new_board, depth - 1, alpha, beta, False))
                    alpha = max(alpha, value)
                    if beta <= alpha:
                        break
            return value
        else:
            value = float('inf')
            for position in board.get_empty_positions():
                if available_pieces:
                    piece_id = available_pieces[depth % len(available_pieces)]
                    piece = self._get_piece_by_id(piece_id)
                    new_board = board.copy()
                    new_board.place_piece(position, piece)
                    value = min(value, self._alpha_beta(new_board, depth - 1, alpha, beta, True))
                    beta = min(beta, value)
                    if beta <= alpha:
                        break
            return value

class NegamaxAI(BaseAI):
    def __init__(self, game_logic, max_depth=3):
        super().__init__(game_logic)
        self.max_depth = max_depth

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        if len(available_pieces) > 12:
            chosen_piece_id = random.choice(available_pieces)
            self.game_logic.mark_piece_used(chosen_piece_id)
            return self._get_piece_by_id(chosen_piece_id)
        best_score = float('inf')
        best_piece_id = None
        for piece_id in available_pieces:
            self.game_logic.mark_piece_used(piece_id)
            score = heuristics.evaluate_piece_choice(board, self._get_piece_by_id(piece_id), self.game_logic)
            self.game_logic.available_pieces.add(piece_id)
            if score < best_score:
                best_score = score
                best_piece_id = piece_id
        if best_piece_id is not None:
            self.game_logic.mark_piece_used(best_piece_id)
            return self._get_piece_by_id(best_piece_id)
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        best_score = float('-inf')
        best_move = None
        for position in empty_positions:
            new_board = board.copy()
            new_board.place_piece(position, piece)
            if self.game_logic.check_win(new_board):
                return position
            score = -self._negamax(new_board, self.max_depth, -1)
            if score > best_score:
                best_score = score
                best_move = position
        return best_move if best_move is not None else random.choice(empty_positions)

    def _negamax(self, board, depth, color):
        if self.game_logic.check_win(board):
            return -color * 100
        if board.is_full() or depth == 0:
            return color * heuristics.evaluate_board(board, self.game_logic)
        available_pieces = self.game_logic.get_available_pieces()
        if len(available_pieces) == 0:
            return 0
        value = float('-inf')
        for position in board.get_empty_positions():
            if available_pieces:
                piece_id = random.choice(available_pieces)
                piece = self._get_piece_by_id(piece_id)
                new_board = board.copy()
                new_board.place_piece(position, piece)
                score = -self._negamax(new_board, depth - 1, -color)
                value = max(value, score)
        return value

class NegaAlphaBetaAI(BaseAI):
    def __init__(self, game_logic, max_depth=4):
        super().__init__(game_logic)
        self.max_depth = max_depth

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        if len(available_pieces) > 12:
            chosen_piece_id = random.choice(available_pieces)
            self.game_logic.mark_piece_used(chosen_piece_id)
            return self._get_piece_by_id(chosen_piece_id)
        best_score = float('inf')
        best_piece_id = None
        for piece_id in available_pieces:
            self.game_logic.mark_piece_used(piece_id)
            score = heuristics.evaluate_piece_choice(board, self._get_piece_by_id(piece_id), self.game_logic)
            self.game_logic.available_pieces.add(piece_id)
            if score < best_score:
                best_score = score
                best_piece_id = piece_id
        if best_piece_id is not None:
            self.game_logic.mark_piece_used(best_piece_id)
            return self._get_piece_by_id(best_piece_id)
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        best_score = float('-inf')
        best_move = None
        alpha = float('-inf')
        beta = float('inf')
        for position in empty_positions:
            new_board = board.copy()
            new_board.place_piece(position, piece)
            if self.game_logic.check_win(new_board):
                return position
            score = -self._nega_alpha_beta(new_board, self.max_depth, -beta, -alpha, -1)
            if score > best_score:
                best_score = score
                best_move = position
            alpha = max(alpha, score)
        return best_move if best_move is not None else random.choice(empty_positions)

    def _nega_alpha_beta(self, board, depth, alpha, beta, color):
        if self.game_logic.check_win(board):
            return -color * 100
        if board.is_full() or depth == 0:
            return color * heuristics.evaluate_board(board, self.game_logic)
        available_pieces = self.game_logic.get_available_pieces()
        if len(available_pieces) == 0:
            return 0
        value = float('-inf')
        for position in board.get_empty_positions():
            if available_pieces:
                piece_id = available_pieces[depth % len(available_pieces)]
                piece = self._get_piece_by_id(piece_id)
                new_board = board.copy()
                new_board.place_piece(position, piece)
                score = -self._nega_alpha_beta(new_board, depth - 1, -beta, -alpha, -color)
                value = max(value, score)
                alpha = max(alpha, score)
                if alpha >= beta:
                    break
        return value

class SSSStarAI(BaseAI):
    def __init__(self, game_logic, max_depth=3):
        super().__init__(game_logic)
        self.max_depth = max_depth

    def select_piece(self, board):
        available_pieces = self.game_logic.get_available_pieces()
        if not available_pieces:
            return None
        if len(available_pieces) > 12:
            chosen_piece_id = random.choice(available_pieces)
            self.game_logic.mark_piece_used(chosen_piece_id)
            return self._get_piece_by_id(chosen_piece_id)
        best_score = float('inf')
        best_piece_id = None
        for piece_id in available_pieces:
            self.game_logic.mark_piece_used(piece_id)
            score = heuristics.evaluate_piece_choice(board, self._get_piece_by_id(piece_id), self.game_logic)
            self.game_logic.available_pieces.add(piece_id)
            if score < best_score:
                best_score = score
                best_piece_id = piece_id
        if best_piece_id is not None:
            self.game_logic.mark_piece_used(best_piece_id)
            return self._get_piece_by_id(best_piece_id)
        chosen_piece_id = random.choice(available_pieces)
        self.game_logic.mark_piece_used(chosen_piece_id)
        return self._get_piece_by_id(chosen_piece_id)

    def get_best_move(self, board, piece):
        empty_positions = board.get_empty_positions()
        if not empty_positions:
            return None
        best_move, _ = self._sss_star(board, piece, self.max_depth)
        return best_move if best_move is not None else random.choice(empty_positions)

    def _sss_star(self, board, piece, depth):
        # Priority queue for SSS* (stores (-score, move, board, piece_id, depth, color))
        open_list = PriorityQueue()
        open_list.put((-float('inf'), None, board.copy(), None, depth, 1))
        best_move = None
        best_score = float('-inf')

        while not open_list.empty():
            neg_score, move, current_board, piece_id, current_depth, color = open_list.get()
            score = -neg_score

            if current_board.is_full() or current_depth == 0:
                eval_score = color * heuristics.evaluate_board(current_board, self.game_logic)
                if eval_score > best_score:
                    best_score = eval_score
                    best_move = move if move else best_move
                continue

            if self.game_logic.check_win(current_board):
                eval_score = -color * 100
                if eval_score > best_score:
                    best_score = eval_score
                    best_move = move if move else best_move
                continue

            available_pieces = self.game_logic.get_available_pieces()
            if not piece_id:  # If no piece is selected, we're at the root move
                new_board = current_board.copy()
                new_board.place_piece(move, piece)
                if self.game_logic.check_win(new_board):
                    return move, 100
                open_list.put((-score, move, new_board, None, current_depth - 1, -color))
            else:
                for position in current_board.get_empty_positions():
                    if available_pieces:
                        next_piece_id = random.choice(available_pieces)
                        next_piece = self._get_piece_by_id(next_piece_id)
                        new_board = current_board.copy()
                        new_board.place_piece(position, next_piece)
                        eval_score = color * heuristics.evaluate_board(new_board, self.game_logic)
                        open_list.put((-eval_score, position, new_board, next_piece_id, current_depth - 1, -color))

        return best_move, best_score

def create_ai(ai_type, game_logic, depth=3):
    if ai_type == "random":
        return RandomAI(game_logic)
    elif ai_type == "greedy":
        return GreedyAI(game_logic)
    elif ai_type == "minimax":
        return MinimaxAI(game_logic, depth)
    elif ai_type == "alphabeta":
        return AlphaBetaAI(game_logic, depth)
    elif ai_type == "negamax":
        return NegamaxAI(game_logic, depth)
    elif ai_type == "negaalphabeta":
        return NegaAlphaBetaAI(game_logic, depth)
    elif ai_type == "sssstar":
        return SSSStarAI(game_logic, depth)
    else:
        print(f"Unknown AI type '{ai_type}', defaulting to Minimax")
        return MinimaxAI(game_logic, depth)