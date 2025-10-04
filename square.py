import pygame
pygame.init()

# Screen setup
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Move the Square")

x, y = 50, 50
velocity = 5
running = True

while running:
    pygame.time.delay(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: x -= velocity
    if keys[pygame.K_RIGHT]: x += velocity
    if keys[pygame.K_UP]: y -= velocity
    if keys[pygame.K_DOWN]: y += velocity

    screen.fill((0, 0, 0))  # Black background
    pygame.draw.rect(screen, (255, 0, 0), (x, y, 50, 50))  # Red square
    pygame.display.update()

pygame.quit()
