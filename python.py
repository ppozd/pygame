python

import pygame
import random

pygame.init()

width = 600
height = 400

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("SNAKE GAME")

clock = pygame.time.Clock()

snake_block = 10
snake_speed = 15

snake_list = []
snake_length = 1

x = width / 2
y = height / 2

x_change = 0
y_change = 0

food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10
food_y = round(random.randrange(0, height - snake_block) / 10.0) * 

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
            x_change = -snake_block
            y_change = 0
        elif event.key == pygame.K_RIGHT:
            x_change = snake_block
            y_change = 0
        elif event.key == pygame.K_UP
            x_change = 0
            y_change = snake_block
        elif event.key == pygame.K_DOWN
            x_change = 0
            y_change = -snake_block

    x += x_change
    y += y_change

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, (255, 0, 0), [food_x, food_y, snake_block, snake_block])

    snake_head = []
    snake_head.append(x)
    snake_head.append(y)
    snake_list.append(snake_head)

    if len(snake_list) > snake_length:
        el snake_list[0]

    for block in snake_list:
        pygame.draw.rect(screen, (0, 255, 0), [block[0], block[1], snake_block, snake_block])

    pygame.display.update()

    if x == food_x and y == food_y:
        food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10
        food_y = round(random.randrange(0, height - snake_block) / 10.0) * 10
        snake_length += 1

    clock.tick(snake_speed)

pygame.quit()


