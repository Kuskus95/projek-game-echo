import pygame, sys
from level.level import (
    get_visible_tiles, TILE, EMPTY, SPAWN, 
    BUTTON1, BUTTON2, DOOR1, DOOR2, 
    FLOOR_STRIPE, WALL_METAL, PLATFORM_IRON, BG_PANEL
)
from player import Player
from objects import Button, Door
from tileset import TileSet

pygame.init()

# ================= CONFIG =================
WIDTH, HEIGHT = 1280, 720 
screen = pygame.display.set_mode((WIDTH, HEIGHT))
display = pygame.Surface((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# ================= CAMERA & ZOOM =================
cam_x, cam_y = 0, 0
zoom = 1.0
MIN_ZOOM = 0.5
MAX_ZOOM = 2.0

# ================= ASSET =================
bg = pygame.image.load("assets/bg/bg.png").convert()
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))
tileset = TileSet("assets/tiles")

# 🔒 SOLID TILES
SOLID_TILES = {FLOOR_STRIPE, WALL_METAL, PLATFORM_IRON}

# ================= OBJECTS =================
buttons = {} 
doors = {}
player = Player(100, 100)
spawned = False

# ================= GAME LOOP =================
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ===== FITUR ZOOM (KEMBALI DITAMBAHKAN) =====
        if e.type == pygame.MOUSEWHEEL:
            zoom += e.y * 0.1
            zoom = max(MIN_ZOOM, min(MAX_ZOOM, zoom))

    keys = pygame.key.get_pressed()

    # ===== CAMERA FOLLOW PLAYER =====
    cam_x = player.rect.centerx - WIDTH // 2
    cam_y = player.rect.centery - HEIGHT // 2

    # Bersihkan display dan gambar background statis
    display.blit(bg, (0, 0))
    platforms = []

    # ===== AMBIL DATA CHUNK YANG TERLIHAT =====
    visible_tiles = get_visible_tiles(cam_x, cam_y, WIDTH, HEIGHT)

    # --- LAYER 1: BACKGROUND PANEL (Dinding Belakang) ---
    for tx, ty, cell in visible_tiles:
        if cell == BG_PANEL:
            draw_x = (tx * TILE) - cam_x
            draw_y = (ty * TILE) - cam_y
            tile_img = tileset.get(cell)
            if tile_img:
                display.blit(tile_img, (draw_x, draw_y))

    # --- LAYER 2: TILES & OBJECTS ---
    for tx, ty, cell in visible_tiles:
        world_x = tx * TILE
        world_y = ty * TILE
        draw_x = world_x - cam_x
        draw_y = world_y - cam_y

        # 1. RENDER TILE SOLID (Angka)
        if isinstance(cell, int) and cell != EMPTY and cell != BG_PANEL:
            tile_img = tileset.get(cell)
            if tile_img:
                display.blit(tile_img, (draw_x, draw_y))
            if cell in SOLID_TILES:
                platforms.append(pygame.Rect(world_x, world_y, TILE, TILE))

        # 2. LOGIKA SPAWN & INISIALISASI OBJEK (String)
        elif isinstance(cell, str):
            if cell == SPAWN and not spawned:
                player.rect.topleft = (world_x, world_y - 32)
                spawned = True
            
            elif cell.startswith("t"): # Button
                if (tx, ty) not in buttons:
                    buttons[(tx, ty)] = Button(pygame.Rect(world_x, world_y, TILE, TILE), cell)
            
            elif cell.startswith("p"): # Door
                if (tx, ty) not in doors:
                    doors[(tx, ty)] = Door(pygame.Rect(world_x, world_y, TILE, TILE), cell)

    # --- LAYER 3: UPDATE & DRAW BUTTONS ---
    for b in buttons.values():
        b.update(player, keys)
        display.blit(b.img_on if b.active else b.img_off, (b.rect.x - cam_x, b.rect.y - cam_y))

    # --- LAYER 4: UPDATE & DRAW DOORS ---
    for d in doors.values():
        for b in buttons.values():
            # Jika ID angka sama (misal t1 dan p1), pintu terbuka
            if b.id[1:] == d.id[1:] and b.active:
                d.open = True
        
        display.blit(d.img_open if d.open else d.img_closed, (d.rect.x - cam_x, d.rect.y - cam_y))
        if not d.open:
            platforms.append(d.rect)

    # --- LAYER 5: PLAYER ---
    player.update(keys, platforms)
    display.blit(player.image, (player.rect.x - cam_x, player.rect.y - cam_y))

    # ================= FINAL RENDER DENGAN ZOOM =================
    # Hitung dimensi baru berdasarkan zoom
    new_size = (int(WIDTH * zoom), int(HEIGHT * zoom))
    scaled_display = pygame.transform.scale(display, new_size)

    # Hitung posisi agar display tetap di tengah screen
    render_pos = (
        (WIDTH - scaled_display.get_width()) // 2,
        (HEIGHT - scaled_display.get_height()) // 2
    )

    screen.fill((20, 20, 25)) # Warna dasar gelap agar transisi zoom halus
    screen.blit(scaled_display, render_pos)
    
    pygame.display.update()
    clock.tick(60)