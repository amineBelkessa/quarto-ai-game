import pygame
from board import Board
from game_logic import GameLogic
from ai import create_ai
from pieces import create_all_pieces

class QuartoUI:
    def __init__(self, board, game_logic):
        self.board = board
        self.game_logic = game_logic
        self.screen = pygame.display.set_mode((1000, 800))
        pygame.display.set_caption("Quarto")
        pygame.font.init()
        # Fonts
        try:
            self.title_font = pygame.font.Font("assets/Montserrat-Bold.ttf", 60)
            self.button_font = pygame.font.Font("assets/Montserrat-Regular.ttf", 30)
            self.text_font = pygame.font.Font("assets/Montserrat-Regular.ttf", 24)
        except FileNotFoundError:
            self.title_font = pygame.font.SysFont("Arial", 60, bold=True)
            self.button_font = pygame.font.SysFont("Arial", 30, bold=True)
            self.text_font = pygame.font.SysFont("Arial", 24)
        
        # Colors
        self.BG_COLOR = (220, 190, 150)  # Light beige for background
        self.BOARD_COLOR = (139, 69, 19)  # Rich brown for board
        self.TEXT_COLOR = (50, 50, 50)    # Dark gray for text
        self.BUTTON_COLOR = (70, 130, 180)  # Soft blue for buttons
        self.BUTTON_HOVER_COLOR = (50, 110, 160)  # Darker blue for hover
        self.HIGHLIGHT_COLOR = (255, 215, 0)  # Gold for highlights
        self.SHADOW_COLOR = (0, 0, 0, 50)  # Semi-transparent black for shadows
        
        # Game state
        self.state = "menu"
        self.player_starts = True
        self.algo = "Alpha-Beta"
        self.level = 1
        self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
        self.message = ""
        self.current_piece = None
        self.current_player = 0  # 0 for human, 1 for AI
        self.current_role = 0    # 0 for selecting a piece, 1 for placing a piece
        self.game_over = False
        self.winner = None
        
        # Piece images
        self.piece_images = {}
        self.all_pieces = create_all_pieces()
        for piece in self.all_pieces:
            key = (piece.height, piece.shape, piece.filling, piece.color)
            filename = f"assets/piece_{'haut' if piece.height else 'bas'}_{'rond' if piece.shape else 'carre'}_{'plein' if piece.filling else 'vide'}_{'clair' if piece.color else 'fonce'}.png"
            try:
                self.piece_images[key] = pygame.image.load(filename).convert_alpha()
                self.piece_images[key] = pygame.transform.scale(self.piece_images[key], (60, 60))
            except FileNotFoundError:
                print(f"Warning: {filename} not found")
                self.piece_images[key] = pygame.Surface((60, 60), pygame.SRCALPHA)
                color = (200, 150, 100) if piece.color else (100, 50, 0)
                shape = "circle" if piece.shape else "rect"
                if shape == "circle":
                    pygame.draw.circle(self.piece_images[key], color, (30, 30), 25, 0 if piece.filling else 3)
                else:
                    pygame.draw.rect(self.piece_images[key], color, (5, 5, 50, 50), 0 if piece.filling else 3)
                if not piece.height:
                    self.piece_images[key] = pygame.transform.scale(self.piece_images[key], (40, 40))

        # Load textures (optional, if you have them)
        try:
            self.wood_texture = pygame.image.load("assets/wood_texture.png").convert()
            self.wood_texture = pygame.transform.scale(self.wood_texture, (120, 120))
            self.parchment_texture = pygame.image.load("assets/parchment_texture.png").convert_alpha()
            self.parchment_texture = pygame.transform.scale(self.parchment_texture, (330, 560))
        except FileNotFoundError:
            self.wood_texture = None
            self.parchment_texture = None

    def draw_gradient(self, rect, color1, color2, vertical=True):
        """Draw a gradient-filled rectangle."""
        surface = pygame.Surface((rect.width, rect.height))
        if vertical:
            for y in range(rect.height):
                ratio = y / rect.height
                r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                pygame.draw.line(surface, (r, g, b), (0, y), (rect.width, y))
        else:
            for x in range(rect.width):
                ratio = x / rect.width
                r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                pygame.draw.line(surface, (r, g, b), (x, 0), (x, rect.height))
        self.screen.blit(surface, (rect.x, rect.y))

    def draw_shadow(self, rect, offset=5):
        """Draw a shadow for a rectangle."""
        shadow_rect = pygame.Rect(rect.x + offset, rect.y + offset, rect.width, rect.height)
        shadow_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        shadow_surface.fill(self.SHADOW_COLOR)
        self.screen.blit(shadow_surface, (shadow_rect.x, shadow_rect.y))

    def run(self):
        running = True
        clock = pygame.time.Clock()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.state == "menu":
                        self.handle_menu_click(event.pos)
                    elif self.state == "game":
                        self.handle_game_click(event.pos)
                elif event.type == pygame.KEYDOWN and self.game_over:
                    if event.key == pygame.K_ESCAPE:
                        self.state = "menu"
                        self.message = ""
                    elif event.key == pygame.K_r:
                        self.reset_game()

            if self.state == "menu":
                self.draw_menu()
            elif self.state == "game":
                self.draw_game()
                if not self.game_over and self.current_player == 1:
                    self.ai_turn()
                    pygame.time.delay(500)
            pygame.display.flip()
            clock.tick(60)

    def reset_game(self):
        self.board.reset()
        self.game_logic.reset()
        self.current_piece = None
        self.current_player = 0 if self.player_starts else 1
        self.current_role = 0
        self.game_over = False
        self.winner = None
        self.message = "Choisissez une pièce pour l'IA" if self.player_starts else "IA réfléchit..."
        self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
        if not self.player_starts:
            self.ai_turn()

    def draw_menu(self):
        # Gradient background
        self.draw_gradient(pygame.Rect(0, 0, 1000, 800), (240, 210, 170), (180, 140, 100))

        # Decorative border
        pygame.draw.rect(self.screen, (120, 80, 40), (20, 20, 960, 760), 5, border_radius=15)

        # Title with glow effect
        title = self.title_font.render("Quarto", True, self.HIGHLIGHT_COLOR)
        glow_surface = pygame.Surface((title.get_width() + 20, title.get_height() + 20), pygame.SRCALPHA)
        for i in range(5, 0, -1):
            alpha = 50 - i * 10
            glow = self.title_font.render("Quarto", True, (255, 215, 0, alpha))
            glow_surface.blit(glow, (10 - i, 10 - i))
        glow_surface.blit(title, (10, 10))
        self.screen.blit(glow_surface, (500 - glow_surface.get_width() // 2, 40))

        # "Who starts?" section
        self.screen.blit(self.text_font.render("Qui commence ?", True, self.TEXT_COLOR), (400, 150))
        player_button = pygame.Rect(350, 200, 150, 50)
        ai_button = pygame.Rect(550, 200, 150, 50)
        self.draw_shadow(player_button)
        self.draw_shadow(ai_button)
        pygame.draw.rect(self.screen, (0, 191, 255) if self.player_starts else (135, 206, 235), player_button, border_radius=10)
        pygame.draw.rect(self.screen, (0, 191, 255) if not self.player_starts else (135, 206, 235), ai_button, border_radius=10)
        self.screen.blit(self.button_font.render("Joueur", True, (255, 255, 255)), (player_button.x + 30, player_button.y + 10))
        self.screen.blit(self.button_font.render("IA", True, (255, 255, 255)), (ai_button.x + 50, ai_button.y + 10))

        # AI Algorithm selection
        self.screen.blit(self.text_font.render("Algorithme IA :", True, self.TEXT_COLOR), (400, 300))
        algos = ["Minimax", "Negamax", "Alpha-Beta", "Nega-Alpha-Beta", "SSS*"]
        for i, algo in enumerate(algos):
            button = pygame.Rect(300 + i * 120, 350, 110, 50)
            self.draw_shadow(button)
            color = self.BUTTON_COLOR if self.algo == algo else (135, 206, 235)
            pygame.draw.rect(self.screen, color, button, border_radius=10)
            text = self.button_font.render(algo, True, (255, 255, 255))
            self.screen.blit(text, (button.x + (button.width - text.get_width()) // 2, button.y + 10))

        # Level selection
        self.screen.blit(self.text_font.render("Niveau :", True, self.TEXT_COLOR), (400, 450))
        for i in range(1, 5):
            button = pygame.Rect(350 + (i-1) * 100, 500, 80, 50)
            self.draw_shadow(button)
            color = self.BUTTON_COLOR if self.level == i else (135, 206, 235)
            pygame.draw.rect(self.screen, color, button, border_radius=10)
            text = self.button_font.render(f"N{i}", True, (255, 255, 255))
            self.screen.blit(text, (button.x + (button.width - text.get_width()) // 2, button.y + 10))

        # Start button
        start_button = pygame.Rect(400, 600, 200, 60)
        self.draw_shadow(start_button)
        pygame.draw.rect(self.screen, (34, 139, 34), start_button, border_radius=15)
        text = self.button_font.render("Démarrer", True, (255, 255, 255))
        self.screen.blit(text, (start_button.x + (start_button.width - text.get_width()) // 2, start_button.y + 15))

    def handle_menu_click(self, pos):
        print(f"Menu click at {pos}")
        if 350 <= pos[0] <= 500 and 200 <= pos[1] <= 250:
            self.player_starts = True
        elif 550 <= pos[0] <= 700 and 200 <= pos[1] <= 250:
            self.player_starts = False
        elif 300 <= pos[0] <= 410 and 350 <= pos[1] <= 400:
            self.algo = "Minimax"
        elif 420 <= pos[0] <= 530 and 350 <= pos[1] <= 400:
            self.algo = "Negamax"
        elif 540 <= pos[0] <= 650 and 350 <= pos[1] <= 400:
            self.algo = "Alpha-Beta"
        elif 660 <= pos[0] <= 770 and 350 <= pos[1] <= 400:
            self.algo = "Nega-Alpha-Beta"
        elif 780 <= pos[0] <= 890 and 350 <= pos[1] <= 400:
            self.algo = "SSS*"
        elif 350 <= pos[0] <= 430 and 500 <= pos[1] <= 550:
            self.level = 1
        elif 450 <= pos[0] <= 530 and 500 <= pos[1] <= 550:
            self.level = 2
        elif 550 <= pos[0] <= 630 and 500 <= pos[1] <= 550:
            self.level = 3
        elif 650 <= pos[0] <= 730 and 500 <= pos[1] <= 550:
            self.level = 4
        elif 400 <= pos[0] <= 600 and 600 <= pos[1] <= 660:
            self.state = "game"
            self.board = Board()
            self.game_logic = GameLogic(self.level)
            self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
            self.current_player = 0 if self.player_starts else 1
            self.current_role = 0
            self.game_over = False
            self.winner = None
            self.message = "Choisissez une pièce pour l'IA" if self.player_starts else "IA réfléchit..."
            print(f"Game started, player_starts: {self.player_starts}, pieces available: {len(self.game_logic.get_available_pieces())}")
            if not self.player_starts:
                self.ai_turn()

    def draw_game(self):
        # Gradient background
        self.draw_gradient(pygame.Rect(0, 0, 1000, 800), (240, 210, 170), (180, 140, 100))

        # Board frame
        board_frame = pygame.Rect(280, 80, 520, 520)
        pygame.draw.rect(self.screen, (120, 80, 40), board_frame, 5, border_radius=15)
        self.draw_shadow(board_frame)

        # Draw board with wood texture
        for i in range(4):
            for j in range(4):
                cell_rect = pygame.Rect(300 + j * 120, 100 + i * 120, 120, 120)
                if self.wood_texture:
                    self.screen.blit(self.wood_texture, cell_rect)
                else:
                    pygame.draw.rect(self.screen, self.BOARD_COLOR, cell_rect)
                pygame.draw.rect(self.screen, (255, 228, 196), cell_rect, 5)
                piece = self.board.get_piece((i, j))
                if piece:
                    key = (piece.height, piece.shape, piece.filling, piece.color)
                    self.screen.blit(self.piece_images[key], (310 + j * 120, 110 + i * 120))

        # Available pieces section with parchment background
        pieces_area = pygame.Rect(40, 40, 210, 560)
        self.draw_shadow(pieces_area)
        if self.parchment_texture:
            self.screen.blit(self.parchment_texture, (40, 40))
        else:
            pygame.draw.rect(self.screen, (245, 222, 179), pieces_area, border_radius=10)
        pygame.draw.rect(self.screen, (139, 69, 19), pieces_area, 3, border_radius=10)
        title = self.text_font.render("Pièces disponibles", True, self.TEXT_COLOR)
        self.screen.blit(title, (50, 50))

        # Draw available pieces
        available_pieces = self.game_logic.get_available_pieces()
        print(f"Drawing game, pieces available: {len(available_pieces)}")
        for idx, piece_id in enumerate(available_pieces):
            piece = self.all_pieces[piece_id]
            key = (piece.height, piece.shape, piece.filling, piece.color)
            x = 50 + (idx % 4) * 70
            y = 100 + (idx // 4) * 70
            print(f"Drawing piece {idx}: {piece} at ({x}, {y})")
            piece_rect = pygame.Rect(x - 5, y - 5, 60, 60)
            self.draw_shadow(piece_rect, offset=3)
            pygame.draw.rect(self.screen, (70, 130, 180), piece_rect, 2, border_radius=5)
            self.screen.blit(self.piece_images[key], (x, y))
            if self.current_piece and self.current_piece.id == piece_id:
                pygame.draw.rect(self.screen, (255, 0, 0), piece_rect, 4, border_radius=5)

        # Current piece to place
        if self.current_piece:
            key = (self.current_piece.height, self.current_piece.shape, self.current_piece.filling, self.current_piece.color)
            label = self.text_font.render("À placer :", True, self.TEXT_COLOR)
            self.screen.blit(label, (300, 600))
            piece_rect = pygame.Rect(400, 600, 60, 60)
            self.draw_shadow(piece_rect, offset=3)
            pygame.draw.rect(self.screen, (70, 130, 180), piece_rect, 2, border_radius=5)
            self.screen.blit(self.piece_images[key], (400, 600))
        else:
            print("No current piece to place")

        # Status message with banner
        banner_rect = pygame.Rect(300, 680, 400, 50)
        self.draw_shadow(banner_rect)
        pygame.draw.rect(self.screen, (245, 222, 179), banner_rect, border_radius=10)
        pygame.draw.rect(self.screen, (139, 69, 19), banner_rect, 3, border_radius=10)
        text = self.text_font.render(self.message, True, self.TEXT_COLOR)
        self.screen.blit(text, (banner_rect.x + (banner_rect.width - text.get_width()) // 2, banner_rect.y + 10))

        # Game over message
        if self.game_over:
            if self.winner == 0:
                self.message = "Joueur gagne !"
            elif self.winner == 1:
                self.message = "IA gagne !"
            else:
                self.message = "Partie nulle !"
            banner_rect = pygame.Rect(300, 680, 400, 50)
            pygame.draw.rect(self.screen, (245, 222, 179), banner_rect, border_radius=10)
            pygame.draw.rect(self.screen, (139, 69, 19), banner_rect, 3, border_radius=10)
            text = self.text_font.render(self.message, True, self.TEXT_COLOR)
            self.screen.blit(text, (banner_rect.x + (banner_rect.width - text.get_width()) // 2, banner_rect.y + 10))
            restart_text = self.text_font.render("Appuyez sur R pour rejouer ou ESC pour le menu", True, self.HIGHLIGHT_COLOR)
            self.screen.blit(restart_text, (500 - restart_text.get_width() // 2, 750))

    def handle_game_click(self, pos):
        if self.game_over:
            return

        print(f"Game click at {pos}, player: {self.current_player}, role: {self.current_role}")
        if self.current_player == 0:  # Human's turn
            if self.current_role == 0:  # Human selects a piece for AI to place
                idx = ((pos[1] - 100) // 70) * 4 + (pos[0] - 50) // 70
                available_pieces = self.game_logic.get_available_pieces()
                print(f"Piece click: index {idx}, pos {pos}")
                if 50 <= pos[0] <= 330 and 100 <= pos[1] <= 660 and 0 <= idx < len(available_pieces):
                    piece_id = available_pieces[idx]
                    self.current_piece = self.all_pieces[piece_id]
                    self.game_logic.mark_piece_used(piece_id)
                    self.message = "IA réfléchit..."
                    self.current_role = 1
                    self.current_player = 1  # AI places the piece
                else:
                    print("Invalid piece index")
            else:  # Human places the piece selected by AI
                row = (pos[1] - 100) // 120
                col = (pos[0] - 300) // 120
                if 0 <= row < 4 and 0 <= col < 4 and self.current_piece:
                    print(f"Board click: row {row}, col {col}")
                    if self.board.place_piece((row, col), self.current_piece):
                        if self.game_logic.check_win(self.board):
                            self.game_over = True
                            self.winner = 0  # Human wins
                        elif self.board.is_full():
                            self.game_over = True
                            self.winner = None
                        else:
                            self.current_piece = None
                            self.current_role = 0
                            self.current_player = 0  # Human selects next piece for AI
                            self.message = "Choisissez une pièce pour l'IA"

    def ai_turn(self):
        print(f"AI turn started, role: {self.current_role}, piece: {self.current_piece}")
        if self.current_role == 0:  # AI selects a piece for human to place
            self.message = "IA réfléchit..."
            pygame.display.flip()
            self.current_piece = self.ai.select_piece(self.board)
            if self.current_piece:
                self.message = "Cliquez sur une case pour placer la pièce"
                self.current_role = 1
                self.current_player = 0  # Human places the piece
            else:
                self.message = "Aucune pièce à placer !"
                self.game_over = True
                self.winner = None
                print("AI turn skipped: no piece available")
        else:  # AI places the piece selected by human
            self.message = "IA réfléchit..."
            pygame.display.flip()
            position = self.ai.get_best_move(self.board, self.current_piece)
            if position:
                self.board.place_piece(position, self.current_piece)
                if self.game_logic.check_win(self.board):
                    self.game_over = True
                    self.winner = 1  # AI wins
                elif self.board.is_full():
                    self.game_over = True
                    self.winner = None
                else:
                    self.current_piece = None
                    self.current_role = 0
                    self.current_player = 1  # AI selects next piece for human
                    self.message = "IA réfléchit..."
            else:
                self.message = "IA ne peut pas jouer !"
                self.game_over = True
                self.winner = None
                print("AI failed to find a position")
