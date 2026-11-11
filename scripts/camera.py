from scripts import settings
import random

camerax = 0
cameray = 0

shake_timer = 0
shake_power = 1

def track(coords:tuple[float, float]):
    global camerax, cameray, shake_timer
    camerax += (coords[0] - settings.screen_w / 2 - camerax) / settings.camera_sensitivity
    cameray += (coords[1] - settings.screen_h / 2 - cameray) / settings.camera_sensitivity
    if shake_timer > 0:
        shake_timer -= 1
        camerax += random.randint(-shake_timer, shake_timer) * shake_power
        cameray += random.randint(-shake_timer, shake_timer) * shake_power
    if cameray > (settings.level_height - settings.screen_h):
        cameray = settings.level_height - settings.screen_h
    if cameray < 0:
        cameray = 0
    if camerax < 0:
        camerax = 0
    if camerax > (settings.level_width - settings.screen_w):
        camerax = settings.level_width - settings.screen_w