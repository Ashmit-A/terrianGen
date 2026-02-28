"""
Chunk generation with simple biome system
Optimized with caching
"""
from noise import fractal_noise
from biomes import get_biome_color
from config import SCALE, OCTAVES, LACUNARITY, PERSISTENCE


def generate_chunk(tile_size, chunk_size, chunk_x, chunk_y, 
                   scale=None, octaves=None, lacunarity=None, persistence=None):
    """
    Generate a chunk with height data
    
    Args:
        tile_size: Size of each tile in pixels
        chunk_size: Number of tiles per chunk
        chunk_x, chunk_y: Chunk coordinates
        scale, octaves, lacunarity, persistence: Noise parameters (uses config defaults if None)
    
    Returns:
        List of lists containing height values [0, 1]
    """
    if scale is None:
        scale = SCALE
    if octaves is None:
        octaves = OCTAVES
    if lacunarity is None:
        lacunarity = LACUNARITY
    if persistence is None:
        persistence = PERSISTENCE
    
    chunk = []
    
    for y in range(chunk_size):
        row = []
        for x in range(chunk_size):
            world_x = (chunk_x * chunk_size + x) * tile_size
            world_y = (chunk_y * chunk_size + y) * tile_size
            
            # Generate height using fractal noise (optimized - no smooth_noise)
            h = fractal_noise(world_x, world_y, scale, octaves, lacunarity, persistence)
            
            # Normalize to [0, 1]
            h = (h + 1) / 2
            
            row.append(h)
        
        chunk.append(row)
    
    return chunk


def smooth_height_map(chunk, chunk_size):
    """
    Apply a simple smoothing filter to reduce graininess
    Uses a 3x3 box filter for gentle smoothing
    """
    smoothed = []
    for y in range(chunk_size):
        row = []
        for x in range(chunk_size):
            total = 0.0
            count = 0
            
            # Sample 3x3 neighborhood
            for dy in range(-1, 2):
                for dx in range(-1, 2):
                    ny = y + dy
                    nx = x + dx
                    if 0 <= ny < chunk_size and 0 <= nx < chunk_size:
                        total += chunk[ny][nx]
                        count += 1
            
            row.append(total / count if count > 0 else chunk[y][x])
        smoothed.append(row)
    
    return smoothed


def generate_chunk_with_colors(tile_size, chunk_size, chunk_x, chunk_y,
                                scale=None, octaves=None, lacunarity=None, persistence=None):
    """
    Generate a chunk with both height and color data (optimized - generates both at once)
    Includes smoothing for less grainy terrain
    
    Returns:
        (chunk_heights, chunk_colors) tuple
    """
    if scale is None:
        scale = SCALE
    if octaves is None:
        octaves = OCTAVES
    if lacunarity is None:
        lacunarity = LACUNARITY
    if persistence is None:
        persistence = PERSISTENCE
    
    chunk = []
    
    # First pass: generate raw height data
    for y in range(chunk_size):
        height_row = []
        for x in range(chunk_size):
            world_x = (chunk_x * chunk_size + x) * tile_size
            world_y = (chunk_y * chunk_size + y) * tile_size
            
            # Generate height
            h = fractal_noise(world_x, world_y, scale, octaves, lacunarity, persistence)
            h = (h + 1) / 2  # Normalize to [0, 1]
            height_row.append(h)
        
        chunk.append(height_row)
    
    # Apply smoothing to reduce graininess
    chunk = smooth_height_map(chunk, chunk_size)
    
    # Second pass: generate colors using smoothed heights (simple height-based)
    colors = []
    for y in range(chunk_size):
        color_row = []
        for x in range(chunk_size):
            h = chunk[y][x]
            
            # Generate color using simple height-based biome system
            color = get_biome_color(h)
            color_row.append(color)
        
        colors.append(color_row)
    
    return chunk, colors
