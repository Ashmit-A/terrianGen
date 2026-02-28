"""
Improved Perlin noise implementation with better smoothing
"""
import random
import math

# Initialize permutation table
perm = list(range(256))
random.shuffle(perm)
perm += perm


def fade(t):
    """Smooth interpolation function (6t^5 - 15t^4 + 10t^3)"""
    return t * t * t * (t * (t * 6 - 15) + 10)


def lerp(a, b, t):
    """Linear interpolation"""
    return a + t * (b - a)


def grad(hash, x, y):
    """Gradient function for Perlin noise"""
    h = hash & 3
    u = x if h < 2 else y
    v = y if h < 2 else x
    return (u if (h & 1) == 0 else -u) + (v if (h & 2) == 0 else -v)


def perlin(x, y):
    """2D Perlin noise function"""
    xi0 = int(math.floor(x)) & 255
    yi0 = int(math.floor(y)) & 255

    xf = x - math.floor(x)
    yf = y - math.floor(y)

    u = fade(xf)
    v = fade(yf)

    aa = perm[perm[xi0] + yi0]
    ab = perm[perm[xi0] + yi0 + 1]
    ba = perm[perm[(xi0 + 1) & 255] + yi0]
    bb = perm[perm[(xi0 + 1) & 255] + yi0 + 1]

    x1 = lerp(grad(aa, xf, yf),
              grad(ba, xf - 1, yf), u)

    x2 = lerp(grad(ab, xf, yf - 1),
              grad(bb, xf - 1, yf - 1), u)

    return lerp(x1, x2, v)


def fractal_noise(x, y, scale, octaves, lacunarity, persistence):
    """
    Multi-octave fractal noise with improved normalization
    """
    total = 0.0
    frequency = 1.0
    amplitude = 1.0
    max_value = 0.0

    for _ in range(octaves):
        total += perlin(x * frequency / scale, y * frequency / scale) * amplitude
        max_value += amplitude
        amplitude *= persistence
        frequency *= lacunarity

    # Normalize to [-1, 1] range
    if max_value > 0:
        return total / max_value
    return 0.0


def smooth_noise(x, y, scale, octaves, lacunarity, persistence):
    """
    Smoothed noise with additional interpolation for smoother transitions
    """
    # Get base noise
    noise = fractal_noise(x, y, scale, octaves, lacunarity, persistence)
    
    # Apply smoothing by sampling nearby points and averaging
    smoothing_samples = 4
    total = noise
    weight = 1.0
    
    for i in range(1, smoothing_samples + 1):
        offset = 0.5 * i / scale
        total += fractal_noise(x + offset, y, scale, octaves, lacunarity, persistence)
        total += fractal_noise(x - offset, y, scale, octaves, lacunarity, persistence)
        total += fractal_noise(x, y + offset, scale, octaves, lacunarity, persistence)
        total += fractal_noise(x, y - offset, scale, octaves, lacunarity, persistence)
        weight += 4
    
    return total / weight
