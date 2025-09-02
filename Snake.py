import os
import sys
import time
import random
import pygame
from pygame.locals import *

SIZE = 40
WIDTH, HEIGHT = 1000, 600
BACKGROUND_COLOR = (255, 158, 237)  # no se usa si pintamos el fondo con imagen

def resource_path(relative_path: str) -> str:
    """Devuelve la ruta a un recurso, tanto en dev como dentro del .exe (PyInstaller)."""
    base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
    return os.path.join(base_path, relative_path)

class Apple:
    def __init__(self, parent_screen):
        self.image = pygame.image.load(resource_path("Resources/apple.jpg")).convert()
        self.parent_screen  = parent_screen
        self.x = SIZE * 3
        self.y = SIZE * 3

    def draw(self):
        self.parent_screen.blit(self.image, (self.x, self.y))
        pygame.display.flip()

    def move(self):
        # grid 25x15 (1000/40 x 600/40)
        self.x = random.randint(0, 24) * SIZE
        self.y = random.randint(0, 14) * SIZE

class Snake:
    def __init__(self, surface, length):
        self.length = length
        self.parent_screen = surface
        self.block = pygame.image.load(resource_path("Resources/block.jpg")).convert()
        self.x = [SIZE] * length
        self.y = [SIZE] * length
        self.direction = 'down'

    def move_up(self): self.direction = 'up'
    def move_down(self): self.direction = 'down'
    def move_left(self): self.direction = 'left'
    def move_right(self): self.direction = 'right'

    def draw(self):
        for i in range(self.length):
            self.parent_screen.blit(self.block, (self.x[i], self.y[i]))
        pygame.display.flip()

    def walk(self):
        for i in range(self.length - 1, 0, -1):
            self.x[i] = self.x[i - 1]
            self.y[i] = self.y[i - 1]

        if self.direction == 'up':
            self.y[0] -= SIZE
        elif self.direction == 'down':
            self.y[0] += SIZE
        elif self.direction == 'left':
            self.x[0] -= SIZE
        elif self.direction == 'right':
            self.x[0] += SIZE

        self.draw()

    def increase_length(self):
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake and Apple")
        self.surface = pygame.display.set_mode((WIDTH, HEIGHT))
        self.surface.fill(BACKGROUND_COLOR)

        self.snake = Snake(self.surface, 5)
        self.snake.draw()
        self.apple = Apple(self.surface)
        self.apple.draw()

        self.play_background_music()

    def play_background_music(self):
        pygame.mixer.music.load(resource_path("Resources/mywar.mp3"))
        pygame.mixer.music.play(-1)  # loop

    def play_sound(self, sound):
        sfx = pygame.mixer.Sound(resource_path(f"Resources/{sound}-sound-effect.mp3"))
        sfx.play()

    def display_score(self):
        font = pygame.font.SysFont('arial', 30)
        score = font.render(f"Score: {self.snake.length - 5}", True, (255, 255, 255))
        self.surface.blit(score, (WIDTH - 200, 0))

    def is_collision(self, x1, y1, x2, y2):
        return (x2 <= x1 < x2 + SIZE) and (y2 <= y1 < y2 + SIZE)

    def reset(self):
        self.snake = Snake(self.surface, 5)
        self.apple = Apple(self.surface)

    def render_background(self):
        bg = pygame.image.load(resource_path("Resources/background.jpg")).convert()
        self.surface.blit(bg, (0, 0))

    def run(self):
        pause = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False
                    elif event.key == K_RETURN:
                        pygame.mixer.music.unpause()
                        pause = False
                        self.reset()
                    elif not pause:
                        if event.key == K_UP: self.snake.move_up()
                        elif event.key == K_DOWN: self.snake.move_down()
                        elif event.key == K_LEFT: self.snake.move_left()
                        elif event.key == K_RIGHT: self.snake.move_right()
                elif event.type == QUIT:
                    running = False

            try:
                if not pause:
                    self.play()
            except Exception:
                self.show_game_over()
                pause = True

            time.sleep(0.2)

    def play(self):
        self.render_background()
        self.snake.walk()
        self.apple.draw()
        self.display_score()
        pygame.display.flip()

        # Snake + apple collision
        if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.snake.increase_length()
            self.apple.move()
            self.play_sound("Ding")

        # Snake colliding with itself
        for i in range(3, self.snake.length):
            if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                self.play_sound("boing")
                raise Exception("Game Over")

        # Borders
        if not (0 <= self.snake.x[0] < WIDTH and 0 <= self.snake.y[0] < HEIGHT):
            self.play_sound("boing")
            raise Exception("Game Over")

    def show_game_over(self):
        self.render_background()
        font = pygame.font.SysFont('arial', 30)
        line1 = font.render(f"Game is over! Your score is: {self.snake.length - 5}", True, (255, 255, 255))
        self.surface.blit(line1, (200, 200))
        line2 = font.render("Press Enter to play again, or Escape to exit.", True, (255, 255, 255))
        self.surface.blit(line2, (200, 250))
        pygame.display.flip()
        pygame.mixer.music.pause()

if __name__ == "__main__":
    Game().run()
