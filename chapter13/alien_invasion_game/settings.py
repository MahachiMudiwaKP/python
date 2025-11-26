class Settings:
    """A class to store all settings for Alien Invasion."""
    
    def __init__(self):
        """Initialize the game's settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        
        # Ship settings - MUCH FASTER
        self.ship_speed = 5.0
        
        # Bullet settings - MUCH FASTER
        self.bullet_speed = 10.0
        self.bullet_width = 5
        self.bullet_height = 15
        self.bullet_color = (255, 0, 0)  # Red bullets for better visibility
        self.bullets_allowed = 20  # More bullets allowed
        
        # Alien settings - Faster aliens
        self.alien_min_speed = 1.0
        self.alien_max_speed = 3.0