import pygame
import random
import sys

pygame.init()

WIDTH = 600
HEIGHT = 400
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 35)

def game():

    snake = [(100, 100)]
    direction = (BLOCK, 0)

    food = (
        random.randrange(0, WIDTH, BLOCK),
        random.randrange(0, HEIGHT, BLOCK)
    )

    score = 0
    running = True
    game_over = False

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP and direction != (0, BLOCK):
                    direction = (0, -BLOCK)

                elif event.key == pygame.K_DOWN and direction != (0, -BLOCK):
                    direction = (0, BLOCK)

                elif event.key == pygame.K_LEFT and direction != (BLOCK, 0):
                    direction = (-BLOCK, 0)

                elif event.key == pygame.K_RIGHT and direction != (-BLOCK, 0):
                    direction = (BLOCK, 0)

                if game_over and event.key == pygame.K_r:
                    return

        if not game_over:

            head = (
                snake[0][0] + direction[0],
                snake[0][1] + direction[1]
            )

            snake.insert(0, head)

            if head == food:
                score += 1
                food = (
                    random.randrange(0, WIDTH, BLOCK),
                    random.randrange(0, HEIGHT, BLOCK)
                )
            else:
                snake.pop()

            if (
                head[0] < 0 or head[0] >= WIDTH or
                head[1] < 0 or head[1] >= HEIGHT or
                head in snake[1:]
            ):
                game_over = True

        screen.fill(BLACK)

        for part in snake:
            pygame.draw.rect(
                screen, GREEN,
                (part[0], part[1], BLOCK, BLOCK)
            )

        pygame.draw.rect(
            screen, RED,
            (food[0], food[1], BLOCK, BLOCK)
        )

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game_over:
            text = font.render("GAME OVER", True, RED)
            restart = font.render("Press R to Restart", True, WHITE)

            screen.blit(text, (220, 160))
            screen.blit(restart, (180, 210))

        pygame.display.update()
        clock.tick(10)

while True:
    game()