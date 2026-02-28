"""
Settings menu for terrain generation parameters
"""
import pygame
import math


def settings_menu(width, screen, clock,
                  scale, octaves,
                  lacunarity, persistence):
    """
    Display settings menu and return updated values
    Returns None if cancelled, tuple of (scale, octaves, lacunarity, persistence) if saved
    """
    font = pygame.font.SysFont(None, 36)
    small_font = pygame.font.SysFont(None, 28)

    sliders = [
        {"name": "Scale", "value": scale, "min": 50, "max": 500, "step": 10},
        {"name": "Octaves", "value": octaves, "min": 1, "max": 8, "step": 1},
        {"name": "Lacunarity", "value": lacunarity, "min": 1.0, "max": 4.0, "step": 0.1},
        {"name": "Persistence", "value": persistence, "min": 0.1, "max": 1.0, "step": 0.05},
    ]

    active_slider = None
    running = True

    while running:
        dt = clock.tick(60)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return None  # cancel

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos

                # Check sliders
                for i, slider in enumerate(sliders):
                    rect = pygame.Rect(250, 180 + i * 90, 300, 6)
                    if rect.collidepoint(mx, my):
                        active_slider = i

                # Check save button
                save_rect = pygame.Rect(350, 180 + 4 * 90, 100, 40)
                if save_rect.collidepoint(mx, my):
                    return (
                        sliders[0]["value"],
                        int(sliders[1]["value"]),
                        sliders[2]["value"],
                        sliders[3]["value"],
                    )

            if event.type == pygame.MOUSEBUTTONUP:
                active_slider = None

            if event.type == pygame.MOUSEMOTION and active_slider is not None:
                mx, _ = event.pos
                slider = sliders[active_slider]

                percent = (mx - 250) / 300
                percent = max(0, min(1, percent))

                slider["value"] = slider["min"] + percent * (slider["max"] - slider["min"])
                
                # Round to step
                if "step" in slider:
                    slider["value"] = round(slider["value"] / slider["step"]) * slider["step"]

        # Draw UI
        screen.fill((25, 25, 25))

        title = font.render("Settings", True, (255, 255, 255))
        screen.blit(title, (width // 2 - title.get_width() // 2, 100))

        for i, slider in enumerate(sliders):

            y = 180 + i * 90

            # Label
            value_display = slider["value"]
            if isinstance(value_display, float):
                value_display = round(value_display, 2)
            else:
                value_display = int(value_display)
                
            label = small_font.render(
                f"{slider['name']}: {value_display}",
                True,
                (200, 200, 200)
            )
            screen.blit(label, (250, y - 40))

            # Slider bar
            bar_rect = pygame.Rect(250, y, 300, 6)
            pygame.draw.rect(screen, (100, 100, 100), bar_rect)

            # Knob
            percent = (slider["value"] - slider["min"]) / (slider["max"] - slider["min"])
            knob_x = 250 + percent * 300
            pygame.draw.circle(screen, (200, 200, 200), (int(knob_x), y + 3), 10)

        # Save button
        save_rect = pygame.Rect(350, 180 + 4 * 90, 100, 40)
        pygame.draw.rect(screen, (100, 200, 100), save_rect)

        save_text = small_font.render("Save", True, (0, 0, 0))
        screen.blit(
            save_text,
            (save_rect.x + save_rect.width // 2 - save_text.get_width() // 2,
             save_rect.y + 8)
        )

        pygame.display.flip()
