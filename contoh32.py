import pygame
import sys
import random

# --- Inisialisasi ---
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pacman Eat Berry")
clock = pygame.time.Clock()

# --- Sprite Class ---
class Pacman(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("player.png")
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.rect = self.image.get_rect()
        self.x = 150.0
        self.y = 150.0
        self.rect.center = (self.x, self.y)
        self.speed = 0.5  # Dikurangi untuk gerakan lebih lambat

    def update(self, keys):
        old_x = self.x
        old_y = self.y

        if keys[pygame.K_LEFT]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
        if keys[pygame.K_UP]:
            self.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.y += self.speed

        # Batas layar
        self.x = max(0, min(800 - self.rect.width, self.x))
        self.y = max(0, min(600 - self.rect.height, self.y))

        # Cek tabrakan dengan dinding
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)
        if pygame.sprite.spritecollide(self, walls, False):
            self.x = old_x
            self.y = old_y
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)


class Berry(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("ghost.png")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()

    def random_position(self):
        self.rect.x = random.randint(50, 750)
        self.rect.y = random.randint(50, 550)
        while any(wall.rect.colliderect(self.rect) for wall in walls):
            self.rect.x = random.randint(50, 750)
            self.rect.y = random.randint(50, 550)


class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill((0, 0, 255))
        self.rect = self.image.get_rect(topleft=(x, y))


# --- Buat Objek ---
pacman = Pacman()
berry = Berry()

# --- Buat Dinding Maze ---
walls = pygame.sprite.Group()
# Contoh maze sederhana
wall1 = Wall(100, 100, 20, 400)  # Vertikal kiri
wall2 = Wall(200, 200, 400, 20)  # Horizontal atas
wall3 = Wall(680, 100, 20, 400)  # Vertikal kanan
wall4 = Wall(200, 480, 400, 20)  # Horizontal bawah
wall5 = Wall(300, 300, 20, 200)  # Vertikal tengah
walls.add(wall1, wall2, wall3, wall4, wall5)

all_sprites = pygame.sprite.Group()
all_sprites.add(pacman)
all_sprites.add(berry)
all_sprites.add(walls)

# Set posisi berry awal
berry.random_position()

# --- Skor ---
score = 0
font = pygame.font.SysFont("Arial", 28)

# --- Game Loop ---
running = True
while running:
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update posisi pacman
    all_sprites.update(keys)

    # Cek tabrakan pacman dan berry
    if pygame.sprite.collide_rect(pacman, berry):
        score += 1
        berry.random_position()  # Berry pindah ke tempat baru

    # Gambar latar
    screen.fill((30, 30, 50))

    # Tampilkan sprite
    all_sprites.draw(screen)

    # Tampilkan skor
    text = font.render(f"Score: {score}", True, (255, 255, 0))
    screen.blit(text, (10, 10))

    # Refresh layar
    pygame.display.flip()

pygame.quit()
sys.exit()
