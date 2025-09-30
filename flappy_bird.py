import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird 🐦")

# Game variables
gravity = 0.5
bird_movement = 0
game_active = True
score = 0
high_score = 0
font = pygame.font.SysFont('Arial', 30)

# Load images
background = pygame.image.load("background.jpg").convert()

bird = pygame.image.load("bird.png").convert_alpha()
bird = pygame.transform.scale(bird, (50, 35))
bird_rect = bird.get_rect(center=(100, 300))

# Ground settings (no image)
ground_height = 100
ground_color = (50, 200, 50)  # Green

# Pipe settings (using rectangles instead of images)
pipe_width = 70
pipe_height = 400
pipe_gap = 150
pipe_color = (0, 255, 0)
pipe_list = []

SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1200)
pipe_height_options = [200, 250, 300, 350]

# Game clock
clock = pygame.time.Clock()

def create_pipe_pair():
    height = random.choice(pipe_height_options)
    bottom_pipe = pygame.Rect(WIDTH + 50, height, pipe_width, HEIGHT - height - ground_height)
    top_pipe = pygame.Rect(WIDTH + 50, height - pipe_gap - pipe_height, pipe_width, pipe_height)
    return bottom_pipe, top_pipe

def move_pipes(pipes):
    for pipe in pipes:
        pipe.centerx -= 3
    return [pipe for pipe in pipes if pipe.right > -50]

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, pipe_color, pipe)

def check_collision(pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            return False
    if bird_rect.top <= -50 or bird_rect.bottom >= HEIGHT - ground_height:
        return False
    return True

def display_score(current_score, state):
    if state == "game":
        score_text = font.render(f"Score: {int(current_score)}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
    elif state == "game_over":
        score_text = font.render(f"Score: {int(current_score)}", True, (255, 255, 255))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 - 50))
        high_score_text = font.render(f"High Score: {int(high_score)}", True, (255, 255, 255))
        screen.blit(high_score_text, (WIDTH // 2 - high_score_text.get_width() // 2, HEIGHT // 2))

def update_score(score, pipes):
    for pipe in pipes:
        if 95 < pipe.centerx < 105:
            score += 0.5  # Two pipes per gap (top and bottom)
    return score

# Main Game Loop
running = True
while running:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_active:
                    bird_movement = 0
                    bird_movement -= 8
                else:
                    # Restart game
                    game_active = True
                    pipe_list.clear()
                    bird_rect.center = (100, 300)
                    bird_movement = 0
                    score = 0

        if event.type == SPAWNPIPE and game_active:
            bottom_pipe, top_pipe = create_pipe_pair()
            pipe_list.extend([bottom_pipe, top_pipe])

    if game_active:
        # Bird
        bird_movement += gravity
        bird_rect.centery += bird_movement
        screen.blit(bird, bird_rect)

        # Pipes
        pipe_list = move_pipes(pipe_list)
        draw_pipes(pipe_list)

        # Collision
        game_active = check_collision(pipe_list)

        # Score
        score = update_score(score, pipe_list)
        display_score(score, "game")
    else:
        if score > high_score:
            high_score = score
        display_score(score, "game_over")

    # Draw green ground
    pygame.draw.rect(screen, ground_color, pygame.Rect(0, HEIGHT - ground_height, WIDTH, ground_height))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()





