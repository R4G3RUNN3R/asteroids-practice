import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
import pygame

from asteroid import Asteroid
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_SPEED
from player import Player
from shot import Shot


class GameObjectsTests(unittest.TestCase):
    def setUp(self):
        self.asteroids = pygame.sprite.Group()
        self.shots = pygame.sprite.Group()
        self.players = pygame.sprite.Group()
        Asteroid.containers = (self.asteroids,)
        Shot.containers = (self.shots,)
        Player.containers = (self.players,)

    def test_collision_includes_touching_boundary(self):
        shape = CircleShape(0, 0, 10)
        self.assertTrue(shape.collides_with(CircleShape(20, 0, 10)))
        self.assertFalse(shape.collides_with(CircleShape(20.01, 0, 10)))

    def test_player_movement_scales_with_elapsed_time(self):
        player = Player(0, 0)
        player.move(0.5)
        self.assertAlmostEqual(player.position.y, PLAYER_SPEED * 0.5)
        player.move(-0.25)
        self.assertAlmostEqual(player.position.y, PLAYER_SPEED * 0.25)

    def test_shot_cooldown_prevents_duplicate_shots(self):
        player = Player(0, 0)
        player.shoot()
        player.shoot()
        self.assertEqual(len(self.shots), 1)
        self.assertAlmostEqual(next(iter(self.shots)).velocity.length(), PLAYER_SHOOT_SPEED)
        with patch("pygame.key.get_pressed", return_value={pygame.K_a: False, pygame.K_d: False, pygame.K_w: False, pygame.K_s: False, pygame.K_SPACE: False}):
            player.update(PLAYER_SHOOT_COOLDOWN_SECONDS)
        player.shoot()
        self.assertEqual(len(self.shots), 2)

    def test_large_asteroid_replaced_with_smaller_faster_pair(self):
        old = Asteroid(20, 30, ASTEROID_MIN_RADIUS * 3)
        old.velocity = pygame.Vector2(0, 100)
        with patch("asteroid.log_event") as event, patch("asteroid.random.uniform", return_value=45):
            old.split()
        event.assert_called_once_with("asteroid_split")
        self.assertNotIn(old, self.asteroids)
        self.assertEqual(len(self.asteroids), 2)
        for child in self.asteroids:
            self.assertEqual(child.position, pygame.Vector2(20, 30))
            self.assertEqual(child.radius, ASTEROID_MIN_RADIUS * 2)
            self.assertAlmostEqual(child.velocity.length(), 120)
        self.assertAlmostEqual(sum(child.velocity.x for child in self.asteroids), 0)

    def test_small_asteroid_disappears_instead_of_splitting(self):
        old = Asteroid(0, 0, ASTEROID_MIN_RADIUS)
        with patch("asteroid.log_event") as event:
            old.split()
        self.assertEqual(len(self.asteroids), 0)
        event.assert_not_called()


if __name__ == "__main__":
    unittest.main()
