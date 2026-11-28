import pygame, pytmx
from scripts import animation, utils, camera, settings

pygame.init()

class Button:
    def __init__(self, coords, key):
        self.x, self.y = coords
        self.key = key
        self.images = {
            "pressed": utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/buttom_pressed.png", 1),
            "not pressed": utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/buttom.png", 1)
        }
        self.state = "not pressed"

    def render(self, screen:pygame.Surface):
        screen.blit(self.images[self.state], (self.x - camera.camerax, self.y - camera.cameray))

    def update(self, main_player):
        self.hitbox = self.get_hitbox()
        if self.hitbox.colliderect(main_player.hitbox):
            self.state = "pressed"
            doors[self.key].state = "open"

    def get_hitbox(self):
        return pygame.Rect(self.x, self.y, self.images[self.state].get_width(), self.images[self.state].get_height())

class Door:
    def __init__(self, coords, key):
        self.x, self.y = coords
        self.key = key
        self.anims = {
            "closed": animation.Animation("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/strange_door_closed_anim_strip_10.png", 1, 10, 0.2),
            "open": animation.Animation("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/strange_door_opening_anim_strip_14.png", 1, 14, 0.1, False)
        }
        self.state = "closed"

    def render(self, screen:pygame.Surface):
        self.anims[self.state].render(screen, (self.x - camera.camerax, self.y - camera.cameray), "right")
        
    def update(self):
        self.anims[self.state].update()

buttons = {
    
}

doors = {
    
}


def load_button_and_doors():
    world = pytmx.load_pygame("tiled/world.tmx")
    key = 0
    for (xt, yt, tile_id) in world.get_layer_by_name("doors"):
        if tile_id != 0:
            doors[key] = Door((xt * settings.tile_size, yt * settings.tile_size), key)
            key += 1
    key = 0
    for (xt, yt, tile_id) in world.get_layer_by_name("buttons"):
        if tile_id != 0:
            buttons[key] = Door((xt * settings.tile_size, yt * settings.tile_size), key)
    if len(buttons) != len(doors):
        raise Exception("buttons length is not the same as doors length")