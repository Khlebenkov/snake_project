import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH, SNAKE_SPEED


class Game:
    def init(self):
        # Создаём окно и таймер для игрового цикла.
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()

    def run(self):
        running = True
        while running:
            # Pygame отправляет событие QUIT при нажатии на крестик.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Отображаем пустое окно.
            self.screen.fill((0, 0, 0))
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
