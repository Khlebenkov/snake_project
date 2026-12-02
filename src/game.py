import random

import pygame

from .config import CELL_SIZE, MAX_SNAKE_SPEED, SCREEN_HEIGHT, SCREEN_WIDTH, SNAKE_SPEED
from .snake import Snake


DIRECTIONS = {
    pygame.K_UP: (0, -CELL_SIZE),
    pygame.K_w: (0, -CELL_SIZE),
    pygame.K_DOWN: (0, CELL_SIZE),
    pygame.K_s: (0, CELL_SIZE),
    pygame.K_LEFT: (-CELL_SIZE, 0),
    pygame.K_a: (-CELL_SIZE, 0),
    pygame.K_RIGHT: (CELL_SIZE, 0),
    pygame.K_d: (CELL_SIZE, 0),
}


def generate_random_food_position(body=()):
    occupied = set(body)
    free_cells = [
        (x, y)
        for y in range(0, SCREEN_HEIGHT - CELL_SIZE + 1, CELL_SIZE)
        for x in range(0, SCREEN_WIDTH - CELL_SIZE + 1, CELL_SIZE)
        if (x, y) not in occupied
    ]
    return random.choice(free_cells) if free_cells else None


class Game:
    def init(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)
        self.snake = Snake()
        self.score = 0
        self.food_position = generate_random_food_position(self.snake.body)

    @property
    def speed(self):
        return min(SNAKE_SPEED + self.score, MAX_SNAKE_SPEED)

    def update(self):
        ate_food = self.snake.next_head() == self.food_position
        self.snake.move(grow=ate_food)
        if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
            return f"Игра окончена! Вы набрали {self.score} очков."

        if ate_food:
            self.score += 1
            self.food_position = generate_random_food_position(self.snake.body)
            if self.food_position is None:
                return f"Победа! Вы набрали {self.score} очков."
        return None

    def draw(self):
        self.screen.fill((0, 0, 0))
        if self.food_position is not None:
            x, y = self.food_position
            pygame.draw.rect(self.screen, (255, 0, 0), (x, y, CELL_SIZE, CELL_SIZE))
        self.snake.draw(self.screen)
        score_text = self.font.render(
            f"Очки: {self.score}    Скорость: {self.speed}", True, (255, 255, 255)
        )
        self.screen.blit(score_text, (10, 10))
        pygame.display.flip()

    def run(self):
        try:
            self.draw()
            while True:
                self.clock.tick(self.speed)
                turned = False
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and not turned:
                        direction = DIRECTIONS.get(event.key)
                        if direction is not None:
                            turned = self.snake.change_direction(direction)

                result = self.update()
                if result:
                    print(result)
                    return
                self.draw()
        finally:
            pygame.quit()
