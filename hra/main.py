import asyncio
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

IMAGE_NAMES = ['start', 'quit', 'log_in', 'next', 'menu']   
TEXT_NAMES  = ['thanks', 'room1', 'room2', 'room3' ,'room4']                    

images = {}
texts = {}

def load_all():
    for name in IMAGE_NAMES:
        images[name] = pygame.image.load(f'image/{name}.png').convert_alpha()
    for name in TEXT_NAMES:
        with open(f'art/{name}.txt', encoding='utf-8') as f:
            texts[name] = f.read().splitlines()

load_all()


ascii_font = pygame.font.Font('fonts/mono.ttf', 5)
ui_font = pygame.font.Font('fonts/mono.ttf', 20)


def draw_art(lines, y, offset=0):
    x = 400 - ascii_font.size(max(lines, key=len))[0] // 2 + offset
    for i, line in enumerate(lines):
        text = ascii_font.render(line, True, (255, 255, 255))
        screen.blit(text, (x, y + i * ascii_font.get_linesize()))

class Button():
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))

def pick_room():
    n = random.randint(1, 100)
    if n <= 33:
        return 'room1'      # 1-33   -> 33%
    elif n <= 66:
        return 'room2'      # 34-66  -> 33%
    elif n <= 99:
        return 'room3'      # 67-99  -> 33%
    else:
        return 'room4'
  
start_button = Button(350, 200, images['start'])
exit_button = Button(350, 350, images['quit'])
log_button = Button(350, 275, images['log_in'])
next_button = Button(400, 500, images['next'])
menu_button = Button(290, 500, images['menu'])

async def main():
    running = True
    state = "menu"
    current_room= None
    next_count = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN and state == "menu":
                if exit_button.rect.collidepoint(event.pos):
                    state = "thanks"
            if event.type == pygame.MOUSEBUTTONDOWN and state == "menu":
                if start_button.rect.collidepoint(event.pos) :
                    if current_room is  None:    
                        current_room = pick_room()
                    state = "game"
            if event.type == pygame.MOUSEBUTTONDOWN and state == "game":
                            if next_button.rect.collidepoint(event.pos):
                                current_room = pick_room()
                                next_count += 1
                            elif menu_button.rect.collidepoint(event.pos):
                                state = "menu"


        screen.fill((30, 30, 40)) #just colour

        if state == "menu":
            start_button.draw()
            exit_button.draw()
            log_button.draw()
        elif state == "game":
            draw_art(texts[current_room], 40)
            label = ui_font.render(f"Room: {current_room}", True, (255, 255, 255))
            screen.blit(label, (20, 10))
            count_label = ui_font.render(f"Next pressed: {next_count}", True, (255, 255, 255))
            screen.blit(count_label, (20, 550))
            next_button.draw()
            menu_button.draw()
        else:
            draw_art(texts["thanks"], 80, 200 )
    
                                #after do not touch
        pygame.display.flip()
        clock.tick(60)

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())
