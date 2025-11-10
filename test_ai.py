from board import Board
from game_logic import GameLogic
from ai import create_ai
from pieces import create_all_pieces

def test_ai_blocks_win():
    board = Board()
    logic = GameLogic()
    ai = create_ai("minimax", logic, depth=2)

    # Simule une situation où le joueur peut gagner au prochain coup
    pieces = create_all_pieces()
    winning_piece = pieces[5]
    board.place_piece((0, 0), pieces[0])
    board.place_piece((0, 1), pieces[1])
    board.place_piece((0, 2), pieces[2])

    move = ai.get_best_move(board, winning_piece)

    assert move == (0, 3), f"L'IA aurait dû bloquer en (0,3) mais a choisi {move}"

if __name__ == "__main__":
    test_ai_blocks_win()
    print("✅ Test IA passed")
