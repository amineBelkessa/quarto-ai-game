from board import Board
from game_logic import GameLogic
from pieces import create_all_pieces
from ai import create_ai

def test_all_algorithms():
    # Situation simulée
    board = Board()
    logic = GameLogic()
    pieces = create_all_pieces()

    # On remplit une ligne presque gagnante
    board.place_piece((2, 0), pieces[0])
    board.place_piece((2, 1), pieces[1])
    board.place_piece((2, 2), pieces[2])
    piece_to_place = pieces[3]  # La pièce que les IA devront placer

    # Algorithmes à tester
    algorithms = ["minimax", "negamax", "al-beta", "nabeta", "sss*"]
    print("=== Test de comparaison des IA ===")
    print(f"Situation: 3 pièces placées sur la ligne 2, pièce à placer: {piece_to_place}")

    for algo in algorithms:
        ai = create_ai(algo, logic, depth=3)
        move = ai.get_best_move(board.copy(), piece_to_place)
        print(f"[{algo.upper():8}] → choisit de placer en : {move}")

# 👉 Point d’entrée
if __name__ == "__main__":
    test_all_algorithms()
