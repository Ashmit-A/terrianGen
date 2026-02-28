"""
Simple biome system - easy to add new biomes
Biomes are defined by height ranges and colors
Controllable blending between biomes

HOW TO ADD A NEW BIOME:
1. In config.py, add a new entry to BIOME_THRESHOLDS:
   BIOME_THRESHOLDS = {
       "ocean": (0.0, 0.40),
       "plains": (0.40, 0.60),
       "desert": (0.50, 0.65),  # NEW: Add this line
       "mountains": (0.60, 1.0),
   }

2. In biomes.py, add the color to BIOME_COLORS:
   BIOME_COLORS = {
       "ocean": (20, 50, 120),
       "plains": (60, 150, 100),
       "desert": (240, 220, 140),  # NEW: Add this line
       "mountains": (120, 120, 120),
   }

3. Control blending in config.py:
   BIOME_BLEND_WIDTH = 0.02  # 0.0 = no blend, 0.05 = more blend

Make sure biome ranges don't overlap (they should connect: max of one = min of next).
"""
from config import BIOME_THRESHOLDS, BIOME_BLEND_WIDTH, BIOME_MIN_WIDTH_FOR_BLEND

# Define colors for each biome
# Format: biome_name: (R, G, B) color tuple
BIOME_COLORS = {
    "ocean": (20, 50, 120),        # Dark blue
    "beach": (220, 200, 150),      # Sandy beige/tan
    "plains": (60, 150, 100),      # Green
    "hills": (70, 130, 90),        # Brownish-gray-green (hilly terrain)
    "mountains": (120, 120, 120),  # Gray (will blend to white at higher heights)
}


def get_biome_color(height):
    """
    Get biome color based on height with controllable blending
    
    Args:
        height: Normalized height value [0, 1]
    
    Returns:
        RGB color tuple
    """
    # If no blending, use simple lookup
    if BIOME_BLEND_WIDTH <= 0.0:
        return get_biome_color_simple(height)
    
    # Find which biome this height belongs to
    current_biome = None
    biome_min = 0.0
    biome_max = 1.0
    
    for biome_name, (min_h, max_h) in BIOME_THRESHOLDS.items():
        if min_h <= height <= max_h:
            current_biome = biome_name
            biome_min = min_h
            biome_max = max_h
            break
    
    # Fallback if no biome found
    if current_biome is None:
        return (128, 128, 128)  # Gray fallback
    
    base_color = BIOME_COLORS.get(current_biome, (128, 128, 128))
    
    # Special handling for mountains (internal gradient from gray to white)
    if current_biome == "mountains":
        mountain_blend = (height - biome_min) / (biome_max - biome_min)
        mountain_blend = min(1.0, max(0.0, mountain_blend))
        # Blend from gray to white within mountains only
        r = int(base_color[0] + mountain_blend * 120)
        g = int(base_color[1] + mountain_blend * 120)
        b = int(base_color[2] + mountain_blend * 120)
        return (r, g, b)
    
    # Skip blending for narrow biomes (like beach) - they stay pure color
    biome_width = biome_max - biome_min
    if biome_width < BIOME_MIN_WIDTH_FOR_BLEND:
        return base_color
    
    # Check for blending at biome boundaries
    transition_start = biome_min + BIOME_BLEND_WIDTH
    transition_end = biome_max - BIOME_BLEND_WIDTH
    
    # Blend from previous biome (at start of range)
    if height < transition_start and biome_min > 0.0:
        # Find previous biome
        prev_biome = None
        for name, (min_h, max_h) in BIOME_THRESHOLDS.items():
            if abs(max_h - biome_min) < 0.001:  # Close enough (floating point)
                prev_biome = name
                break
        
        if prev_biome and prev_biome in BIOME_COLORS:
            prev_color = BIOME_COLORS[prev_biome]
            blend = (height - biome_min) / BIOME_BLEND_WIDTH
            blend = min(1.0, max(0.0, blend))
            r = int(prev_color[0] + blend * (base_color[0] - prev_color[0]))
            g = int(prev_color[1] + blend * (base_color[1] - prev_color[1]))
            b = int(prev_color[2] + blend * (base_color[2] - prev_color[2]))
            return (r, g, b)
    
    # Blend to next biome (at end of range)
    if height > transition_end and biome_max < 1.0:
        # Find next biome
        next_biome = None
        for name, (min_h, max_h) in BIOME_THRESHOLDS.items():
            if abs(min_h - biome_max) < 0.001:  # Close enough (floating point)
                next_biome = name
                break
        
        if next_biome and next_biome in BIOME_COLORS:
            next_color = BIOME_COLORS[next_biome]
            blend = (height - transition_end) / BIOME_BLEND_WIDTH
            blend = min(1.0, max(0.0, blend))
            r = int(base_color[0] + blend * (next_color[0] - base_color[0]))
            g = int(base_color[1] + blend * (next_color[1] - base_color[1]))
            b = int(base_color[2] + blend * (next_color[2] - base_color[2]))
            return (r, g, b)
    
    # Pure biome color (no transition)
    return base_color


def get_biome_color_simple(height):
    """Simple biome lookup without blending"""
    for biome_name, (min_h, max_h) in BIOME_THRESHOLDS.items():
        if min_h <= height <= max_h:
            base_color = BIOME_COLORS.get(biome_name, (128, 128, 128))
            
            # Special handling for mountains
            if biome_name == "mountains":
                biome_min, biome_max = min_h, max_h
                mountain_blend = (height - biome_min) / (biome_max - biome_min)
                mountain_blend = min(1.0, max(0.0, mountain_blend))
                r = int(base_color[0] + mountain_blend * 120)
                g = int(base_color[1] + mountain_blend * 120)
                b = int(base_color[2] + mountain_blend * 120)
                return (r, g, b)
            
            return base_color
    
    return (128, 128, 128)  # Gray fallback
