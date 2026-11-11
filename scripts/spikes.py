import pygame, random, pytmx
from scripts import utils, camera, settings, level, particle

pygame.init()

class Falling_Spikes:
    def __init__(self, coords):
        self.x, self.y = coords
        self.random_image = random.randint(0, 1)
        self.state = "hanging"
        self.speed = 0
        if self.random_image == 0:
            self.image = utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/spikes.png", 3.5)
        else:
            self.image = utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/spikes_trap.png", 3.5)
        self.h = self.__get_falling_height()
        self.height_hitbox = pygame.Rect(self.x, self.y, self.image.get_width(), self.h)
    def render(self, screen:pygame.Surface):
        screen.blit(self.image, (self.x - camera.camerax, self.y - camera.cameray))
        # pygame.draw.rect(screen, (255, 0, 0), self.hitbox.move(-camera.camerax, -camera.cameray), 1)

    def update(self, main_player):
        if self.state == "hanging":
            if self.height_hitbox.colliderect(main_player.get_hitbox()):
                self.state = "fall"
        else:
            self.speed += settings.gravity
            self.y += self.speed
            x = int((self.x + self.image.get_width()/2) // settings.tile_size)
            y = int((self.y + self.image.get_height()) // settings.tile_size)
            self.hitbox = self.get_hitbox()
            if self.hitbox.colliderect(main_player.get_hitbox()):
                main_player.damaged(20)
                main_player.state = "hit"
                spikes.remove(self)
            if (x, y) in level.hard_blocks:
                spikes.remove(self)
                particle.dust_particles.append(particle.Spike_Dust((self.x, self.y + 20)))

    def __get_falling_height(self):
        x = int((self.x + self.image.get_width()/2) // settings.tile_size)
        y = int((self.y + self.image.get_height()) // settings.tile_size)
        h = 0
        max_h = settings.level_height // settings.tile_size
        while (x, y) not in level.hard_blocks:
            h += 1
            y += 1
            if h == max_h:
                break
        return (h + 1) * settings.tile_size

    def get_hitbox(self):
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())

def load_spikes():
    map = pytmx.load_pygame("tiled/world.tmx")
    for (xt, yt, tile_id) in map.get_layer_by_name("spikes"):
        if tile_id != 0:
            spike = Falling_Spikes((xt * settings.tile_size, yt * settings.tile_size))
            spikes.append(spike)

spikes = []