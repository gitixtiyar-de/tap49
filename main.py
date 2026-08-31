import pygame, random, sys

pygame.init()
screen = pygame.display.set_mode((800,500))
clock = pygame.time.Clock()

arrow = None
target = pygame.Rect(650,200,60,60)
score = 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if e.type == pygame.MOUSEBUTTONDOWN:
            arrow = pygame.Rect(100,230,40,5)

    if arrow:
        arrow.x += 12

        if arrow.colliderect(target):
            score += 1
            arrow = None
            target.y = random.randint(50,400)

        elif arrow.x > 800:
            arrow = None

    screen.fill((100,180,240))

    pygame.draw.rect(screen,(120,70,30),(650,200,60,60))
    pygame.draw.circle(screen,(220,50,50),target.center,20)

    if arrow:
        pygame.draw.rect(screen,(80,50,20),arrow)

    font = pygame.font.Font(None,40)
    screen.blit(font.render(f"Score: {score}",True,"white"),(20,20))

    pygame.display.flip()
    clock.tick(60)