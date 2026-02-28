"""
Main game loop for 2D terrain generation
Optimized with proper caching
"""
import pygame
import math
from config import (
    WIDTH, HEIGHT, TILE_SIZE, CHUNK_SIZE,
    CAMERA_SPEED, ZOOM_MIN, ZOOM_MAX, ZOOM_INCREMENT,
    SCALE, OCTAVES, LACUNARITY, PERSISTENCE
)
from chunk_generator import generate_chunk_with_colors
from settings import settings_menu


class TerrainRenderer:
    """Handles terrain rendering and chunk management with optimized caching"""
    
    def __init__(self):
        self.chunk_cache = {}  # Stores (heights, colors) tuples
        self.scale = SCALE
        self.octaves = OCTAVES
        self.lacunarity = LACUNARITY
        self.persistence = PERSISTENCE
    
    def get_chunk(self, chunk_x, chunk_y):
        """Get or generate a chunk with colors (cached)"""
        cache_key = (chunk_x, chunk_y, self.scale, self.octaves, self.lacunarity, self.persistence)
        
        if cache_key not in self.chunk_cache:
            # Generate both height and colors at once (optimized)
            chunk_data, chunk_colors = generate_chunk_with_colors(
                TILE_SIZE, CHUNK_SIZE, chunk_x, chunk_y,
                self.scale, self.octaves, self.lacunarity, self.persistence
            )
            self.chunk_cache[cache_key] = (chunk_data, chunk_colors)
        
        return self.chunk_cache[cache_key]
    
    def clear_cache(self):
        """Clear the chunk cache"""
        self.chunk_cache.clear()
    
    def update_params(self, scale, octaves, lacunarity, persistence):
        """Update generation parameters"""
        self.scale = scale
        self.octaves = octaves
        self.lacunarity = lacunarity
        self.persistence = persistence
    
    def draw_world(self, surface, camera_x, camera_y, zoom):
        """Draw the world to the surface (optimized)"""
        tile_render_size = max(1, int(TILE_SIZE * zoom))
        chunk_pixel_size = CHUNK_SIZE * TILE_SIZE

        # Calculate visible chunk range
        start_chunk_x = math.floor(camera_x / chunk_pixel_size)
        start_chunk_y = math.floor(camera_y / chunk_pixel_size)
        end_chunk_x = math.floor((camera_x + WIDTH / zoom) / chunk_pixel_size) + 1
        end_chunk_y = math.floor((camera_y + HEIGHT / zoom) / chunk_pixel_size) + 1

        # Pre-calculate screen bounds for clipping
        min_screen_x = -tile_render_size
        max_screen_x = WIDTH + tile_render_size
        min_screen_y = -tile_render_size
        max_screen_y = HEIGHT + tile_render_size

        # Render chunks
        for cy in range(start_chunk_y, end_chunk_y):
            for cx in range(start_chunk_x, end_chunk_x):
                chunk_heights, chunk_colors = self.get_chunk(cx, cy)

                for y in range(CHUNK_SIZE):
                    for x in range(CHUNK_SIZE):
                        world_x = (cx * CHUNK_SIZE + x) * TILE_SIZE
                        world_y = (cy * CHUNK_SIZE + y) * TILE_SIZE

                        screen_x = int((world_x - camera_x) * zoom)
                        screen_y = int((world_y - camera_y) * zoom)

                        # Only draw if on screen (optimized bounds check)
                        if min_screen_x <= screen_x <= max_screen_x and min_screen_y <= screen_y <= max_screen_y:
                            color = chunk_colors[y][x]
                            pygame.draw.rect(
                                surface,
                                color,
                                (screen_x, screen_y, tile_render_size, tile_render_size)
                            )


def main():
    """Main game loop"""
    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("2D Terrain Generator - Advanced Biomes")
    clock = pygame.time.Clock()

    # Initialize camera
    camera_x = 0.0
    camera_y = 0.0
    zoom = 1.0

    # Initialize terrain renderer
    renderer = TerrainRenderer()

    # Main game loop
    running = True
    while running:
        dt = clock.tick(60)
        delta_time = dt / 1000.0  # Convert to seconds

        # Handle input
        keys = pygame.key.get_pressed()
        speed = CAMERA_SPEED * (1.0 / zoom) * delta_time

        if keys[pygame.K_a]:
            camera_x -= speed
        if keys[pygame.K_d]:
            camera_x += speed
        if keys[pygame.K_w]:
            camera_y -= speed
        if keys[pygame.K_s]:
            camera_y += speed

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    result = settings_menu(
                        WIDTH, screen, clock,
                        renderer.scale, renderer.octaves,
                        renderer.lacunarity, renderer.persistence
                    )

                    if result:
                        scale, octaves, lacunarity, persistence = result
                        renderer.update_params(scale, octaves, lacunarity, persistence)
                        renderer.clear_cache()  # Force regeneration

            if event.type == pygame.MOUSEWHEEL:
                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Convert mouse position to world position BEFORE zoom
                world_x_before = camera_x + mouse_x / zoom
                world_y_before = camera_y + mouse_y / zoom

                # Change zoom
                zoom += event.y * ZOOM_INCREMENT
                zoom = max(ZOOM_MIN, min(ZOOM_MAX, zoom))

                # Adjust camera so mouse stays over same world point
                camera_x = world_x_before - mouse_x / zoom
                camera_y = world_y_before - mouse_y / zoom

        # Render
        screen.fill((0, 60, 50))  # Background color
        renderer.draw_world(screen, camera_x, camera_y, zoom)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
