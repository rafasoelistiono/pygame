import pygame

pygame.init()

# Layar 500x500
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Game Pygame - Andi")

# Warna
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Background biru
    screen.fill(BLUE)

    # Lingkaran kuning di tengah
    pygame.draw.circle(screen, YELLOW, (250, 250), 50)

    # Persegi panjang hijau di kiri atas
    pygame.draw.rect(screen, GREEN, (20, 20, 100, 50))

    pygame.display.flip()

pygame.quit()