import pygame, pytmx
from scripts import animation, utils, camera, settings, level

pygame.init()

class Button:
    def __init__(self, coords, key):
        self.x, self.y = coords
        self.key = key
        self.images = {
            "pressed": utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/buttom_pressed.png", 4),
            "not pressed": utils.load_image("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/buttom.png", 4)
        }
        self.state = "not pressed"

    def render(self, screen:pygame.Surface):
        screen.blit(self.images[self.state], (self.x - camera.camerax, self.y - camera.cameray))

    def update(self, main_player):
        self.hitbox = self.get_hitbox()
        if self.hitbox.colliderect(main_player.get_hitbox()):
            self.state = "pressed"
            doors[self.key].state = "open"

    def get_hitbox(self):
        return pygame.Rect(self.x, self.y, self.images[self.state].get_width(), self.images[self.state].get_height())

class Door:
    def __init__(self, coords, key):
        self.x, self.y = coords
        self.key = key
        self.anims = {
            "closed": animation.Animation("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/strange_door_closed_anim_strip_10.png", 4, 10, 0.2),
            "open": animation.Animation("assets/platformer_metroidvania asset pack v1.01/miscellaneous sprites/strange_door_opening_anim_strip_14.png", 4, 14, 0.1, False)
        }
        self.state = "closed"

    def render(self, screen:pygame.Surface):
        self.anims[self.state].render(screen, (self.x - camera.camerax, self.y - camera.cameray), "right")
        hitbox = self.get_hitbox()
        pygame.draw.rect(screen, (255, 0, 0), hitbox.move(-camera.camerax, -camera.cameray), 1)
        
    def update(self):
        self.anims[self.state].update()

    def get_hitbox(self):
        if self.state == "closed":
            return pygame.Rect(self.x, self.y, self.anims[self.state].images[0].get_width() * 4, self.anims[self.state].images[0].get_height() * 4)
        if self.state == "open":
            index = self.anims[self.state].index
            ypos = self.y + self.anims[self.state].images[0].get_height() / 12 * index
            height = self.anims[self.state].current_image().get_height() - self.anims[self.state].images[0].get_height() / 12 * index
            width = self.anims[self.state].current_image().get_width()
            return pygame.Rect(self.x, ypos, width, height)

buttons = {
    
}

doors = {
    
}


def load_button_and_doors():
    world = pytmx.load_pygame("tiled/world.tmx")
    key = 0
    for (xt, yt, tile_id) in world.get_layer_by_name("doors"):
        if tile_id != 0:
            door = Door((xt * settings.tile_size, yt * settings.tile_size - 130), key)
            doors[key] = door
            key += 1
            level.hard_objects.append(door)
    key = 0
    for (xt, yt, tile_id) in world.get_layer_by_name("buttons"):
        if tile_id != 0:
            buttons[key] = Button((xt * settings.tile_size, yt * settings.tile_size + 40), key)
            key += 1
    if len(buttons) != len(doors):
        raise Exception("buttons length is not the same as doors length")
