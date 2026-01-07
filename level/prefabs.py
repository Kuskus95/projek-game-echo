from .config import *

def empty_chunk():
    """Interior: Dinding lab penuh"""
    return [[BG_PANEL for _ in range(CHUNK_SIZE)] for _ in range(CHUNK_SIZE)]

def outside_chunk():
    """Eksterior: Langit kosong (hanya udara)"""
    return [[EMPTY for _ in range(CHUNK_SIZE)] for _ in range(CHUNK_SIZE)]

PREFABS = {}

# =========================================================
# 1. ROOM START (0, 0) - "Area Luar & Gerbang Masuk"
# =========================================================
room_start = outside_chunk()

# Lantai Tanah/Aspal
for x in range(CHUNK_SIZE):
    room_start[CHUNK_SIZE - 1][x] = FLOOR_STRIPE

# --- MEMBANGUN FASAD GEDUNG ---
start_building_x = 8
door_width = 1 # Tentukan lebar pintu di sini (misal 2 tile)

for x in range(start_building_x, CHUNK_SIZE):
    # Lantai & Atap gedung
    room_start[CHUNK_SIZE - 1][x] = FLOOR_STRIPE
    room_start[0][x] = WALL_METAL
    
    # Isi dinding latar belakang (Indoor)
    for y in range(1, CHUNK_SIZE - 1):
        room_start[y][x] = BG_PANEL

# --- TEMBOK DEPAN DENGAN LUBANG PINTU LEBAR ---
for y in range(1, CHUNK_SIZE - 1):
    # Hanya gambar tembok jika di luar area pintu (pintu ada di y=14 dan y=13)
    if y < CHUNK_SIZE - 3: 
        room_start[y][start_building_x] = WALL_METAL
    else:
        # Jika ingin ada tiang di sisi pintu yang lebar, biarkan kosong atau isi pintu
        pass

# --- PINTU MASUK LEBAR (2 Tile Lebar, 2 Tile Tinggi) ---
# Kita buat 2x2 agar terlihat seperti gerbang besar
for dx in range(door_width):
    room_start[CHUNK_SIZE - 2][start_building_x + dx] = DOOR1
    room_start[CHUNK_SIZE - 3][start_building_x + dx] = DOOR1

# --- TOMBOL DI LUAR ---
room_start[CHUNK_SIZE - 2][start_building_x - 4] = BUTTON1

# SPAWN PLAYER
room_start[CHUNK_SIZE - 2][2] = SPAWN

PREFABS["room_start"] = room_start
# =========================================================
# 2. ROOM BASIC (1, 0) - "Interior Lab & Trapdoor"
# Ruangan tertutup dengan akses pintu di lantai.
# =========================================================
room_basic = empty_chunk()

# --- MENUTUP RUANGAN (Atap, Lantai, Dinding Kanan) ---
for x in range(CHUNK_SIZE):
    # Atap Metal Solid
    room_basic[0][x] = WALL_METAL
    
    # Lantai dengan PINTU BAWAH TANAH di tengah (lebar 2 tile)
    if x in [7, 8]:
        room_basic[CHUNK_SIZE - 1][x] = DOOR2 
    else:
        room_basic[CHUNK_SIZE - 1][x] = FLOOR_STRIPE

# Dinding Kanan Tertutup Rapat (Agar player tidak bisa ke kanan)
for y in range(0, CHUNK_SIZE):
    room_basic[y][CHUNK_SIZE - 1] = WALL_METAL

# --- PLATFORM & TOMBOL ---
# Platform tinggi tempat meletakkan tombol
for x in range(3, 6):
    room_basic[10][x] = PLATFORM_IRON

# Tombol 2 untuk membuka pintu di lantai (DOOR2)
room_basic[9][4] = BUTTON2

# Dekorasi mesin di sisi kanan
for y in range(5, CHUNK_SIZE - 1):
    room_basic[y][12] = WALL_METAL
    room_basic[y][13] = WALL_METAL

PREFABS["room_basic"] = room_basic


# =========================================================
# 3. ROOM UNDERGROUND (1, 1) - "Bawah Tanah"
# Ruangan yang berada tepat di bawah room_basic.
# =========================================================
room_underground = empty_chunk()

# Lantai bawah tanah
for x in range(CHUNK_SIZE):
    room_underground[CHUNK_SIZE - 1][x] = FLOOR_STRIPE
    # Tidak ada atap agar player bisa jatuh dari atas (room_basic)

# Tambahkan tangga agar player bisa naik kembali ke pintu tadi
for y in range(0, CHUNK_SIZE - 1):
    room_underground[y][7] = LADDER

# Dinding pembatas kiri dan kanan
for y in range(0, CHUNK_SIZE):
    room_underground[y][0] = WALL_METAL
    room_underground[y][CHUNK_SIZE - 1] = WALL_METAL

PREFABS["room_underground"] = room_underground


# Tambahkan ini di akhir file prefabs.py
PREFABS["empty"] = [[EMPTY for _ in range(CHUNK_SIZE)] for _ in range(CHUNK_SIZE)]