"""
Configuration file for terrain generation settings
"""

# Display settings
WIDTH = 800
HEIGHT = 600
TILE_SIZE = 20
CHUNK_SIZE = 32  # tiles per chunk (32x32)

# Camera settings
CAMERA_SPEED = 500
ZOOM_MIN = 0.3
ZOOM_MAX = 3.0
ZOOM_INCREMENT = 0.1

# Terrain generation settings
SCALE = 600.0  # Scale for height noise (larger = smoother, smaller = more detail)
OCTAVES = 6  # Reduced for smoother terrain
LACUNARITY = 2.0
PERSISTENCE = 0.4  # Reduced for smoother, less grainy noise

# Biome thresholds (easy to control)
# Define height ranges for each biome (0.0 to 1.0)
# Biomes are checked in order, so put more specific ones first
BIOME_THRESHOLDS = {
    "ocean": (0.0, 0.48),      # Ocean: height 0.0 to 0.40
    "beach": (0.48, 0.51),     # Beach: height 0.40 to 0.45 (smooth transition from ocean)
    "plains": (0.51, 0.60),    # Plains: height 0.45 to 0.60 (expanded - hills appear less)
    "hills": (0.60, 0.70),     # Hills: height 0.60 to 0.65 (reduced range - less frequent)
    "mountains": (0.70, 1.0),  # Mountains: height 0.65 to 1.0
}
# To add a new biome, add a new entry above with (min_height, max_height)

# Biome blending control
BIOME_BLEND_WIDTH = 0.02  # How much blending between biomes (0.0 = no blend, 0.05 = more blend)
# Smaller values = sharper transitions, larger values = smoother transitions

BIOME_MIN_WIDTH_FOR_BLEND = 1  # Minimum biome width to allow blending (narrow biomes stay pure)
# Biomes narrower than this will use pure color without blending
# Prevents narrow biomes (like beach) from being washed out by blending
