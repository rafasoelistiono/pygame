import pygame
import sys

# Inisialisasi Pygame
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bola Memantul")

# Warna
WHITE = (255, 255, 255)

# Memuat gambar bola
ball = pygame.image.load("player.png") 
ball = pygame.transform.scale(ball, (50, 50))# Pastikan file bola.png ada di folder yang sama
ball_rect = ball.get_rect()

# Kecepatan bola
speed_x = 5
speed_y = 3

# Mengatur FPS
clock = pygame.time.Clock()

# Loop utama
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Update posisi bola
    ball_rect.x += speed_x
    ball_rect.y += speed_y

    # Pantulan di tepi layar
    if ball_rect.right >= WIDTH or ball_rect.left <= 0:
        speed_x = -speed_x
    if ball_rect.bottom >= HEIGHT or ball_rect.top <= 0:
        speed_y = -speed_y

    # Menggambar ke layar
    screen.fill(WHITE)
    screen.blit(ball, ball_rect)

    pygame.display.flip()
    clock.tick(60)  # 60 FPS