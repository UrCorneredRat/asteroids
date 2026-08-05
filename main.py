import pygame; from constants import *; from logger import log_state, log_event;
from player import *;from asteroidfield import *; import sys; from asteroid import *;
from shot import *

def main():
    dt: float = 0.0
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    clock = pygame.time.Clock()
    Player.containers = (drawable,updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots,drawable,updatable)
    #updatable.update(dt)   

    player = Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)
    AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
        for asteroid_member in asteroids:
            if asteroid_member.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shots_member in shots:
                if asteroid_member.collides_with(shots_member):
                    log_event("asteroid_shot")
                    shots_member.kill()
                    asteroid_member.split()

        updatable.update(dt)               
        screen.fill("black")
        for member in drawable:
            member.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
