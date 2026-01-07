import pygame
import os

class TileSet:
    def __init__(self, folder):
        self.tiles = {}

        for i in range(1, 82):  # 1 sampai 81
            filename = f"IndustrialTile_{i:02}.png"
            path = os.path.join(folder, filename)

            if os.path.exists(path):
                img = pygame.image.load(path).convert_alpha()
                self.tiles[i] = img
            else:
                print("Tile tidak ditemukan:", path)

    def get(self, index):
        return self.tiles.get(index, None)
