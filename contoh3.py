import pygame
import sys

# Inisialisasi Pygame
pygame.init()

# Membuat window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Menampilkan Gambar")

# Load gambar
player_img = pygame.image.load("player.png")
player_img = pygame.transform.scale(player_img, (50, 50))
player_rect = player_img.get_rect()
player_rect.center = (400, 300)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Warna latar
    screen.fill((50, 50, 100))

    # Tampilkan gambar
    screen.blit(player_img, player_rect)

    # Update layar
    pygame.display.flip()

pygame.quit()
sys.exit()