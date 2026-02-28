# 2D Terrain Generator

An advanced 2D terrain generation system with multiple biomes, smooth transitions, and configurable noise parameters.

## Features

- **Advanced Biome System**: 18+ different biomes including:
  - Water biomes (Deep Ocean, Ocean, Shallow Water)
  - Cold biomes (Tundra, Snow, Ice)
  - Temperate biomes (Grassland, Forest, Dense Forest)
  - Warm biomes (Savanna, Desert, Badlands, Jungle)
  - Mountain biomes (Rocky Hills, Mountain, Peak)
  - Special biomes (Swamp, Marsh)

- **Smooth Terrain Generation**: 
  - Improved Perlin noise with better interpolation
  - Multi-octave fractal noise
  - Smooth biome transitions

- **Temperature & Moisture System**:
  - Independent noise layers for temperature and moisture
  - Realistic biome distribution based on climate

- **Chunk-Based Rendering**:
  - Efficient chunk caching
  - Only renders visible chunks
  - Smooth camera movement and zoom

## Project Structure

```
2D/
├── src/
│   ├── main.py              # Main game loop
│   ├── config.py            # Configuration settings
│   ├── noise.py             # Perlin noise implementation
│   ├── biomes.py            # Biome system
│   ├── chunk_generator.py   # Chunk generation logic
│   └── settings.py          # Settings menu
└── README.md
```

## Controls

- **WASD**: Move camera
- **Mouse Wheel**: Zoom in/out
- **ESC**: Open settings menu

## Requirements

- Python 3.6+
- pygame

## Installation

```bash
pip install pygame
```

## Running

```bash
python src/main.py
```

## Configuration

Edit `src/config.py` to adjust:
- Display settings (resolution, tile size, chunk size)
- Camera settings (speed, zoom limits)
- Terrain generation parameters (scale, octaves, lacunarity, persistence)
- Biome generation parameters (temperature/moisture scales)
- Biome transition smoothness
