import numpy as np
from collections import deque

#prevents tile duplication
def create(tile, list):
    for x in list:
        if x == tile:
            return x
    Tile.all_tiles.append(tile)
    return tile

class Tile:
    all_tiles = []
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.pos = [x, y]
        self.type = 0
        self.rect = None

    def __add__(self, pos):
        return create(Tile(self.x + pos[0], self.y + pos[1]), Tile.all_tiles)

    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        return False


class Snake:
    def __init__(self, snake_tiles):
        self.snake_tiles = deque(snake_tiles)
        for tile in snake_tiles:
            tile.type = 1
        self.head = snake_tiles[0]
        self.dir = [1, 0]
        self.dead = False

    # direction as [+-1, 0] or [0, +-1]
    def move(self, direction):
        next_tile = self.head + direction
        # cant go back
        if np.array(direction) == (- np.array(self.dir)):
            return
        if direction == self.dir:
            return
        # game over
        if next_tile.type == 1:
            self.dead = True
            return
        next_tile.type = 1
        self.snake_tiles.appendleft(next_tile)
        self.head = next_tile
        # no apple
        if next_tile.type == 0:
            self.snake_tiles[-1].type = 0
            self.snake_tiles.pop()




