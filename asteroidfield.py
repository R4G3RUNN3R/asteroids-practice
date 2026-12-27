"""Spawn asteroids along the four edges of the playfield."""

import random

import pygame

from asteroid import Asteroid
from constants import ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_KINDS
from constants import ASTEROID_SPAWN_RATE_SECONDS, SCREEN_WIDTH, SCREEN_HEIGHT


class AsteroidField(pygame.sprite.Sprite):
    containers: pygame.sprite.Group

    def __init__(self):
        super().__init__(self.containers)
        self.spawn_timer = 0.0

    def spawn(self):
        edge = random.randrange(4)
        speed = random.randint(40, 100)
        angle = random.randint(-30, 30)
        fraction = random.random()
        margin = ASTEROID_MAX_RADIUS
        if edge == 0:
            x, y = -margin, fraction * SCREEN_HEIGHT
            heading = (1, 0)
        elif edge == 1:
            x, y = SCREEN_WIDTH + margin, fraction * SCREEN_HEIGHT
            heading = (-1, 0)
        elif edge == 2:
            x, y = fraction * SCREEN_WIDTH, -margin
            heading = (0, 1)
        else:
            x, y = fraction * SCREEN_WIDTH, SCREEN_HEIGHT + margin
            heading = (0, -1)
        asteroid = Asteroid(x, y, ASTEROID_MIN_RADIUS * random.randint(1, ASTEROID_KINDS))
        asteroid.velocity = pygame.Vector2(heading).rotate(angle) * speed

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer >= ASTEROID_SPAWN_RATE_SECONDS:
            self.spawn_timer -= ASTEROID_SPAWN_RATE_SECONDS
            self.spawn()
