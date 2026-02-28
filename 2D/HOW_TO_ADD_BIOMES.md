# How to Add Biomes

Adding biomes is now very simple! Just follow these two steps:

## Step 1: Add Biome Threshold in `src/config.py`

Add a new entry to the `BIOME_THRESHOLDS` dictionary:

```python
BIOME_THRESHOLDS = {
    "ocean": (0.0, 0.40),      # Height 0.0 to 0.40
    "plains": (0.40, 0.60),    # Height 0.40 to 0.60
    "desert": (0.50, 0.65),    # NEW: Height 0.50 to 0.65
    "mountains": (0.60, 1.0),  # Height 0.60 to 1.0
}
```

**Important:** 
- Heights range from 0.0 (lowest) to 1.0 (highest)
- Biome ranges should connect (max of one = min of next)
- Ranges can overlap slightly for blending

## Step 2: Add Biome Color in `src/biomes.py`

Add the color to the `BIOME_COLORS` dictionary:

```python
BIOME_COLORS = {
    "ocean": (20, 50, 120),        # Dark blue
    "plains": (60, 150, 100),      # Green
    "desert": (240, 220, 140),      # NEW: Sandy yellow
    "mountains": (120, 120, 120),   # Gray
}
```

**Color format:** RGB values from 0-255, e.g., `(R, G, B)`

## Example: Adding a Desert Biome

**In `config.py`:**
```python
BIOME_THRESHOLDS = {
    "ocean": (0.0, 0.40),
    "plains": (0.40, 0.55),
    "desert": (0.55, 0.70),    # Desert between plains and mountains
    "mountains": (0.70, 1.0),
}
```

**In `biomes.py`:**
```python
BIOME_COLORS = {
    "ocean": (20, 50, 120),
    "plains": (60, 150, 100),
    "desert": (240, 220, 140),  # Sandy yellow
    "mountains": (120, 120, 120),
}
```

That's it! The system automatically handles smooth transitions between biomes.

## Tips

- Use online color pickers to find RGB values
- Test different height ranges to see what looks good
- Adjust `TRANSITION_WIDTH` in `biomes.py` to change how smooth transitions are
- Mountains automatically blend from gray to white (special case)
