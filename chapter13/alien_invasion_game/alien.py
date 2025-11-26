import pygame
from pygame.sprite import Sprite
import random

class Alien(Sprite):
    """A class to represent a single alien in the fleet."""
    
    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        
        # Create a simple alien surface if image is not available
        self.image = pygame.Surface((40, 30))
        self.image.fill((0, 255, 0))  # Green alien
        self.rect = self.image.get_rect()
        
        # Start each new alien at random position at the top
        self.rect.x = random.randint(0, self.settings.screen_width - self.rect.width)
        self.rect.y = random.randint(-100, -40)  # Start above the screen
        
        # Store the alien's exact position
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        
        # Alien movement properties - FASTER
        self.speed_x = random.uniform(self.settings.alien_min_speed, self.settings.alien_max_speed) * random.choice([-1, 1])
        self.speed_y = random.uniform(1.0, 2.5)  # Faster vertical speed
    
    def update(self):
        """Move the alien continuously."""
        # Update horizontal position
        self.x += self.speed_x
        self.rect.x = self.x
        
        # Update vertical position
        self.y += self.speed_y
        self.rect.y = self.y
        
        # Bounce off the edges
        self._check_edges()
        
        # If alien goes off bottom of screen, reset it to top
        if self.rect.top > self.settings.screen_height:
            self._reset_position()
    
    def _check_edges(self):
        """Bounce the alien if it hits the screen edges."""
        if self.rect.right >= self.settings.screen_width or self.rect.left <= 0:
            self.speed_x *= -1  # Reverse horizontal direction
    
    def _reset_position(self):
        """Reset alien to a random position above the screen."""
        self.rect.x = random.randint(0, self.settings.screen_width - self.rect.width)
        self.rect.y = random.randint(-100, -40)
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        # Reset with new random speeds
        self.speed_x = random.uniform(self.settings.alien_min_speed, self.settings.alien_max_speed) * random.choice([-1, 1])
        self.speed_y = random.uniform(1.0, 2.5)