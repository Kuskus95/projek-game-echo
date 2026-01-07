import pygame

# ================= BUTTON =================
class Button:
    def __init__(self, rect, id):
        self.rect = rect
        self.id = id
        self.active = False

        self.img_off = pygame.image.load(
            "assets/objects/button_off.png"
        ).convert_alpha()

        self.img_on = pygame.image.load(
            "assets/objects/button_on.png"
        ).convert_alpha()

        self.img_off = pygame.transform.scale(self.img_off, rect.size)
        self.img_on = pygame.transform.scale(self.img_on, rect.size)

    def update(self, player, keys):
        if self.rect.colliderect(player.rect):
            if keys[pygame.K_e]:
                self.active = True

    def draw(self, surf):
        if self.active:
            surf.blit(self.img_on, self.rect.topleft)
        else:
            surf.blit(self.img_off, self.rect.topleft)


# ================= DOOR =================
class Door:
    def __init__(self, rect, id):
        self.rect = rect
        self.id = id
        self.open = False

        self.img_closed = pygame.image.load(
            "assets/objects/door_closed.png"
        ).convert_alpha()

        self.img_open = pygame.image.load(
            "assets/objects/door_open.png"
        ).convert_alpha()

        self.img_closed = pygame.transform.scale(self.img_closed, rect.size)
        self.img_open = pygame.transform.scale(self.img_open, rect.size)

    def draw(self, surf):
        if self.open:
            surf.blit(self.img_open, self.rect.topleft)
        else:
            surf.blit(self.img_closed, self.rect.topleft)
