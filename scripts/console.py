import pygame
from scripts import settings

pygame.init()

console_on = False
transparent_surface = pygame.Surface((400, 400), pygame.SRCALPHA)
transparent_surface_for_commands = pygame.Surface((400, 350), pygame.SRCALPHA)
typing = False
hitbox = 0
font = pygame.font.Font(None, 38)
current_command = "> "
command_list = []
alphabet = "qwertyuiopasdfghjklzxcvbnm1234567890._"
camera_y = 0

def update(events, player):
    global typing, hitbox, current_command, camera_y
    hitbox = pygame.Rect(0, settings.screen_h - 400, 400, 400)
    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos()
            if hitbox.collidepoint(mouse):
                typing = True
            else:
                typing = False
        if event.type == pygame.KEYDOWN and typing:
            if pygame.key.get_pressed()[pygame.K_LSHIFT]:
                if event.key == pygame.K_MINUS:
                    current_command += "_"
            if event.key == pygame.K_MINUS and not pygame.key.get_pressed()[pygame.K_LSHIFT]:
                current_command += "-"
            keyname = pygame.key.name(event.key)
            if keyname in alphabet:
                current_command += keyname
            if event.key == pygame.K_SPACE:
                current_command += " "
            if event.key == pygame.K_BACKSPACE and len(current_command) > 2:
                current_command = current_command[:-1]
            if event.key == pygame.K_RETURN and current_command.strip() != ">":
                command_list.append(current_command)
                try:
                    get_command(current_command[1:], player)
                except:
                    pass
                current_command = "> "
        if event.type == pygame.MOUSEWHEEL:
            if event.y == 1:
                camera_y += 40
            if event.y == -1:
                camera_y -= 40
    if camera_y > 0:
        camera_y = 0
    y_top = 310 - (len(command_list) - 1)*40 - camera_y
    if len(command_list) < 9:
        camera_y = 0
    if y_top > 0 and len(command_list) > 8:
        camera_y = 310 - (len(command_list) - 1)*40

def render(screen:pygame.Surface):
    transparent_surface.fill((0, 0, 0, 210))
    transparent_surface_for_commands.fill((0, 0, 0, 0))
    pygame.draw.line(transparent_surface, (30, 30, 30, 210), (0, 350), (400, 350), 3)
    if typing:
        text = font.render(current_command + "|", False, (50, 255, 100))
        transparent_surface.blit(text, (0, 360))
    else:
        text = font.render(current_command, False, (50, 255, 100))
        transparent_surface.blit(text, (0, 360))
    y = 310
    for i in command_list[::-1]:
        transparent_surface_for_commands.blit(font.render(i, False, (50, 255, 100)), (0, y - camera_y))
        y -= 40
    screen.blit(transparent_surface, (0, settings.screen_h - 400))
    screen.blit(transparent_surface_for_commands, (0, settings.screen_h - 400))

def get_command(command:str, player):
    command = command.strip()
    while "  " in command:
        command = command.replace("  ", " ")
    words_in_command_list = command.split()
    if words_in_command_list[0] == "set":
        if words_in_command_list[1] == "gravity":
            settings.gravity = float(words_in_command_list[2])
        if words_in_command_list[1] == "player":
            setattr(player, words_in_command_list[2], float(words_in_command_list[3]))
    if command == "god mode":
        player.moving_speed = 10
        player.jump_power = 10