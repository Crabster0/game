import asyncio
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()



#image of a buttom
start_img = pygame.image.load('image/start.png').convert_alpha()
exit_img = pygame.image.load('image/quit.png').convert_alpha()
log_img = pygame.image.load('image/log_in.png').convert_alpha()

ascii_font = pygame.font.Font('fonts/mono.ttf', 5)
def load_art(name):
    with open(f'art/{name}.txt', encoding='utf-8') as f:
        return f.read().splitlines()

def draw_art(lines, y):
    x = 600 - ascii_font.size(max(lines, key=len))[0] // 2
    for i, line in enumerate(lines):
        text = ascii_font.render(line, True, (255, 255, 255))
        screen.blit(text, (x, y + i * ascii_font.get_linesize()))

art = {name: load_art(name) for name in ("thanks",)}


class Button():
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))


start_button = Button(350, 200, start_img)
exit_button = Button(350, 350, exit_img)
log_button = Button(350, 275, log_img)



async def main():
    running = True
    state = "menu"

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and state == "menu":
                if exit_button.rect.collidepoint(event.pos):
                    state = "thanks"

        screen.fill((30, 30, 40)) #just colour

        if state == "menu":
            start_button.draw()
            exit_button.draw()
            log_button.draw()
        else:
            draw_art(art["thanks"], 80)
                                #after do not touch
        pygame.display.flip()
        clock.tick(60)

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())
