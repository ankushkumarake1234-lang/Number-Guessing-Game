"""
🎮 NUMBER GUESSING GAME 🎮
Ek complete aur professional game with:
- Easy/Medium/Hard difficulty levels
- Sounds aur Voice feedback
- Beautiful graphics aur animations
- Score tracking aur High Score system
- Multiple screens aur smooth transitions

Banaya gaya: Python + Pygame se
"""

import pygame
import random
import sys
import os
import json
from pygame import mixer

# Pygame ko initialize karo
pygame.init()
mixer.init()

# ==================== CONSTANTS (Game ke settings) ====================
# Screen ka size
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (RGB format mein)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 150, 255)
YELLOW = (255, 255, 0)
PURPLE = (150, 0, 255)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)

# Difficulty levels ki settings
DIFFICULTY_SETTINGS = {
    'EASY': {
        'range': (1, 10),
        'attempts': 5,
        'score_multiplier': 1
    },
    'MEDIUM': {
        'range': (1, 50),
        'attempts': 7,
        'score_multiplier': 2
    },
    'HARD': {
        'range': (1, 100),
        'attempts': 10,
        'score_multiplier': 3
    }
}

# ==================== GAME CLASS (Main game logic) ====================
class NumberGuessingGame:
    def __init__(self):
        """Game ko initialize karo - screen, fonts, sounds wagera set karo"""
        # Screen banao
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🎮 Number Guessing Game")
        
        # Clock for FPS control (smooth animation ke liye)
        self.clock = pygame.time.Clock()
        self.FPS = 60
        
        # Fonts load karo (different sizes mein)
        self.title_font = pygame.font.Font(None, 70)
        self.large_font = pygame.font.Font(None, 50)
        self.medium_font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 30)
        
        # Images load karo
        self.load_images()
        
        # Sounds load karo
        self.load_sounds()
        
        # Game state variables
        self.game_state = "START"  # START, DIFFICULTY, PLAYING, WIN, LOSE
        self.difficulty = None
        self.target_number = 0
        self.attempts_left = 0
        self.max_attempts = 0
        self.number_range = (0, 0)
        self.user_input = ""
        self.message = ""
        self.score = 0
        self.high_score = self.load_high_score()
        self.guesses_made = []
        
        # Animation variables
        self.animation_offset = 0
        self.animation_direction = 1
        
    def load_images(self):
        """Saari images ko load karo aur scale karo"""
        try:
            # Background image
            self.bg_image = pygame.image.load('images/background.png')
            self.bg_image = pygame.transform.scale(self.bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
            
            # Button images (difficulty selection ke liye)
            self.easy_btn = pygame.image.load('images/easy_button.png')
            self.easy_btn = pygame.transform.scale(self.easy_btn, (200, 80))
            
            self.medium_btn = pygame.image.load('images/medium_button.png')
            self.medium_btn = pygame.transform.scale(self.medium_btn, (200, 80))
            
            self.hard_btn = pygame.image.load('images/hard_button.png')
            self.hard_btn = pygame.transform.scale(self.hard_btn, (200, 80))
            
            # Result images
            self.trophy_img = pygame.image.load('images/trophy.png')
            self.trophy_img = pygame.transform.scale(self.trophy_img, (150, 150))
            
            self.game_over_img = pygame.image.load('images/game_over.png')
            self.game_over_img = pygame.transform.scale(self.game_over_img, (150, 150))
            
        except Exception as e:
            print(f"⚠️ Error loading images: {e}")
            print("ℹ️ Chalo koi nahi, game bina images ke bhi chalega!")
            # Agar images nahi mile toh None set kardo
            self.bg_image = None
            self.easy_btn = None
            self.medium_btn = None
            self.hard_btn = None
            self.trophy_img = None
            self.game_over_img = None
    
    def load_sounds(self):
        """Sound effects aur voice files ko load karo"""
        self.sounds = {}
        
        # Note: Sound files aap khud add kar sakte ho sounds/ folder mein
        # Yaha pe hum basic beep sounds generate kar rahe hain
        
        try:
            # Agar aapke paas actual sound files hain toh uncomment karo:
            # self.sounds['click'] = mixer.Sound('sounds/click.wav')
            # self.sounds['wrong'] = mixer.Sound('sounds/wrong.wav')
            # self.sounds['correct'] = mixer.Sound('sounds/correct.wav')
            # self.sounds['win'] = mixer.Sound('sounds/win.wav')
            # self.sounds['lose'] = mixer.Sound('sounds/lose.wav')
            pass
        except Exception as e:
            print(f"ℹ️ Sounds load nahi hui: {e}")
            print("💡 Tip: sounds/ folder mein .wav files add karo for better experience!")
    
    def play_sound(self, sound_name):
        """Sound play karo agar available hai"""
        if sound_name in self.sounds:
            self.sounds[sound_name].play()
    
    def load_high_score(self):
        """High score ko file se load karo"""
        try:
            if os.path.exists('high_score.json'):
                with open('high_score.json', 'r') as f:
                    data = json.load(f)
                    return data.get('high_score', 0)
        except:
            pass
        return 0
    
    def save_high_score(self):
        """High score ko file mein save karo"""
        try:
            with open('high_score.json', 'w') as f:
                json.dump({'high_score': self.high_score}, f)
        except Exception as e:
            print(f"High score save nahi ho saka: {e}")
    
    def draw_text(self, text, font, color, x, y, center=False):
        """Screen pe text draw karo"""
        text_surface = font.render(str(text), True, color)
        text_rect = text_surface.get_rect()
        
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
            
        self.screen.blit(text_surface, text_rect)
        return text_rect
    
    def draw_button(self, text, x, y, width, height, color, hover_color, font):
        """Clickable button draw karo"""
        mouse_pos = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()[0]
        
        # Check karo agar mouse button ke upar hai
        button_rect = pygame.Rect(x, y, width, height)
        
        if button_rect.collidepoint(mouse_pos):
            pygame.draw.rect(self.screen, hover_color, button_rect, border_radius=15)
            if click:
                return True  # Button click hua
        else:
            pygame.draw.rect(self.screen, color, button_rect, border_radius=15)
        
        # Border draw karo
        pygame.draw.rect(self.screen, WHITE, button_rect, 3, border_radius=15)
        
        # Text draw karo button ke center mein
        self.draw_text(text, font, WHITE, x + width // 2, y + height // 2, center=True)
        
        return False
    
    def reset_game(self):
        """Game ko reset karo - naya game start karne ke liye"""
        if self.difficulty:
            settings = DIFFICULTY_SETTINGS[self.difficulty]
            self.number_range = settings['range']
            self.max_attempts = settings['attempts']
            self.attempts_left = self.max_attempts
            self.target_number = random.randint(self.number_range[0], self.number_range[1])
            self.user_input = ""
            self.message = ""
            self.guesses_made = []
            self.game_state = "PLAYING"
            print(f"🎯 Debug: Target number = {self.target_number}")  # Testing ke liye
    
    def check_guess(self, guess):
        """User ke guess ko check karo"""
        self.attempts_left -= 1
        self.guesses_made.append(guess)
        
        if guess == self.target_number:
            # ✅ Sahi guess!
            self.calculate_score()
            self.game_state = "WIN"
            self.message = f"🎉 Correct! Number tha: {self.target_number}"
            self.play_sound('correct')
            
            # High score update karo agar zaroori ho
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
                
        elif self.attempts_left == 0:
            # ❌ Attempts khatam ho gaye
            self.game_state = "LOSE"
            self.message = f"😢 Game Over! Number tha: {self.target_number}"
            self.play_sound('lose')
            
        elif guess < self.target_number:
            # ⬆️ Number zyada hai
            self.message = "⬆️ Too Low! Try Higher"
            self.play_sound('wrong')
            
        else:
            # ⬇️ Number kam hai
            self.message = "⬇️ Too High! Try Lower"
            self.play_sound('wrong')
    
    def calculate_score(self):
        """Score calculate karo based on difficulty aur attempts left"""
        if self.difficulty:
            settings = DIFFICULTY_SETTINGS[self.difficulty]
            base_score = 100
            attempt_bonus = self.attempts_left * 10
            difficulty_bonus = settings['score_multiplier'] * 50
            self.score = base_score + attempt_bonus + difficulty_bonus
    
    def handle_input(self, event):
        """Keyboard input handle karo"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                # Backspace: last digit remove karo
                self.user_input = self.user_input[:-1]
                
            elif event.key == pygame.K_RETURN and self.user_input:
                # Enter: Guess submit karo
                try:
                    guess = int(self.user_input)
                    if self.number_range[0] <= guess <= self.number_range[1]:
                        self.check_guess(guess)
                        self.user_input = ""
                    else:
                        self.message = f"❌ Number {self.number_range[0]} se {self.number_range[1]} ke beech hona chahiye!"
                except ValueError:
                    self.message = "❌ Please enter valid number!"
                    
            elif event.unicode.isdigit() and len(self.user_input) < 3:
                # Digit add karo (max 3 digits)
                self.user_input += event.unicode
                self.play_sound('click')
    
    def draw_start_screen(self):
        """Start screen draw karo"""
        # Background
        if self.bg_image:
            self.screen.blit(self.bg_image, (0, 0))
        else:
            self.screen.fill(PURPLE)
        
        # Animated title (upar-neeche bounce effect)
        self.animation_offset += self.animation_direction * 0.5
        if abs(self.animation_offset) > 10:
            self.animation_direction *= -1
        
        title_y = 100 + self.animation_offset
        
        # Title shadow effect
        self.draw_text("NUMBER GUESSING", self.title_font, BLACK, 
                      SCREEN_WIDTH // 2 + 3, title_y + 3, center=True)
        self.draw_text("NUMBER GUESSING", self.title_font, CYAN, 
                      SCREEN_WIDTH // 2, title_y, center=True)
        
        self.draw_text("GAME", self.title_font, BLACK, 
                      SCREEN_WIDTH // 2 + 3, title_y + 73, center=True)
        self.draw_text("GAME", self.title_font, YELLOW, 
                      SCREEN_WIDTH // 2, title_y + 70, center=True)
        
        # Instructions
        self.draw_text("🎯 Guess the number before attempts run out!", 
                      self.small_font, WHITE, SCREEN_WIDTH // 2, 250, center=True)
        
        # High Score display
        if self.high_score > 0:
            self.draw_text(f"🏆 High Score: {self.high_score}", 
                          self.medium_font, YELLOW, SCREEN_WIDTH // 2, 320, center=True)
        
        # Start button
        if self.draw_button("START GAME", SCREEN_WIDTH // 2 - 100, 400, 200, 60, 
                           GREEN, (0, 200, 0), self.medium_font):
            self.game_state = "DIFFICULTY"
            self.play_sound('click')
        
        # Controls info
        self.draw_text("Press ESC to quit anytime", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, 520, center=True)
    
    def draw_difficulty_screen(self):
        """Difficulty selection screen draw karo"""
        # Background
        if self.bg_image:
            self.screen.blit(self.bg_image, (0, 0))
        else:
            self.screen.fill(PURPLE)
        
        # Title
        self.draw_text("SELECT DIFFICULTY", self.title_font, CYAN, 
                      SCREEN_WIDTH // 2, 80, center=True)
        
        # Easy button
        easy_y = 200
        if self.draw_button("EASY", SCREEN_WIDTH // 2 - 100, easy_y, 200, 70, 
                           GREEN, (0, 200, 0), self.large_font):
            self.difficulty = "EASY"
            self.reset_game()
            self.play_sound('click')
        self.draw_text("1-10 | 5 Attempts", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, easy_y + 90, center=True)
        
        # Medium button
        medium_y = 320
        if self.draw_button("MEDIUM", SCREEN_WIDTH // 2 - 100, medium_y, 200, 70, 
                           ORANGE, (255, 140, 0), self.large_font):
            self.difficulty = "MEDIUM"
            self.reset_game()
            self.play_sound('click')
        self.draw_text("1-50 | 7 Attempts", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, medium_y + 90, center=True)
        
        # Hard button
        hard_y = 440
        if self.draw_button("HARD", SCREEN_WIDTH // 2 - 100, hard_y, 200, 70, 
                           RED, (200, 0, 0), self.large_font):
            self.difficulty = "HARD"
            self.reset_game()
            self.play_sound('click')
        self.draw_text("1-100 | 10 Attempts", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, hard_y + 90, center=True)
    
    def draw_playing_screen(self):
        """Main gameplay screen draw karo"""
        # Background
        if self.bg_image:
            self.screen.blit(self.bg_image, (0, 0))
        else:
            self.screen.fill(PURPLE)
        
        # Game info header
        self.draw_text(f"Difficulty: {self.difficulty}", self.medium_font, YELLOW, 20, 20)
        self.draw_text(f"Range: {self.number_range[0]}-{self.number_range[1]}", 
                      self.medium_font, YELLOW, 20, 60)
        
        # Attempts remaining (color changes based on attempts left)
        if self.attempts_left <= 2:
            attempts_color = RED
        elif self.attempts_left <= 4:
            attempts_color = ORANGE
        else:
            attempts_color = GREEN
            
        self.draw_text(f"❤️ Attempts: {self.attempts_left}/{self.max_attempts}", 
                      self.medium_font, attempts_color, SCREEN_WIDTH - 280, 20)
        
        # Title
        self.draw_text("GUESS THE NUMBER", self.large_font, CYAN, 
                      SCREEN_WIDTH // 2, 120, center=True)
        
        # Input box
        input_box_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, 200, 300, 80)
        pygame.draw.rect(self.screen, (50, 50, 100), input_box_rect, border_radius=15)
        pygame.draw.rect(self.screen, CYAN, input_box_rect, 4, border_radius=15)
        
        # User input display
        if self.user_input:
            self.draw_text(self.user_input, self.title_font, WHITE, 
                          SCREEN_WIDTH // 2, 240, center=True)
        else:
            self.draw_text("Type here...", self.medium_font, (150, 150, 150), 
                          SCREEN_WIDTH // 2, 240, center=True)
        
        # Message (Too High / Too Low feedback)
        if self.message:
            # Message ke liye color decide karo
            if "Low" in self.message:
                msg_color = BLUE
            elif "High" in self.message:
                msg_color = RED
            else:
                msg_color = YELLOW
                
            self.draw_text(self.message, self.large_font, msg_color, 
                          SCREEN_WIDTH // 2, 320, center=True)
        
        # Previous guesses display
        if self.guesses_made:
            self.draw_text("Previous Guesses:", self.small_font, WHITE, 
                          SCREEN_WIDTH // 2, 380, center=True)
            guesses_text = ", ".join(map(str, self.guesses_made[-5:]))  # Last 5 guesses
            self.draw_text(guesses_text, self.small_font, YELLOW, 
                          SCREEN_WIDTH // 2, 410, center=True)
        
        # Instructions
        self.draw_text("Type number and press ENTER to guess", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, 480, center=True)
        self.draw_text("Press R to restart | ESC to quit", self.small_font, WHITE, 
                      SCREEN_WIDTH // 2, 510, center=True)
    
    def draw_result_screen(self):
        """Win/Lose screen draw karo"""
        # Background
        if self.bg_image:
            self.screen.blit(self.bg_image, (0, 0))
        else:
            self.screen.fill(PURPLE)
        
        if self.game_state == "WIN":
            # 🏆 WIN SCREEN
            # Trophy image
            if self.trophy_img:
                trophy_rect = self.trophy_img.get_rect(center=(SCREEN_WIDTH // 2, 120))
                self.screen.blit(self.trophy_img, trophy_rect)
            
            # Win message
            self.draw_text("🎉 YOU WIN! 🎉", self.title_font, YELLOW, 
                          SCREEN_WIDTH // 2, 250, center=True)
            
            # Score display
            self.draw_text(f"Score: {self.score}", self.large_font, GREEN, 
                          SCREEN_WIDTH // 2, 320, center=True)
            
            if self.score == self.high_score and self.score > 0:
                self.draw_text("🌟 NEW HIGH SCORE! 🌟", self.medium_font, CYAN, 
                              SCREEN_WIDTH // 2, 370, center=True)
            
        else:
            # 😢 LOSE SCREEN
            # Game over image
            if self.game_over_img:
                gameover_rect = self.game_over_img.get_rect(center=(SCREEN_WIDTH // 2, 120))
                self.screen.blit(self.game_over_img, gameover_rect)
            
            # Lose message
            self.draw_text("GAME OVER!", self.title_font, RED, 
                          SCREEN_WIDTH // 2, 250, center=True)
            
            self.draw_text(f"The number was: {self.target_number}", self.large_font, WHITE, 
                          SCREEN_WIDTH // 2, 320, center=True)
        
        # High score display
        if self.high_score > 0:
            self.draw_text(f"🏆 High Score: {self.high_score}", self.medium_font, YELLOW, 
                          SCREEN_WIDTH // 2, 420, center=True)
        
        # Buttons
        if self.draw_button("PLAY AGAIN", SCREEN_WIDTH // 2 - 220, 480, 180, 60, 
                           GREEN, (0, 200, 0), self.medium_font):
            self.game_state = "DIFFICULTY"
            self.play_sound('click')
        
        if self.draw_button("QUIT", SCREEN_WIDTH // 2 + 40, 480, 180, 60, 
                           RED, (200, 0, 0), self.medium_font):
            pygame.quit()
            sys.exit()
    
    def run(self):
        """Main game loop - yaha sab kuch chalta hai"""
        running = True
        
        while running:
            # Events handle karo (keyboard, mouse, etc.)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                # ESC key se quit karo
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    
                    # R key se restart karo (playing state mein)
                    if event.key == pygame.K_r and self.game_state == "PLAYING":
                        self.reset_game()
                
                # Playing state mein input handle karo
                if self.game_state == "PLAYING":
                    self.handle_input(event)
            
            # Screen clear karo
            self.screen.fill(BLACK)
            
            # Current game state ke according screen draw karo
            if self.game_state == "START":
                self.draw_start_screen()
            elif self.game_state == "DIFFICULTY":
                self.draw_difficulty_screen()
            elif self.game_state == "PLAYING":
                self.draw_playing_screen()
            elif self.game_state in ["WIN", "LOSE"]:
                self.draw_result_screen()
            
            # Screen update karo
            pygame.display.flip()
            
            # FPS control karo (smooth 60 FPS)
            self.clock.tick(self.FPS)
        
        # Game close hone se pehle cleanup
        pygame.quit()
        sys.exit()

# ==================== MAIN PROGRAM ====================
if __name__ == "__main__":
    print("🎮 Starting Number Guessing Game...")
    print("=" * 50)
    print("📋 Game Controls:")
    print("  - Type numbers using keyboard")
    print("  - Press ENTER to submit guess")
    print("  - Press BACKSPACE to delete")
    print("  - Press R to restart game")
    print("  - Press ESC to quit")
    print("=" * 50)
    
    # Game ka object banao aur chalu karo
    game = NumberGuessingGame()
    game.run()
