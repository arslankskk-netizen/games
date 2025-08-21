import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
GROUND_HEIGHT = 80

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Bird properties
BIRD_WIDTH = 40
BIRD_HEIGHT = 30
bird_x = 60
bird_y = SCREEN_HEIGHT // 2
bird_velocity = 0
GRAVITY = 0.6
FLAP_STRENGTH = -10

# Pipe properties
PIPE_WIDTH = 60
PIPE_GAP = 150
pipe_speed = 3
pipes = []

# Score
score = 0
high_score = 0

# Fonts
font = pygame.font.SysFont(None, 36)

# Screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

def reset_game():
    global bird_y, bird_velocity, pipes, score
    bird_y = SCREEN_HEIGHT // 2
    bird_velocity = 0
    pipes = []
    score = 0

def add_pipe():
    gap_y = random.randint(100, SCREEN_HEIGHT - PIPE_GAP - GROUND_HEIGHT - 50)
    pipes.append({'x': SCREEN_WIDTH, 'gap_y': gap_y})

def draw_bird():
    pygame.draw.rect(screen, RED, (bird_x, int(bird_y), BIRD_WIDTH, BIRD_HEIGHT))

def draw_pipes():
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, (pipe['x'], 0, PIPE_WIDTH, pipe['gap_y']))
        pygame.draw.rect(screen, GREEN, (pipe['x'], pipe['gap_y'] + PIPE_GAP, PIPE_WIDTH, SCREEN_HEIGHT - pipe['gap_y'] - PIPE_GAP - GROUND_HEIGHT))

def draw_ground():
    pygame.draw.rect(screen, BLACK, (0, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH, GROUND_HEIGHT))

def draw_score():
    score_surface = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_surface, (10, 10))
    hs_surface = font.render(f"High Score: {high_score}", True, WHITE)
    screen.blit(hs_surface, (10, 40))

def collision():
    # Bird hits ground or flies too high
    if bird_y + BIRD_HEIGHT > SCREEN_HEIGHT - GROUND_HEIGHT or bird_y < 0:
        return True
    # Bird hits pipes
    for pipe in pipes:
        if bird_x + BIRD_WIDTH > pipe['x'] and bird_x < pipe['x'] + PIPE_WIDTH:
            if bird_y < pipe['gap_y'] or bird_y + BIRD_HEIGHT > pipe['gap_y'] + PIPE_GAP:
                return True
    return False

def main():
    global bird_y, bird_velocity, score, high_score

    reset_game()
    add_pipe()
    running = True
    frame = 0

    while running:
        clock.tick(60)
        screen.fill(BLUE)
        draw_ground()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = FLAP_STRENGTH
                if event.key == pygame.K_r:
                    reset_game()
                    add_pipe()

        # Bird physics
        bird_velocity += GRAVITY
        bird_y += bird_velocity

        # Pipe movement and generation
        for pipe in pipes:
            pipe['x'] -= pipe_speed
        if pipes and pipes[0]['x'] < -PIPE_WIDTH:
            pipes.pop(0)
            score += 1
            if score > high_score:
                high_score = score
        if pipes and pipes[-1]['x'] < SCREEN_WIDTH - 200:
            add_pipe()

        draw_bird()
        draw_pipes()
        draw_score()

        if collision():
            draw_score()
            pygame.display.flip()
            pygame.time.wait(1500)
            reset_game()
            add_pipe()
            continue

        pygame.display.flip()

if __name__ == "__main__":
    main()