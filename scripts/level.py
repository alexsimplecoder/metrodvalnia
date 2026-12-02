import pygame
import pytmx
from scripts import utils, settings, camera

pygame.init()

hard_objects = []
hard_blocks:dict[tuple[int, int], pygame.Rect] = {

}
world = None
map = None

def render(screen:pygame.Surface):
    screen.blit(world, (0 - camera.camerax, 0 - camera.cameray))
    # for i in hard_blocks.values():
    #     pygame.draw.rect(screen, (255, 0, 0), i, 1)

def load_level():
    global world, map
    map = pytmx.load_pygame("tiled/world.tmx")
    world = utils.load_image("tiled/world.png", settings.level_scale)
    settings.level_width = world.get_width()
    settings.level_height = world.get_height()
    for x, y, gid in map.get_layer_by_name("ground"):
        if gid != 0:
            hard_blocks[(x, y)] = pygame.Rect((x * settings.tile_size, y * settings.tile_size, settings.tile_size, settings.tile_size))

def get_collisions(phit:pygame.Rect) -> list[pygame.Rect]:
    kletka_x1 = phit.left // settings.tile_size
    kletka_x2 = phit.right // settings.tile_size
    kletka_y1 = phit.top // settings.tile_size
    kletka_y2 = phit.bottom // settings.tile_size
    colliding_blocks = []
    for x in range(int(kletka_x1), int(kletka_x2 + 1)):
        for y in range(int(kletka_y1), int(kletka_y2 + 1)):
            if (x, y) in hard_blocks:
                colliding_blocks.append(hard_blocks[(x, y)])
    for hard_object in hard_objects:
        if phit.colliderect(hard_object.get_hitbox()):
            colliding_blocks.append(hard_object.get_hitbox())
    return colliding_blocks