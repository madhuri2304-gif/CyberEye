
import pygame
import time

from config import *
from dashboard import draw_dashboard
from system_monitor import get_system_stats


def main():

    pygame.init()

    # Create a resizable window
    screen = pygame.display.set_mode(
        (WIDTH, HEIGHT),
        pygame.RESIZABLE
    )

    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    start_time = time.time()

    frame = 0
    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # Handle window resizing
            if event.type == pygame.VIDEORESIZE:

                screen = pygame.display.set_mode(
                    event.size,
                    pygame.RESIZABLE
                )

            # Press ESC to close
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

        # Calculate monitoring uptime
        elapsed = int(time.time() - start_time)

        hours = elapsed // 3600
        minutes = (elapsed % 3600) // 60
        seconds = elapsed % 60

        uptime = f"{hours:02}:{minutes:02}:{seconds:02}"
        stats = get_system_stats()

        # Draw dashboard
        draw_dashboard(screen, frame, uptime,stats)

        pygame.display.flip()

        frame += 1

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
