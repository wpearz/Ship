import pygame
from ship import Ship

class Bullet:
    def __init__(self,ship):
        self.screen = ship.screen
        self.screen_rect = ship.screen.get_rect()

        self.image = pygame.image.load(r"C:\Users\Administrator\Documents\Python_Projects\AlienInvasion\images\Bullet.bmp")
        self.rect = self.image.get_rect()
        self.rect.x += 5
        
    def blitme(self):
    #"""Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)

    
