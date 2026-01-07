# level/level.py
from .prefabs import PREFABS
from .world_layout import WORLD_LAYOUT
from .config import * # Mengambil semua termasuk BUTTON1, DOOR1, dll

world = {}

def generate_chunk(cx, cy):
    key = (cx, cy)
    prefab_name = WORLD_LAYOUT.get(key, "empty")
    return PREFABS.get(prefab_name, PREFABS["empty"])

def get_chunk(cx, cy):
    if (cx, cy) not in world:
        world[(cx, cy)] = generate_chunk(cx, cy)
    return world[(cx, cy)]

def get_visible_tiles(cam_x, cam_y, screen_w, screen_h):
    tiles = []
    # Mengonversi koordinat kamera ke koordinat tile
    start_x = int(cam_x // TILE)
    start_y = int(cam_y // TILE)
    end_x = int((cam_x + screen_w) // TILE + 1)
    end_y = int((cam_y + screen_h) // TILE + 1)

    for ty in range(start_y, end_y):
        for tx in range(start_x, end_x):
            cx, cy = tx // CHUNK_SIZE, ty // CHUNK_SIZE
            lx, ly = tx % CHUNK_SIZE, ty % CHUNK_SIZE
            
            chunk = get_chunk(cx, cy)
            cell = chunk[ly][lx] # Pastikan urutan ly, lx (baris, kolom)
            tiles.append((tx, ty, cell))
    return tiles