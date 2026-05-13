import pygame
import random

# Initialize pygame
pygame.init()

# Screen size
WIDTH = 600
HEIGHT = 400

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Caterpillar Food Game")

# Clock
clock = pygame.time.Clock()

# Caterpillar settings
block_size = 20
speed = 10

# Font
font = pygame.font.SysFont(None, 35)

def draw_text(text, color, x, y):
    msg = font.render(text, True, color)
    screen.blit(msg, [x, y])

def game_loop():
    game_over = False

    # Starting position
    x = WIDTH // 2
    y = HEIGHT // 2

    # Movement
    x_change = 0
    y_change = 0

    # Caterpillar body
    caterpillar = []
    length = 1

    # Food position
    food_x = random.randrange(0, WIDTH - block_size, block_size)
    food_y = random.randrange(0, HEIGHT - block_size, block_size)

    score = 0

    while not game_over:

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -block_size
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = block_size
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -block_size
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = block_size
                    x_change = 0

        # Update position
        x += x_change
        y += y_change

        # Check wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        # Background
        screen.fill(WHITE)

        # Draw food
        pygame.draw.rect(screen, RED, [food_x, food_y, block_size, block_size])

        # Caterpillar head
        head = []
        head.append(x)
        head.append(y)

        caterpillar.append(head)

        # Remove extra blocks
        if len(caterpillar) > length:
            del caterpillar[0]

        # Self collision
        for block in caterpillar[:-1]:
            if block == head:
                game_over = True

        # Draw caterpillar
        for block in caterpillar:
            pygame.draw.rect(screen, GREEN, [block[0], block[1], block_size, block_size])

        # Food collision
        if x == food_x and y == food_y:
            food_x = random.randrange(0, WIDTH - block_size, block_size)
            food_y = random.randrange(0, HEIGHT - block_size, block_size)
            length += 1
            score += 1

        # Show score
        draw_text("Score: " + str(score), BLACK, 10, 10)

        pygame.display.update()

        # Game speed
        clock.tick(speed)

    pygame.quit()

# Run game
game_loop()