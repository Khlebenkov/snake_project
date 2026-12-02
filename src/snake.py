import pygame

from .config import CELL_SIZE


class Snake:
    def __init__(self):
        self.body = [(100 - offset * CELL_SIZE, 100) for offset in range(3)]
        self.direction = (CELL_SIZE, 0)

    def change_direction(self, new_direction):
        dx, dy = self.direction
        if new_direction in (self.direction, (-dx, -dy)):
            return False
        self.direction = new_direction
        return True

    def next_head(self):
        x, y = self.body[0]
        dx, dy = self.direction
        return x + dx, y + dy

    def move(self, grow=False):
        self.body.insert(0, self.next_head())
        if not grow:
            self.body.pop()

    def check_collision(self, width, height):
        head = self.body[0]
        x, y = head
        return (
            not (0 <= x <= width - CELL_SIZE and 0 <= y <= height - CELL_SIZE)
            or head in self.body[1:]
        )

    def draw(self, screen):
        for x, y in self.body:
            pygame.draw.rect(screen, (0, 255, 0), (x, y, CELL_SIZE, CELL_SIZE))
