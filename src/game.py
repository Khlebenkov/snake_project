import random

import pygame

from config import CELL_SIZE, SCREEN_HEIGHT, SCREEN_WIDTH, SNAKE_SPEED


def generate_random_food_position():
    # Выбираем ячейку, которая полностью помещается внутри окна.
    max_col = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_row = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
    food_x = random.randint(0, max_col) * CELL_SIZE
    food_y = random.randint(0, max_row) * CELL_SIZE
    return food_x, food_y


class Game:
    def init(self):
        # Создаём окно и таймер для игрового цикла.
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.food_position = generate_random_food_position()
        print(f"Координаты еды: {self.food_position}", flush=True)

    def run(self):
        running = True
        while running:
            # Pygame отправляет событие QUIT при нажатии на крестик.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            self.screen.fill((0, 0, 0))
            food_rect = pygame.Rect(*self.food_position, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(self.screen, (230, 60, 60), food_rect)
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
