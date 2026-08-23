import pygame
import sys

pygame.init()

width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Bouncing Ball Simulation")

ball_radius = 20
ball_color = (255, 0, 0)  # Red

x, y = width // 2, height // 2
dx, dy = 4, 3  # Velocity

clock = pygame.time.Clock()
running = True

while running:
    screen.fill((0, 0, 0))  # Clear screen with black

    pygame.draw.circle(screen, ball_color, (x, y), ball_radius)

    x += dx
    y += dy

    if x - ball_radius <= 0 or x + ball_radius >= width:
        dx = -dx

    if y - ball_radius <= 0 or y + ball_radius >= height:
        dy = -dy

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)  # 60 frames per second

pygame.quit()
sys.exit()
