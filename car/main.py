import pygame
import random

pygame.init()

# ================= НАСТРОЙКИ =================
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")

FPS = 60
clock = pygame.time.Clock()

# Цвета
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
BLACK = (0, 0, 0)

# ================= ЗАГРУЗКА ИЗОБРАЖЕНИЙ =================
player_img = pygame.image.load("player.png").convert_alpha()
enemy_img = pygame.image.load("enemy.png").convert_alpha()
coin_img = pygame.image.load("coin.png").convert_alpha()

# Масштабирование (чтобы совпадали размеры)
player_img = pygame.transform.scale(player_img, (50, 80))
enemy_img = pygame.transform.scale(enemy_img, (50, 80))
coin_img = pygame.transform.scale(coin_img, (30, 30))

# ================= ИГРОК =================
player_x = WIDTH // 2 - 25
player_y = HEIGHT - 100
player_speed = 5

# ================= ВРАГ =================
enemy_x = random.randint(50, WIDTH - 50)
enemy_y = -100
enemy_speed = 5

# ================= МОНЕТА =================
coin_x = random.randint(50, WIDTH - 50)
coin_y = -100
coin_speed = 4

# ================= СЧЁТ =================
score = 0
font = pygame.font.SysFont(None, 36)

# ================= ДОРОГА =================
road_y = 0

# ================= ИГРОВОЙ ЦИКЛ =================
running = True
while running:
    clock.tick(FPS)

    # -------- СОБЫТИЯ --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -------- УПРАВЛЕНИЕ --------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - 50:
        player_x += player_speed

    # -------- ДВИЖЕНИЕ ВРАГА --------
    enemy_y += enemy_speed
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(50, WIDTH - 50)

    # -------- ДВИЖЕНИЕ МОНЕТЫ --------
    coin_y += coin_speed
    if coin_y > HEIGHT:
        coin_y = -100
        coin_x = random.randint(50, WIDTH - 50)

    # -------- СТОЛКНОВЕНИЯ --------
    player_rect = pygame.Rect(player_x, player_y, 50, 80)
    enemy_rect = pygame.Rect(enemy_x, enemy_y, 50, 80)
    coin_rect = pygame.Rect(coin_x, coin_y, 30, 30)

    # Монета
    if player_rect.colliderect(coin_rect):
        score += 1
        coin_y = -100
        coin_x = random.randint(50, WIDTH - 50)

    # Враг (Game Over)
    if player_rect.colliderect(enemy_rect):
        print("GAME OVER")
        running = False

    # -------- УСЛОЖНЕНИЕ --------
    if score > 0 and score % 5 == 0:
        enemy_speed += 0.002

    # -------- ОТРИСОВКА --------
    screen.fill(WHITE)

    # Дорога (движущаяся)
    road_y += 5
    if road_y >= HEIGHT:
        road_y = 0

    pygame.draw.rect(screen, GRAY, (0, road_y, WIDTH, HEIGHT))
    pygame.draw.rect(screen, GRAY, (0, road_y - HEIGHT, WIDTH, HEIGHT))

    # Разметка дороги
    for i in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 5, i + road_y % 40, 10, 20))

    # Объекты
    screen.blit(player_img, (player_x, player_y))
    screen.blit(enemy_img, (enemy_x, enemy_y))
    screen.blit(coin_img, (coin_x, coin_y))

    # Счёт (правый верхний угол)
    text = font.render(f"Coins: {score}", True, BLACK)
    screen.blit(text, (WIDTH - text.get_width() - 10, 10))

    pygame.display.update()

pygame.quit()