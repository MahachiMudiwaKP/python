import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
import random

class AlienInvasion:
    """Overall class to manage game assets and behavior."""
    
    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.settings = Settings()
        
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion - FAST VERSION")
        
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        
        # Alien spawning properties
        self.alien_spawn_timer = 0
        self.alien_spawn_delay = 30  # Faster spawning
        
        # Game stats
        self.score = 0
        
        # Create initial aliens
        self._create_initial_aliens()
    
    def run_game(self):
        """Start the main loop for the game."""
        clock = pygame.time.Clock()
        while True:
            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_aliens()
            self._spawn_aliens()
            self._update_screen()
            clock.tick(60)  # Limit to 60 FPS
    
    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
    
    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_LCTRL:  # Rapid fire with left control
            self._fire_bullet()
    
    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_UP:
            self.ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship.moving_down = False
    
    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
    
    def _update_bullets(self):
        """Update position of bullets and get rid of old bullets."""
        # Update bullet positions
        self.bullets.update()
        
        # Get rid of bullets that have disappeared
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        
        # Check for bullet-alien collisions
        self._check_bullet_alien_collisions()
    
    def _check_bullet_alien_collisions(self):
        """Respond to bullet-alien collisions."""
        # Remove any bullets and aliens that have collided
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)
        
        # Increase score for each alien hit
        if collisions:
            self.score += len(collisions) * 10
    
    def _create_initial_aliens(self):
        """Create initial group of aliens."""
        for _ in range(5):  # Start with 5 aliens
            self._spawn_single_alien()
    
    def _spawn_aliens(self):
        """Spawn new aliens periodically."""
        self.alien_spawn_timer += 1
        if self.alien_spawn_timer >= self.alien_spawn_delay:
            self._spawn_single_alien()
            self.alien_spawn_timer = 0
    
    def _spawn_single_alien(self):
        """Spawn a single alien at random position."""
        if len(self.aliens) < 15:  # Maximum aliens on screen
            new_alien = Alien(self)
            self.aliens.add(new_alien)
    
    def _update_aliens(self):
        """Update the positions of all aliens in the fleet."""
        self.aliens.update()
    
    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.aliens.draw(self.screen)
        
        # Display game info
        font = pygame.font.Font(None, 36)
        
        # Alien count
        alien_count_text = font.render(f"Aliens: {len(self.aliens)}", True, (0, 0, 0))
        self.screen.blit(alien_count_text, (10, 10))
        
        # Score
        score_text = font.render(f"Score: {self.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 50))
        
        # Controls hint
        controls_font = pygame.font.Font(None, 24)
        controls_text = controls_font.render("Controls: Arrow Keys = Move, Space/LCtrl = Shoot, Q = Quit", True, (0, 0, 0))
        self.screen.blit(controls_text, (10, self.settings.screen_height - 30))
        
        pygame.display.flip()

if __name__ == '__main__':
    # Make a game instance, and run the game.
    ai = AlienInvasion()
    ai.run_game()
