from src.settings.configurations import BOARDS

class WorldMap:
    def __init__(self, layers, width, height):
        self.world_map = [
            [[
                0 for _ in range(width)
            ]
            for _ in range(height)
            ]
            for _ in range(layers)
        ]
        print(self.world_map)

if __name__ == "__main__":
    map = WorldMap(*BOARDS["medium"])