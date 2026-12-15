class Settings:

    
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        self.ship_speed = 15
        self.ship_limit = 3
        self.tank_speed = 1.5
        self.tank_limit = 3
        self.tank_bullet_speed = 1.5
        self.tank_bullet_width = 5
        self.tank_bullet_height = 15
        self.tank_bullet_color = (60, 60, 60)
        self.tank_bullet_allowed = 3
        
        self.bullet_speed = 1.5
        self.bullet_width = 5
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullet_allowed = 3
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.speedup_scale = 1.1
        self.initialize_dynamic_settings()
        self.fleet_direction = 1

    def initialize_dynamic_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 3.0
        self.alien_speed = 1.0
        self.tank_speed = 1.5
        self.tank_bullet_speed
        self.fleet_direction = 1
    
    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.tank_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.tank_bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale

    