import pygame

class Player:
    def __init__(self, x, y):
        # ===== LOAD IMAGE =====
        self.image = pygame.image.load(
            "assets/player/player.png"
        ).convert_alpha()

        # ukuran sprite
        self.image = pygame.transform.scale(
            self.image, (32, 60)
        )

        # ===== RECT SESUAI GAMBAR =====
        self.rect = self.image.get_rect(topleft=(x, y))

        # ===== FISIKA =====
        self.vel_x = 0
        self.vel_y = 0

        self.speed = 3
        self.jump_power = -16
        self.gravity = 0.4
        self.on_ground = False

    def update(self, keys, platforms):
        # ================= INPUT =================
        self.vel_x = 0
        if keys[pygame.K_a]:
            self.vel_x = -self.speed
        if keys[pygame.K_d]:
            self.vel_x = self.speed

        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = self.jump_power
            self.on_ground = False

        # ================= GRAVITY =================
        self.vel_y += self.gravity
        if self.vel_y > 8:
            self.vel_y = 8

        # ================= MOVE X =================
        self.rect.x += self.vel_x
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vel_x > 0:
                    self.rect.right = p.left
                elif self.vel_x < 0:
                    self.rect.left = p.right

        # ================= MOVE Y =================
        self.rect.y += self.vel_y
        self.on_ground = False
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vel_y > 0:
                    self.rect.bottom = p.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:
                    self.rect.top = p.bottom
                    self.vel_y = 0

    # 🔑 FIX UTAMA DI SINI
    def draw(self, surf, cam_x=0, cam_y=0):
        surf.blit(
            self.image,
            (self.rect.x - cam_x, self.rect.y - cam_y)
        )

        # DEBUG HITBOX (opsional)
        # pygame.draw.rect(
        #     surf, (255, 0, 0),
        #     pygame.Rect(
        #         self.rect.x - cam_x,
        #         self.rect.y - cam_y,
        #         self.rect.width,
        #         self.rect.height
        #     ), 1
        # )
