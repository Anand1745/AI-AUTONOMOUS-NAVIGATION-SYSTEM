import pygame
from simulation.environment import create_grid, draw_grid
from src.path_planning import astar

pygame.init()

screen = pygame.display.set_mode((600,600))
pygame.display.set_caption("Autonomous Navigation")

grid = create_grid()

start = (0, 0)
goal = (25, 25)

path = astar(grid, start, goal)

running = True

while running:
    screen.fill((255,255,255))

    draw_grid(screen, grid, path, start, goal)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()