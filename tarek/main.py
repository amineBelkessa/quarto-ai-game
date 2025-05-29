import pygame
from ui import QuartoUI
from game_logic import GameLogic
from board import Board

def main():
    pygame.init()
    board = Board()
    game_logic = GameLogic(difficulty_level=1)  # Default to level 1
    ui = QuartoUI(board, game_logic)
    ui.run()
    pygame.quit()

if __name__ == "__main__":
    main()
