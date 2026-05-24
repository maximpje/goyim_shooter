import pygame
import math
import random

pygame.init()

class Hitler(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)

        self.image = pygame.image.load('pictures/hitler.png').convert()
        self.image = pygame.transform.scale(self.image,(self.image.get_width()*4, self.image.get_height()*4))
        self.rect = self.image.get_frect(center = (SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        pygame.Surface.set_colorkey(self.image, (255,255,255))

        self.direction = pygame.math.Vector2()
        self.speed = 10

        self.can_shoot = True
        self.shoot_time = 0
        self.shoot_cooldown = 100

    def shoot_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.shoot_time >= self.shoot_cooldown:
                self.can_shoot = True

    def update(self):

        jkeys = pygame.key.get_just_pressed()
        keys = pygame.key.get_pressed()

        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_q])
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_z])

        self.direction = self.direction.normalize() if self.direction else self.direction

        self.rect.center += self.direction * self.speed

        if jkeys[pygame.K_SPACE] and self.can_shoot:
            Swastika(swastika, self.rect.center, (all_sprites, all_swastika))

            self.can_shoot = False
            self.shoot_time = pygame.time.get_ticks()

        self.shoot_timer()

class Swastika(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(midbottom = pos)

        self.speed = 12

    def update(self):
        self.rect.centery -= self.speed
        if self.rect.bottom < 0:
            self.kill()

class Jood(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.image = pygame.transform.scale(jews,(jews.get_width() * 3,jews.get_height() * 3))
        self.rect = self.image.get_frect(center = pos)

        self.start_time = pygame.time.get_ticks()
        self.speed = random.randint(2, 8)

    def update(self):
        self.rect.centery += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

# pygame setup
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True
pygame.display.set_caption("goy shooter")

# imports
jews = pygame.image.load('pictures/jew.png').convert_alpha()
swastika = pygame.image.load("pictures/swastika.png")

# sprites
all_sprites = pygame.sprite.Group()
all_jews = pygame.sprite.Group()
all_swastika = pygame.sprite.Group()

hitler = Hitler(all_sprites)

# events
jood_event = pygame.event.custom_type()
pygame.time.set_timer(jood_event, 500)

while running:

    clock.tick(60)

    # event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == jood_event:
            x, y = random.randint(0, SCREEN_WIDTH), random.randint(-200, -100)
            Jood(jews, (x,y), (all_sprites, all_jews))

    all_sprites.update()

    for x in all_swastika:
        pygame.sprite.spritecollide(x, all_jews, True)

    # graphics
    screen.fill((255,255,255))
    all_sprites.draw(screen)

    pygame.display.flip()


pygame.quit()
