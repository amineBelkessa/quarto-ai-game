import pygame
from game import QuartoGame
from ai import QuartoAI
import pickle
import os

pygame.init()

# Set up colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Initialize game
game = QuartoGame()
ai = QuartoAI(game)

# Set up display
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Quarto Game")
font = pygame.font.SysFont(None, 24)

# Draw the board
def draw_board():
    screen.fill(WHITE)
    for i in range(5):
        pygame.draw.line(screen, BLACK, (100 * i, 0), (100 * i, 400), 2)
        pygame.draw.line(screen, BLACK, (0, 100 * i), (400, 100 * i), 2)
    for i in range(4):
        for j in range(4):
            piece = game.board[i][j]
            if piece:
                pygame.draw.rect(screen, GREEN, (100 * j + 10, 100 * i + 10, 80, 80))
                text = font.render(str(piece), True, BLACK)
                screen.blit(text, (100 * j + 10, 100 * i + 10))

def display_message(message):
    text = font.render(message, True, BLACK)
    screen.blit(text, (10, 420))

# Save and Load Functions
def save_game():
    with open("savegame.pkl", "wb") as f:
        pickle.dump(game, f)

def load_game():
    if os.path.exists("savegame.pkl"):
        with open("savegame.pkl", "rb") as f:
            return pickle.load(f)
    return None

# Game loop
def game_loop():
    running = True
    while running:
        draw_board()
        display_message("Player's Turn" if game.player_turn else "AI's Turn")

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and game.player_turn:
                x, y = pygame.mouse.get_pos()
                row, col = y // 100, x // 100
                if game.place_piece(row, col):
                    game.player_turn = False

        if not game.player_turn:
            piece = ai.find_best_move(game.current_piece)
            move, next_piece = piece
            if move:
                game.place_piece(move[0], move[1])
                game.choose_piece(next_piece)
                game.player_turn = True

        if game.check_winner():
            display_message("Game Over - Winner!")
            pygame.display.update()
            pygame.time.wait(2000)
            running = False

    pygame.quit()

if __name__ == "__main__":
    game_loop()
