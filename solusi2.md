import pygame

pygame.init()

# Setup layar
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Gerak Persegi Panjang dengan Keyboard")

# Warna
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Posisi awal persegi panjang
x, y = 300, 200
width, height = 60, 40
speed = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Sprint mode
    current_speed = speed * 2 if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT] else speed

    # Kontrol gerakan + batas layar
    if keys[pygame.K_LEFT] and x > 0:
        x -= current_speed
    if keys[pygame.K_RIGHT] and x < 600 - width:
        x += current_speed
    if keys[pygame.K_UP] and y > 0:
        y -= current_speed
    if keys[pygame.K_DOWN] and y < 400 - height:
        y += current_speed

    # Background
    screen.fill(WHITE)

    # Gambar persegi panjang biru
    pygame.draw.rect(screen, BLUE, (x, y, width, height))

    pygame.display.flip()

pygame.quit()
