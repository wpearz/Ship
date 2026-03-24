import sys
import pygame

from Settings import Settings

from ship import Ship

from bullet import Bullet
class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width,self.settings.screen_height))
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullet = Bullet(self)
    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_keydown_events()
            self._check_keyup_events()
            self.ship.update()
            self._update_screen()
            #check_keydown_events()

#----------------------Watch for keyboard and mouse events------------------------            

         
          #ship movements:

    def _check_keydown_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_q or event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
    def _check_keyup_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False        

               #bullets movements:
                



                        
#----------------------Watch for keyboard and mouse events------------------------            
                 
    def _update_screen(self):
            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()
            self.bullet.blitme()
            #Make the most recently drawn screen visible
            pygame.display.flip()
            self.clock.tick(60)
if __name__ == '__main__':
    #Make a game instance,and run the game.
    black = AlienInvasion()
    black.run_game()


     
