# flappy_pocong.py
import pygame
import sys
import random

pygame.init()

# --- Konstanta ---
WIDTH, HEIGHT = 400, 600
FPS = 60

# Warna
SKY = (135, 206, 235)
GREEN = (34, 139, 34)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (200, 200, 200)
RED = (200, 30, 30)

# Setup layar
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("👻 Flappy Pocong")
clock = pygame.time.Clock()

# Variabel pocong
pocong_x = 60
pocong_y = HEIGHT // 2
pocong_velocity = 0.0
gravity = 0.5
jump_strength = -9.5

# Pipa
pipe_width = 70
pipe_gap = 160
pipe_velocity = 3.5
pipes = []
spawn_interval = 1500  # ms
last_spawn_time = pygame.time.get_ticks()

# Skor
score = 0
font = pygame.font.SysFont("Consolas", 28, bold=True)


# --- Fungsi utilitas ---
def create_pipe():
    top_h = random.randint(50, HEIGHT - pipe_gap - 50)
    top_rect = pygame.Rect(WIDTH, 0, pipe_width, top_h)
    bottom_rect = pygame.Rect(WIDTH, top_h + pipe_gap, pipe_width, HEIGHT - (top_h + pipe_gap))
    return (top_rect, bottom_rect, False)


def draw_pipes(pipes_list):
    for top, bottom, _ in pipes_list:
        pygame.draw.rect(screen, GREEN, top)
        pygame.draw.rect(screen, GREEN, bottom)


def check_collision(pocong_rect, pipes_list):
    if pocong_rect.top <= 0 or pocong_rect.bottom >= HEIGHT:
        return True
    for top, bottom, _ in pipes_list:
        if pocong_rect.colliderect(top) or pocong_rect.colliderect(bottom):
            return True
    return False


def draw_pocong(x, y):
    """Gambar karakter pocong lucu"""
    # Badan
    pygame.draw.rect(screen, WHITE, (x - 15, y - 30, 30, 60), border_radius=8)
    # Kepala
    pygame.draw.circle(screen, WHITE, (x, y - 40), 15)
    # Ikatan atas
    pygame.draw.line(screen, BLACK, (x - 5, y - 55), (x + 5, y - 55), 2)
    # Ikatan bawah
    pygame.draw.line(screen, BLACK, (x - 8, y + 25), (x + 8, y + 25), 2)
    # Mata
    pygame.draw.circle(screen, BLACK, (x - 5, y - 43), 3)
    pygame.draw.circle(screen, BLACK, (x + 5, y - 43), 3)
    # Mulut
    pygame.draw.arc(screen, BLACK, (x - 6, y - 38, 12, 6), 3.14, 0, 2)


def reset_game():
    global pocong_y, pocong_velocity, pipes, score, last_spawn_time
    pocong_y = HEIGHT // 2
    pocong_velocity = 0.0
    pipes = [create_pipe()]
    score = 0
    last_spawn_time = pygame.time.get_ticks()


# --- Init game ---
reset_game()
running = True
game_over = False

# --- Loop utama ---
while running:
    dt = clock.tick(FPS)
    screen.fill(SKY)

    # Event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not game_over:
                    pocong_velocity = jump_strength
                else:
                    game_over = False
                    reset_game()
            if event.key == pygame.K_r:
                game_over = False
                reset_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not game_over:
                pocong_velocity = jump_strength
            else:
                game_over = False
                reset_game()

    if not running:
        break

    # Spawn pipe
    now = pygame.time.get_ticks()
    if not game_over and now - last_spawn_time > spawn_interval:
        pipes.append(create_pipe())
        last_spawn_time = now

    # Update pocong
    if not game_over:
        pocong_velocity += gravity
        pocong_y += pocong_velocity

    pocong_rect = pygame.Rect(int(pocong_x - 15), int(pocong_y - 30), 30, 60)

    # Update pipa
    if not game_over:
        new_pipes = []
        for top, bottom, passed in pipes:
            top.x -= pipe_velocity
            bottom.x -= pipe_velocity
            if top.right > 0:
                new_pipes.append((top, bottom, passed))
        pipes = new_pipes

        # Cek skor
        for i, (top, bottom, passed) in enumerate(pipes):
            pipe_center_x = top.x + pipe_width // 2
            if not passed and pipe_center_x < pocong_x:
                pipes[i] = (top, bottom, True)
                score += 1

    # Gambar semua
    draw_pipes(pipes)
    draw_pocong(int(pocong_x), int(pocong_y))
    pygame.draw.rect(screen, GREY, (0, HEIGHT - 30, WIDTH, 30))

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Cek tabrakan
    if check_collision(pocong_rect, pipes) and not game_over:
        game_over = True

    # Game over text
    if game_over:
        over_font = pygame.font.SysFont("Consolas", 36, bold=True)
        t1 = over_font.render("💀 Game Over", True, RED)
        t2 = font.render("Press SPACE or R to Restart", True, BLACK)
        screen.blit(t1, (WIDTH // 2 - t1.get_width() // 2, HEIGHT // 2 - 40))
        screen.blit(t2, (WIDTH // 2 - t2.get_width() // 2, HEIGHT // 2 + 10))

    pygame.display.flip()

pygame.quit()
sys.exit()