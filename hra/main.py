import asyncio
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

#image of a buttom
start_img = pygame.image.load('image/start.png').convert_alpha()
exit_img = pygame.image.load('image/quit.png').convert_alpha()
log_img = pygame.image.load('image/log_in.png').convert_alpha()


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

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((30, 30, 40)) #just colour


        start_button.draw()
        exit_button.draw()
        log_button.draw()
                                #after do not touch
        pygame.display.flip()
        clock.tick(60)

        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())
