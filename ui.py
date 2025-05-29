import glob

import pygame
from board import Board
from game_logic import GameLogic
from ai import create_ai
from pieces import create_all_pieces

class QuartoUI:
    def __init__(self, board, game_logic):
        self.board = board
        self.game_logic = game_logic
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.state = "intro1"  # à la place de "intro"
        self.intro_start_time = None
        self.screen_width, self.screen_height = self.screen.get_size()
        self.menu_buttons = {}
        self.hovered_buttons = {}
        self.hovered_buttons = {}
        self.voice_played = False
        self.cutscene_music_played = False




        pygame.display.set_caption("Quarto - GIL Edition")
        pygame.font.init()



        # Animation vidéo fond menu
        self.video_frames = []
        self.current_frame = 0
        self.last_frame_time = 0
        self.frame_delay = 1000 // 24  # 24 fps

        # Cutscene video (après intro, avant menu)
        self.cutscene_frames = []
        cutscene_folder = "assets/intro_video_frames"
        cutscene_files = sorted(glob.glob(f"{cutscene_folder}/*.png"))

        for frame_path in cutscene_files:
            try:
                frame = pygame.image.load(frame_path).convert()
                self.cutscene_frames.append(frame)
            except Exception as e:
                print(f"Erreur chargement cutscene {frame_path}: {e}")
                break

        self.cutscene_index = 0
        self.cutscene_frame_delay = 1000 // 24  # 24 FPS
        self.last_cutscene_frame_time = 0

        frame_folder = "assets/menu_video_frames"
        frame_files = sorted(glob.glob(f"{frame_folder}/*.png"))
        for frame_path in frame_files:
            try:
                frame = pygame.image.load(frame_path).convert()
                self.video_frames.append(frame)
            except Exception as e:
                print(f"Erreur chargement {frame_path}: {e}")
                break

        # Intro sonore uniquement ici
        try:
            self.intro_sound = pygame.mixer.Sound("assets/intro.wav")
            self.intro_sound.play()
        except:
            self.intro_sound = None

        try:
            self.hover_sound = pygame.mixer.Sound("assets/hover.wav")
            self.hover_sound.set_volume(0.5)
            self.hover_sound_played = False
        except:
            self.hover_sound = None


# Fonts
        try:
            self.title_font = pygame.font.Font("assets/orbitron.ttf", 50)
            self.button_font = pygame.font.Font("assets/orbitron.ttf", 27)
            self.text_font = pygame.font.Font("assets/orbitron.ttf", 30)
        except FileNotFoundError:
            self.title_font = pygame.font.SysFont("Comic Sans MS", 80, bold=True)
            self.button_font = pygame.font.SysFont("Comic Sans MS", 40, bold=True)
            self.text_font = pygame.font.SysFont("Comic Sans MS", 30)
        self.game_video_frames = []
        self.game_current_frame = 0
        self.game_last_frame_time = 0
        self.game_frame_delay = 1000 // 24  # 24 fps

        game_frame_folder = "assets/game_video_frames"
        game_frame_files = sorted(glob.glob(f"{game_frame_folder}/*.png"))

        for frame_path in game_frame_files:
            try:
                frame = pygame.image.load(frame_path).convert()
                self.game_video_frames.append(frame)
            except Exception as e:
                print(f"Erreur chargement frame jeu {frame_path}: {e}")
                break

        # Colors
        self.BG_COLOR = (10, 10, 30)
        self.BOARD_COLOR = (20, 20, 60)
        self.TEXT_COLOR = (0, 255, 255)
        self.BUTTON_COLOR = (0, 170, 255)
        self.BUTTON_HOVER_COLOR = (0, 120, 200)
        self.HIGHLIGHT_COLOR = (255, 255, 100)
        self.SHADOW_COLOR = (0, 0, 50, 80)
        self.PLAYER_COLOR = (0, 255, 180)
        self.AI_COLOR = (255, 100, 100)

        # Game state
        self.player_starts = True
        self.algo = "Alpha-Beta"
        self.level = 1
        self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
        self.message = ""
        self.current_piece = None
        self.current_player = 0
        self.current_role = 0
        self.game_over = False
        self.winner = None

        # Pièces
        self.piece_images = {}
        self.all_pieces = create_all_pieces()
        for piece in self.all_pieces:
            key = (piece.height, piece.shape, piece.filling, piece.color)
            filename = f"assets/piece_{'haut' if piece.height else 'bas'}_{'rond' if piece.shape else 'carre'}_{'plein' if piece.filling else 'vide'}_{'clair' if piece.color else 'fonce'}.png"
            try:
                img = pygame.image.load(filename).convert_alpha()
                img = pygame.transform.scale(img, (80, 80))
                self.piece_images[key] = img
            except FileNotFoundError:
                print(f"Warning: {filename} not found")
                surf = pygame.Surface((80, 80), pygame.SRCALPHA)
                color = (200, 150, 100) if piece.color else (100, 50, 0)
                if piece.shape:
                    pygame.draw.circle(surf, color, (40, 40), 35, 0 if piece.filling else 3)
                else:
                    pygame.draw.rect(surf, color, (5, 5, 70, 70), 0 if piece.filling else 3)
                if not piece.height:
                    surf = pygame.transform.scale(surf, (60, 60))
                self.piece_images[key] = surf

        # Thème chat
        try:
            self.cat_background = pygame.image.load("assets/cat_paw_background.png").convert_alpha()
            self.cat_background = pygame.transform.scale(self.cat_background, (1200, 900))
            self.player_cat = pygame.image.load("assets/player_cat.png").convert_alpha()
            self.player_cat = pygame.transform.scale(self.player_cat, (50, 50))
            self.ai_cat = pygame.image.load("assets/ai_cat.png").convert_alpha()
            self.ai_cat = pygame.transform.scale(self.ai_cat, (50, 50))
        except FileNotFoundError:
            self.cat_background = None
            self.player_cat = None
            self.ai_cat = None


        try:
            self.voice_start = pygame.mixer.Sound("assets/voice/start_game.wav")
            self.voice_win = pygame.mixer.Sound("assets/voice/player_wins.wav")
            self.voice_lose = pygame.mixer.Sound("assets/voice/ai_wins.wav")
        except pygame.error as e:
            print(f"Erreur chargement voix : {e}")
            self.voice_start = self.voice_win = self.voice_lose = None


# Mixer et sons
        pygame.mixer.init()

        # ❌ Ne charge pas la musique ici (on le fera après l’intro)
        self.music_loaded = False

        try:
            self.click_sound = pygame.mixer.Sound("assets/clic.wav")
            self.click_sound.set_volume(0.5)
        except pygame.error as e:
            print(f"Erreur chargement clic.wav : {e}")
            self.click_sound = None

    def draw_gradient(self, rect, color1, color2, vertical=True):
        surface = pygame.Surface((rect.width, rect.height))
        if vertical:
            for y in range(rect.height):
                ratio = y / rect.height
                r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                pygame.draw.line(surface, (r, g, b), (0, y), (rect.width, y))
        self.screen.blit(surface, (rect.x, rect.y))

    def draw_cutscene(self):
        # 🟢 Joue la musique une seule fois au début de la cutscene
        if not self.cutscene_music_played:
            try:
                pygame.mixer.music.load("assets/intro_ps2_style.wav")
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play()
                self.cutscene_music_played = True
            except pygame.error as e:
                print(f"Erreur lecture musique PS2-style : {e}")

        now = pygame.time.get_ticks()
        if now - self.last_cutscene_frame_time > self.cutscene_frame_delay:
            self.cutscene_index += 1
            self.last_cutscene_frame_time = now

        if self.cutscene_index < len(self.cutscene_frames):
            frame = pygame.transform.scale(
                self.cutscene_frames[self.cutscene_index],
                (self.screen_width, self.screen_height)
            )
            self.screen.blit(frame, (0, 0))

            skip_text = self.text_font.render("Appuyez pour passer", True, (255, 255, 255))
            self.screen.blit(skip_text, skip_text.get_rect(bottomright=(self.screen_width - 20, self.screen_height - 20)))

        else:
            self.state = "menu"
            if not self.music_loaded:
                try:
                    pygame.mixer.music.load("assets/stranger-things-124008.mp3")
                    pygame.mixer.music.set_volume(0.3)
                    pygame.mixer.music.play(-1)
                    self.music_loaded = True
                except pygame.error as e:
                    print(f"Erreur chargement musique principale : {e}")

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                self.state = "menu"
                if not self.music_loaded:
                    try:
                        pygame.mixer.music.load("assets/stranger-things-124008.mp3")
                        pygame.mixer.music.set_volume(0.3)
                        pygame.mixer.music.play(-1)
                        self.music_loaded = True
                    except pygame.error as e:
                        print(f"Erreur lecture musique : {e}")


        # Skip possible avec n'importe quelle touche
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                self.state = "menu"
                if not self.music_loaded:
                    try:
                        pygame.mixer.music.load("assets/stranger-things-124008.mp3")
                        pygame.mixer.music.set_volume(0.3)
                        pygame.mixer.music.play(-1)
                        self.music_loaded = True
                    except pygame.error as e:
                        print(f"Erreur chargement musique : {e}")


    def draw_intro1(self):
        if self.intro_start_time is None:
            self.intro_start_time = pygame.time.get_ticks()

        elapsed = pygame.time.get_ticks() - self.intro_start_time

        # Fond noir
        self.screen.fill((0, 0, 0))

        # Texte principal
        title = self.title_font.render("GIL Studio présente", True, (255, 255, 255))
        subtitle = self.text_font.render("Un jeu réalisé par :", True, (200, 200, 200))

        self.screen.blit(title, title.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 100)))
        self.screen.blit(subtitle, subtitle.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 30)))

        # Noms de l’équipe
        names = [
            "DOUNIA CHEIKH",
            "DAHIA MOKRANE",
            "AMINE BELKESSA",
            "TAREK MOUSSAOUI",
        ]

        for i, name in enumerate(names):
            name_surf = self.text_font.render(name, True, (180, 180, 180))
            self.screen.blit(name_surf, name_surf.get_rect(center=(
                self.screen_width // 2,
                self.screen_height // 2 + 30 + i * 40
            )))

        # Transition vers intro2 après 3 secondes
        if elapsed > 3000:
            self.state = "intro2"
            self.intro_start_time = pygame.time.get_ticks()

    def draw_intro2(self):
        elapsed = pygame.time.get_ticks() - self.intro_start_time
        self.screen.fill((0, 0, 0))
        title = self.title_font.render("Encadré par :", True, (255, 255, 255))
        prof = self.text_font.render("Carla Selmi", True, (255, 215, 0))
        groupe = self.text_font.render("Master 1 Génie Logiciel 2024-2025", True, (200, 200, 200))

        self.screen.blit(title, title.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 60)))
        self.screen.blit(prof, prof.get_rect(center=(self.screen_width // 2, self.screen_height // 2)))
        self.screen.blit(groupe, groupe.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 50)))

        if elapsed > 3000:
            self.state = "cutscene"

    def draw_shadow(self, rect, offset=5):
        shadow_rect = pygame.Rect(rect.x + offset, rect.y + offset, rect.width, rect.height)
        shadow_surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        shadow_surface.fill(self.SHADOW_COLOR)
        self.screen.blit(shadow_surface, (shadow_rect.x, shadow_rect.y))

    def draw_cat_paw_border(self, rect, paw_size=30):
        paw_color = (139, 69, 19)
        for x in range(rect.x, rect.x + rect.width, paw_size * 2):
            pygame.draw.circle(self.screen, paw_color, (x, rect.y), paw_size // 2)
            pygame.draw.circle(self.screen, paw_color, (x, rect.y + rect.height), paw_size // 2)
        for y in range(rect.y, rect.y + rect.height, paw_size * 2):
            pygame.draw.circle(self.screen, paw_color, (rect.x, y), paw_size // 2)
            pygame.draw.circle(self.screen, paw_color, (rect.x + rect.width, y), paw_size // 2)

    def run(self):
        running = True
        clock = pygame.time.Clock()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.state == "game" and self.game_over:
                            self.state = "menu"
                            self.message = ""
                        elif self.state == "menu":
                            running = False  # quitte complètement si on est déjà dans le menu
                    elif event.key == pygame.K_r and self.game_over:
                        self.reset_game()
                    elif event.key == pygame.K_F11:
                        pygame.display.toggle_fullscreen()

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.state == "menu":
                        self.handle_menu_click(event.pos)
                    elif self.state == "game":
                        self.handle_game_click(event.pos)

            # Redessine selon l'état
            if self.state == "intro1":
                self.draw_intro1()
            elif self.state == "intro2":
                self.draw_intro2()
            elif self.state == "cutscene":
                self.draw_cutscene()
            elif self.state == "menu":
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
        self.voice_played = False
        self.message = "Choisissez une pièce pour l'IA" if self.player_starts else "IA réfléchit..."
        self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
        if not self.player_starts:
            self.ai_turn()
    def draw_button(self, rect, text, selected=False):
        # Glow et ombre
        self.draw_shadow(rect, offset=6)
        glow_surface = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(glow_surface, (0, 255, 255, 60), glow_surface.get_rect(), border_radius=15)
        self.screen.blit(glow_surface, rect.topleft)

        # Détection hover
        mouse_pos = pygame.mouse.get_pos()
        hovered = rect.collidepoint(mouse_pos)
        color = self.BUTTON_COLOR if selected or hovered else self.BUTTON_HOVER_COLOR
        pygame.draw.rect(self.screen, color, rect, border_radius=15)

        # Texte centré
        txt = self.button_font.render(text, True, (255, 255, 255))
        self.screen.blit(txt, (rect.x + (rect.width - txt.get_width()) // 2, rect.y + 12))

        # Son hover - une seule fois par entrée
        if hovered and not self.hovered_buttons.get(text, False):
            if self.click_sound:  # ou self.hover_sound si tu as un autre son
                self.click_sound.play()
            self.hovered_buttons[text] = True
        elif not hovered:
            self.hovered_buttons[text] = False

    def draw_glass_button(self, rect, text, selected=False, hovered=False, highlight=False):
        border_color = (0, 170, 255) if selected or hovered or highlight else (100, 100, 100)
        fill = pygame.Surface(rect.size, pygame.SRCALPHA)
        fill.fill((255, 255, 255, 30))  # effet verre dépoli

        pygame.draw.rect(self.screen, border_color, rect, border_radius=14, width=2)
        self.screen.blit(fill, rect.topleft)

        txt = self.button_font.render(text, True, (255, 255, 255))
        self.screen.blit(txt, (rect.x + (rect.width - txt.get_width()) // 2, rect.y + 12))



    def draw_menu(self):
        screen_w, screen_h = self.screen.get_size()
        center_x = screen_w // 2
        self.menu_buttons = {}

        mouse_pos = pygame.mouse.get_pos()
        now = pygame.time.get_ticks()




    # --- Fond animé ou gradient ---
        if self.video_frames:
            if now - self.last_frame_time > self.frame_delay:
                self.current_frame = (self.current_frame + 1) % len(self.video_frames)
                self.last_frame_time = now
            frame = pygame.transform.scale(self.video_frames[self.current_frame], (screen_w, screen_h))
            self.screen.blit(frame, (0, 0))
        else:
            self.draw_gradient(pygame.Rect(0, 0, screen_w, screen_h), (20, 20, 30), (10, 10, 20))

        # --- Overlay noir semi-transparent ---
        overlay = pygame.Surface((screen_w, screen_h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 140))
        self.screen.blit(overlay, (0, 0))

        # --- Titre ---
        title = self.title_font.render("Quarto - GIL Edition", True, self.HIGHLIGHT_COLOR)
        self.screen.blit(title, title.get_rect(center=(center_x, 80)))

        section_y = 170
        spacing_y = 100
        button_h = 60
        button_w = 200

        # === Bloc : Qui commence ? ===
        label = self.text_font.render("Qui commence ?", True, self.TEXT_COLOR)
        self.screen.blit(label, (center_x - label.get_width() // 2, section_y))
        section_y += 40
        for i, (text, selected) in enumerate([("Joueur", self.player_starts), ("IA", not self.player_starts)]):
            rect = pygame.Rect(center_x - button_w - 10 + i * (button_w + 20), section_y, button_w, button_h)
            self.menu_buttons[text.lower()] = rect
            hovered = rect.collidepoint(mouse_pos)
            self.draw_glass_button(rect, text, selected, hovered)
        section_y += spacing_y

        # === Bloc : Algorithme IA ===
        label = self.text_font.render("Algorithme IA :", True, self.TEXT_COLOR)
        self.screen.blit(label, (center_x - label.get_width() // 2, section_y))
        section_y += 40
        algos = ["Minimax", "Negamax", "Al-Beta", "NABeta", "SSS*"]
        for i, algo in enumerate(algos):
            row = i // 3
            col = i % 3
            x = center_x - 230 + col * (button_w + 10)
            y = section_y + row * (button_h + 10)
            rect = pygame.Rect(x, y, button_w, button_h)
            self.menu_buttons[algo.lower()] = rect
            selected = self.algo.lower() == algo.lower()
            hovered = rect.collidepoint(mouse_pos)
            self.draw_glass_button(rect, algo, selected, hovered)
        section_y += 2 * (button_h + 10) + 20

        # === Bloc : Niveau ===
        label = self.text_font.render("Niveau :", True, self.TEXT_COLOR)
        self.screen.blit(label, (center_x - label.get_width() // 2, section_y))
        section_y += 40
        for i in range(1, 5):
            rect = pygame.Rect(center_x - 230 + (i - 1) * (120 + 20), section_y, 100, button_h)
            self.menu_buttons[f"n{i}"] = rect
            selected = self.level == i
            hovered = rect.collidepoint(mouse_pos)
            self.draw_glass_button(rect, f"N{i}", selected, hovered)

        # === Bouton Démarrer ===
        start_rect = pygame.Rect(center_x - 150, screen_h - 120, 300, 70)
        self.menu_buttons["start"] = start_rect
        hovered = start_rect.collidepoint(mouse_pos)
        self.draw_glass_button(start_rect, "Démarrer", selected=False, hovered=hovered, highlight=True)

    def handle_menu_click(self, pos):
        if self.click_sound:
            self.click_sound.play()

        for key, rect in self.menu_buttons.items():
            if rect.collidepoint(pos):
                match key:
                    case "joueur":
                        self.player_starts = True
                    case "ia":
                        self.player_starts = False
                    case "minimax" | "negamax":
                        self.algo = key.capitalize()
                    case "al-beta":
                        self.algo = "al-beta"
                    case "nabeta":
                        self.algo = "nabeta"
                    case "sss*":
                        self.algo = "SSS*"
                    case _ if key.startswith("n") and key[1:].isdigit():
                        self.level = int(key[1:])
                    case "start":
                        self.state = "game"
                        self.board = Board()
                        self.game_logic = GameLogic(self.level)
                        self.ai = create_ai(self.algo.lower(), self.game_logic, depth=self.level + 1)
                        self.current_player = 0 if self.player_starts else 1
                        self.current_role = 0
                        self.game_over = False
                        self.winner = None
                        self.message = "Choisissez une pièce pour l'IA" if self.player_starts else "IA réfléchit..."
                        print(f"[DEBUG] Game started: algo={self.algo}, level={self.level}, player_starts={self.player_starts}")
                        if not self.player_starts:
                            self.ai_turn()
                        if self.voice_start:
                            self.voice_start.play()

                break


    def draw_game(self):
        # === Fond animé pendant la partie ===
        now = pygame.time.get_ticks()
        if self.game_video_frames:
            if now - self.game_last_frame_time > self.game_frame_delay:
                self.game_current_frame = (self.game_current_frame + 1) % len(self.game_video_frames)
                self.game_last_frame_time = now
            game_frame = pygame.transform.scale(self.game_video_frames[self.game_current_frame], self.screen.get_size())
            self.screen.blit(game_frame, (0, 0))
        else:
            self.screen.fill((15, 15, 30))  # fallback



        w, h = self.screen.get_size()

        # === Cadre du plateau (glow) ===
        board_size = min(w * 0.45, h * 0.6)
        board_x = int(w * 0.5 - board_size * 0.5)
        board_y = int(h * 0.13)
        pygame.draw.rect(self.screen, (0, 200, 255), pygame.Rect(board_x - 10, board_y - 10, board_size + 20, board_size + 20), border_radius=25)
        pygame.draw.rect(self.screen, (0, 100, 150), pygame.Rect(board_x, board_y, board_size, board_size), border_radius=20)

        # === Indicateur de tour ===
        turn_color = self.PLAYER_COLOR if self.current_player == 0 else self.AI_COLOR
        turn_text = "Tour du Joueur" if self.current_player == 0 else "Tour de l'IA"
        turn_surface = self.text_font.render(turn_text, True, turn_color)
        self.screen.blit(turn_surface, (w // 2 - turn_surface.get_width() // 2, 20))
        # === Mise en évidence des cases gagnantes ===
        winning_positions = []
        if self.game_over and hasattr(self.game_logic, "winning_line"):
            winning_positions = self.game_logic.winning_line
            # === Zone droite : Infos complémentaires ===
        right_panel = pygame.Rect(w - 280, 80, 240, h - 160)
        pygame.draw.rect(self.screen, (20, 20, 40), right_panel, border_radius=20)
        pygame.draw.rect(self.screen, (0, 200, 255), right_panel, 2, border_radius=20)

        # === Affichage attribut commun ===
        attr_text = "Aucun"  # valeur par défaut

        if self.game_over and winning_positions:
            common_attrs = self.get_common_attributes(winning_positions)
            if common_attrs:
                attr_text = ", ".join(common_attrs)
                font_attr = pygame.font.Font("assets/orbitron.ttf", 20)
                info = font_attr.render(f"Attribut commun : {attr_text}", True, (255, 215, 0))
                self.screen.blit(info, (w // 2 - info.get_width() // 2, board_y - 40))

        # Puis toujours afficher sur le panneau de droite
        attr_label = self.text_font.render("Attribut:", True, (255, 255, 255))
        attr_value = self.text_font.render(attr_text, True, (255, 215, 0))
        self.screen.blit(attr_label, (right_panel.x + 20, right_panel.y + 533))
        self.screen.blit(attr_value, (right_panel.x + 20, right_panel.y + 563))


# === Grille du plateau ===
        cell_size = board_size // 4
        for i in range(4):
            for j in range(4):
                x = board_x + j * cell_size
                y = board_y + i * cell_size
                rect = pygame.Rect(x, y, cell_size - 10, cell_size - 10)

                # Jaune si la case fait partie de la ligne gagnante
                is_winning = (i, j) in winning_positions
                border_color = (255, 255, 0) if is_winning else (0, 180, 255)

                # Dessin de la case
                pygame.draw.rect(self.screen, (30, 30, 60), rect, border_radius=10)
                pygame.draw.rect(self.screen, border_color, rect, 2, border_radius=10)

                # Pièce à dessiner s'il y en a une
                piece = self.board.get_piece((i, j))
                if piece:
                    key = (piece.height, piece.shape, piece.filling, piece.color)
                    img = self.piece_images[key]
                    scale = 0.4 if not piece.height else 0.5
                    img = pygame.transform.scale(img, (int(cell_size * scale), int(cell_size * scale)))
                    self.screen.blit(img, (
                        x + (cell_size - img.get_width()) // 2,
                        y + (cell_size - img.get_height()) // 2
                    ))


        # === Pièces disponibles ===
        panel_rect = pygame.Rect(40, 80, 250, h - 160)
        panel_surface = pygame.Surface(panel_rect.size, pygame.SRCALPHA)
        panel_surface.fill((20, 20, 40, 180))  # 180 = opacité (sur 255)
        pygame.draw.rect(panel_surface, (0, 200, 255, 220), panel_surface.get_rect(), 2, border_radius=20)
        self.screen.blit(panel_surface, panel_rect.topleft)

        title = self.text_font.render("disponibles", True, (0, 200, 255))
        self.screen.blit(title, (panel_rect.x + 10, panel_rect.y + 10))

        available_pieces = self.game_logic.get_available_pieces()


        # Calcul dynamique pour tout faire tenir proprement
        cols = 2
        rows = (len(available_pieces) + cols - 1) // cols  # ceil division
        max_height = panel_rect.height - 100
        spacing_y = max_height // rows
        spacing_x = 100  # espacement horizontal constant
        piece_size = int(spacing_y * 0.7)  # taille plus petite

        for idx, piece_id in enumerate(available_pieces):
            piece = self.all_pieces[piece_id]
            key = (piece.height, piece.shape, piece.filling, piece.color)
            col = idx % cols
            row = idx // cols

            x = panel_rect.x + 20 + col * spacing_x
            y = panel_rect.y + 50 + row * spacing_y

            rect = pygame.Rect(x - 5, y - 5, piece_size + 10, piece_size + 10)
            pygame.draw.rect(self.screen, (0, 100, 150), rect, border_radius=10)
            pygame.draw.rect(self.screen, (0, 255, 255), rect, 2, border_radius=10)

            img = self.piece_images[key]
            scale = 0.75 if not piece.height else 1.0
            img = pygame.transform.scale(img, (int(piece_size * scale), int(piece_size * scale)))

            self.screen.blit(img, (
                rect.x + (rect.width - img.get_width()) // 2,
                rect.y + (rect.height - img.get_height()) // 2
            ))

            if self.current_piece and self.current_piece.id == piece_id:
                pygame.draw.rect(self.screen, (255, 0, 0), rect, 4, border_radius=10)

        # === Titre zone droite ===
        right_title = self.text_font.render("Infos", True, (0, 200, 255))
        self.screen.blit(right_title, (right_panel.x + 70, right_panel.y + 10))

            # === Tour actuel ===
        turn_label = self.text_font.render("Tour :", True, (255, 255, 255))
        turn_value = self.text_font.render("Joueur" if self.current_player == 0 else "IA", True, (255, 180, 0))
        self.screen.blit(turn_label, (right_panel.x + 11, right_panel.y + 60))
        self.screen.blit(turn_value, (right_panel.x + 100, right_panel.y + 60))

            # === Difficulté IA (exemple) ===
        difficulty_label = self.text_font.render("Difficulté :", True, (255, 255, 255))
        difficulty_value = self.text_font.render("Moyenne", True, (0, 255, 200))
        self.screen.blit(difficulty_label, (right_panel.x + 20, right_panel.y + 100))
        self.screen.blit(difficulty_value, (right_panel.x + 20, right_panel.y + 130))

            # === Temps de jeu (optionnel) ===
        elapsed_time = pygame.time.get_ticks() // 1000
        minutes = elapsed_time // 60
        seconds = elapsed_time % 60
        time_label = self.text_font.render("Temps :", True, (255, 255, 255))
        time_value = self.text_font.render(f"{minutes:02}:{seconds:02}", True, (255, 255, 255))
        self.screen.blit(time_label, (right_panel.x + 20, right_panel.y + 180))
        self.screen.blit(time_value, (right_panel.x + 20, right_panel.y + 210))

            # === Pièce à placer ===
        if self.current_piece:
            key = (self.current_piece.height, self.current_piece.shape, self.current_piece.filling, self.current_piece.color)
            label = self.text_font.render("À placer :", True, (255, 255, 255))
            self.screen.blit(label, (right_panel.x + 20, right_panel.y + 270))
            rect = pygame.Rect(right_panel.x + 20, right_panel.y + 310, 80, 80)
            pygame.draw.rect(self.screen, (50, 50, 80), rect, border_radius=10)
            pygame.draw.rect(self.screen, (255, 255, 255), rect, 2, border_radius=10)
            img = self.piece_images[key]
            if not self.current_piece.height:
                img = pygame.transform.scale(img, (60, 60))
            self.screen.blit(img, (rect.x + 10, rect.y + 10))

                        # === Conseil / Tip / État ===
            tip_label = self.text_font.render("Conseil :", True, (255, 255, 255))
            self.screen.blit(tip_label, (right_panel.x + 20, right_panel.y + 420))

                # Texte du conseil découpé automatiquement (multi-ligne)
            def draw_wrapped_text(text, x, y, max_width, font, color):
                words = text.split(" ")
                lines = []
                current_line = ""
                for word in words:
                    test_line = current_line + word + " "
                    if font.size(test_line)[0] <= max_width:
                        current_line = test_line
                    else:
                        lines.append(current_line)
                        current_line = word + " "
                lines.append(current_line)

                for i, line in enumerate(lines):
                    rendered = font.render(line.strip(), True, color)
                    self.screen.blit(rendered, (x, y + i * (font.get_height() + 2)))

                # Appel (avec police plus petite pour éviter le chevauchement)
            small_font = pygame.font.Font("assets/orbitron.ttf", 24) if "orbitron.ttf" in pygame.font.get_fonts() else pygame.font.SysFont("Arial", 22)

            tip_text = "Essayez d'empêcher une ligne avec des attributs communs."
            draw_wrapped_text(tip_text, right_panel.x + 20, right_panel.y + 450, right_panel.width - 40, small_font, (180, 180, 180))


# === Message banner ===
        banner = pygame.Rect(int(w * 0.3), h - 100, int(w * 0.4), 50)
        pygame.draw.rect(self.screen, (30, 30, 50), banner, border_radius=15)
        pygame.draw.rect(self.screen, (0, 255, 255), banner, 2, border_radius=15)
        status = self.text_font.render(self.message, True, (255, 255, 255))
        self.screen.blit(status, (banner.x + (banner.width - status.get_width()) // 2, banner.y + 12))


        # === Fin de partie === (avec police plus petite)
        end_font = pygame.font.Font("assets/orbitron.ttf", 22) if "orbitron.ttf" in pygame.font.get_fonts() else pygame.font.SysFont("Arial", 24)

        if self.game_over:
            msg = "🎉 Joueur gagne !" if self.winner == 0 else "💻 IA gagne !" if self.winner == 1 else "🤝 Partie nulle !"
            over_text = end_font.render(msg, True, (255, 255, 0))
            self.screen.blit(over_text, (w // 2 - over_text.get_width() // 2, h - 200))

            hint_text = end_font.render("Appuyez sur R pour rejouer ou ESC pour le menu", True, (180, 180, 180))
            self.screen.blit(hint_text, (w // 2 - hint_text.get_width() // 2, h - 40))
            if self.game_over and not self.voice_played:
                if self.winner == 0 and self.voice_win:
                    self.voice_win.play()
                    self.voice_played = True
                elif self.winner == 1 and self.voice_lose:
                    self.voice_lose.play()
                    self.voice_played = True


    def handle_game_click(self, pos):
        if self.game_over:
            return

        w, h = self.screen.get_size()
        board_size = min(w * 0.45, h * 0.6)
        board_x = int(w * 0.5 - board_size * 0.5)
        board_y = int(h * 0.13)
        cell_size = board_size // 4

        panel_x, panel_y = 60, 80
        panel_w, panel_h = 280, h - 160
        piece_x_offset = 80
        piece_y_offset = 140

        print(f"Game click at {pos}, player: {self.current_player}, role: {self.current_role}")

        if self.current_player == 0:
            if self.current_role == 0:  # Choisir une pièce
                available_pieces = self.game_logic.get_available_pieces()
                cols = 2
                rows = (len(available_pieces) + cols - 1) // cols
                max_height = self.screen.get_height() - 160 - 100
                spacing_y = max_height // rows
                spacing_x = 100
                piece_size = int(spacing_y * 0.7)

                for idx, piece_id in enumerate(available_pieces):
                    col = idx % cols
                    row = idx // cols
                    x = 40 + 20 + col * spacing_x
                    y = 80 + 50 + row * spacing_y
                    rect = pygame.Rect(x - 5, y - 5, piece_size + 10, piece_size + 10)

                    if rect.collidepoint(pos):
                        self.current_piece = self.all_pieces[piece_id]
                        self.game_logic.mark_piece_used(piece_id)
                        self.message = "IA réfléchit..."
                        self.current_role = 1
                        self.current_player = 1
                        return


            else:  # Placer la pièce sur le plateau
                for i in range(4):
                    for j in range(4):
                        x = board_x + j * cell_size
                        y = board_y + i * cell_size
                        rect = pygame.Rect(x, y, cell_size - 10, cell_size - 10)
                        if rect.collidepoint(pos):
                            if self.board.place_piece((i, j), self.current_piece):
                                if self.game_logic.check_win(self.board):
                                    self.game_over = True
                                    self.winner = 0
                                elif self.board.is_full():
                                    self.game_over = True
                                    self.winner = None
                                else:
                                    self.current_piece = None
                                    self.current_role = 0
                                    self.current_player = 0
                                    self.message = "Choisissez une pièce pour l'IA"
                            return

    def get_common_attributes(self, positions):
        pieces = [self.board.get_piece(pos) for pos in positions]
        print(f"[DEBUG] Positions gagnantes : {positions}")
        print(f"[DEBUG] Pièces analysées : {[str(p) for p in pieces]}")

        if any(p is None for p in pieces):
            return ["AUCUN"]

        attrs = ['height', 'shape', 'filling', 'color']
        commons = []

        for attr in attrs:
            values = [getattr(p, attr) for p in pieces]
            print(f"[DEBUG] Attribut '{attr}' → {values}")
            if all(v == values[0] for v in values):
                commons.append(attr)

        print(f"[DEBUG] Attributs communs détectés : {commons if commons else ['AUCUN']}")
        return commons if commons else ["AUCUN"]





    def ai_turn(self):
        print(f"AI turn started, role: {self.current_role}, piece: {self.current_piece}")
        if self.current_role == 0:  # AI selects a piece for human to place
            self.message = "IA réfléchit..."
            pygame.display.flip()
            self.current_piece = self.ai.select_piece(self.board)
            if self.current_piece:
                self.message = "placer la pièce"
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
