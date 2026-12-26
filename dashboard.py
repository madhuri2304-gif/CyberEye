
import pygame
import math

from config import *


# TEXT FUNCTION
def draw_text(screen, text, x, y, size=15, color=WHITE):
    font = pygame.font.SysFont(FONT_NAME, size, bold=True)
    image = font.render(str(text), True, color)
    screen.blit(image, (x, y))


# PANEL FUNCTION
def draw_panel(screen, x, y, width, height, title):

    rect = pygame.Rect(x, y, width, height)

    pygame.draw.rect(
        screen, PANEL, rect, border_radius=10
    )

    pygame.draw.rect(
        screen, BORDER, rect, 1, border_radius=10
    )

    draw_text(screen, title, x + 15, y + 12, 18, CYAN)

    pygame.draw.line(
        screen, BORDER,
        (x + 12, y + 42),
        (x + width - 12, y + 42), 1
    )


# HEADER
def draw_header(screen):

    draw_text(screen, "CYBEREYE", 25, 20, 30, CYAN)

    draw_text(
        screen,
        "CYBERSECURITY MONITORING SYSTEM",
        230, 29, 14, GREY
    )

    pygame.draw.circle(screen, GREEN, (1120, 31), 6)

    draw_text(screen, "SYSTEM ONLINE", 1135, 22, 14, GREEN)


# CENTRAL SCANNING EYE

# AI SURVEILLANCE CYBER EYE
def draw_eye(screen, frame):

    width, height = screen.get_size()

    cx = width // 2
    cy = 245

    # Eye colours
    CYAN_EYE = (0, 245, 235)
    PURPLE_EYE = (165, 45, 255)
    LIGHT_PURPLE = (220, 145, 255)
    BLACK = (3, 5, 18)
    WHITE_EYE = (255, 255, 255)
    DARK_CYAN = (15, 85, 100)

    # 1. Background scanning rings
    for radius in (65, 78, 91, 104):

        pygame.draw.circle(
            screen, DARK_CYAN,
            (cx, cy), radius, 2
        )

    # 2. Rotating radar scanner
    angle = math.radians(frame * 2)

    ex = cx + math.cos(angle) * 105
    ey = cy + math.sin(angle) * 105

    pygame.draw.line(
        screen, CYAN_EYE,
        (cx, cy), (int(ex), int(ey)), 2
    )

    # 3. Upper and lower scanning arcs
    for radius in (75, 88, 101):

        rect = pygame.Rect(
            cx - radius, cy - radius,
            radius * 2, radius * 2
        )

        pygame.draw.arc(
            screen, CYAN_EYE,
            rect, math.radians(200),
            math.radians(340), 2
        )

        pygame.draw.arc(
            screen, DARK_CYAN,
            rect, math.radians(20),
            math.radians(160), 2
        )

    # 4. Almond-shaped eye outline
    eye_points = []

    for i in range(101):

        x = -135 + (270 * i / 100)
        curve = math.sqrt(max(0, 1 - (x / 135) ** 2))
        y = 58 * curve

        eye_points.append(
            (int(cx + x), int(cy - y))
        )

    for i in range(100, -1, -1):

        x = -135 + (270 * i / 100)
        curve = math.sqrt(max(0, 1 - (x / 135) ** 2))
        y = 58 * curve

        eye_points.append(
            (int(cx + x), int(cy + y))
        )

    pygame.draw.aalines(
        screen, CYAN_EYE, True, eye_points
    )

    # 5. Purple iris
    pygame.draw.circle(
        screen, PURPLE_EYE,
        (cx, cy), 43
    )

    pygame.draw.circle(
        screen, LIGHT_PURPLE,
        (cx, cy), 43, 2
    )

    # 6. Radial iris details
    for i in range(16):

        tick_angle = math.radians(i * 22.5)

        inner_radius = 31
        outer_radius = 38

        x1 = cx + math.cos(tick_angle) * inner_radius
        y1 = cy + math.sin(tick_angle) * inner_radius

        x2 = cx + math.cos(tick_angle) * outer_radius
        y2 = cy + math.sin(tick_angle) * outer_radius

        pygame.draw.line(
            screen, LIGHT_PURPLE,
            (int(x1), int(y1)),
            (int(x2), int(y2)), 2
        )

    # 7. Black central pupil
    pygame.draw.circle(
        screen, BLACK,
        (cx, cy), 24
    )

    # 8. White reflection
    pygame.draw.circle(
        screen, WHITE_EYE,
        (cx - 8, cy - 10), 5
    )

    # 9. Four scanning corner markers
    marker_offset = 165

    for direction in (-1, 1):

        marker_x = cx + direction * marker_offset

        pygame.draw.line(
            screen, CYAN_EYE,
            (marker_x, cy - 48),
            (marker_x, cy - 25), 3
        )

        pygame.draw.line(
            screen, CYAN_EYE,
            (marker_x, cy + 25),
            (marker_x, cy + 48), 3
        )

    # 10. Surveillance status
    draw_text(
        screen,
        "AI SURVEILLANCE ACTIVE",
        cx - 120, cy + 130, 15, CYAN_EYE
    )


# NETWORK STATISTICS
def draw_statistics(screen):

    draw_panel(
        screen, 25, 90, 310, 180,
        "NETWORK STATISTICS"
    )

    draw_text(screen, "PACKETS RECEIVED", 45, 150, 13, GREY)
    draw_text(screen, "12,450", 45, 175, 25, CYAN)

    draw_text(screen, "PACKETS SENT", 45, 215, 13, GREY)
    draw_text(screen, "8,320", 45, 238, 23, GREEN)


# SYSTEM MONITOR

# SYSTEM MONITOR — REAL DATA
def draw_system_monitor(screen, stats):

    draw_panel(
        screen, 1030, 90, 310, 180,
        "SYSTEM MONITOR"
    )

    cpu = stats["cpu"]
    ram = stats["ram"]
    ram_used = stats["ram_used"]
    ram_total = stats["ram_total"]

    # CPU
    draw_text(screen, "CPU USAGE", 1050, 155, 14, GREY)
    draw_text(screen, f"{cpu:.0f}%", 1260, 155, 18, GREEN)

    # CPU progress bar background
    pygame.draw.rect(
        screen, PANEL_LIGHT,
        (1050, 183, 255, 12), border_radius=5
    )

    # CPU progress bar (real usage)
    cpu_width = int(255 * cpu / 100)

    pygame.draw.rect(
        screen, GREEN,
        (1050, 183, cpu_width, 12), border_radius=5
    )

    # RAM
    draw_text(screen, "RAM USAGE", 1050, 215, 14, GREY)
    draw_text(screen, f"{ram:.0f}%", 1260, 215, 18, CYAN)

    # RAM details
    draw_text(
        screen,
        f"{ram_used:.1f} GB / {ram_total:.1f} GB",
        1050, 240, 12, WHITE
    )



# LIVE STATUS
def draw_live_status(screen):

    draw_panel(
        screen, 25, 295, 310, 160,
        "LIVE STATUS"
    )

    draw_text(screen, "Firewall", 45, 355, 15)
    draw_text(screen, "ACTIVE", 225, 355, 14, GREEN)

    draw_text(screen, "Network", 45, 390, 15)
    draw_text(screen, "CONNECTED", 205, 390, 14, GREEN)

    draw_text(screen, "Threat Level", 45, 425, 15)
    draw_text(screen, "LOW", 250, 425, 14, GREEN)


# SECURITY ALERTS
def draw_alerts(screen):

    draw_panel(
        screen, 1030, 295, 310, 160,
        "SECURITY ALERTS"
    )

    draw_text(
        screen, "No active threats detected",
        1050, 365, 14, GREEN
    )

    draw_text(
        screen, "System monitoring active",
        1050, 400, 13, GREY
    )


# NETWORK TRAFFIC TABLE
def draw_traffic(screen, frame):

    draw_panel(
        screen, 25, 480, 1315, 245,
        "LIVE NETWORK TRAFFIC"
    )

    draw_text(screen, "TIME", 50, 540, 13, CYAN)
    draw_text(screen, "SOURCE", 200, 540, 13, CYAN)
    draw_text(screen, "DESTINATION", 470, 540, 13, CYAN)
    draw_text(screen, "PROTOCOL", 790, 540, 13, CYAN)
    draw_text(screen, "STATUS", 1080, 540, 13, CYAN)

    traffic = [
        ("14:20:01", "192.168.1.10", "8.8.8.8", "DNS", "SAFE"),
        ("14:20:02", "192.168.1.12", "192.168.1.1", "TCP", "SAFE"),
        ("14:20:03", "192.168.1.15", "142.250.1.1", "HTTPS", "SAFE"),
        ("14:20:04", "192.168.1.10", "1.1.1.1", "UDP", "SAFE"),
    ]

    for i, row in enumerate(traffic):

        y = 575 + i * 32

        draw_text(screen, row[0], 50, y, 13, WHITE)
        draw_text(screen, row[1], 200, y, 13, WHITE)
        draw_text(screen, row[2], 470, y, 13, WHITE)
        draw_text(screen, row[3], 790, y, 13, CYAN)
        draw_text(screen, row[4], 1080, y, 13, GREEN)


# FOOTER
def draw_footer(screen, uptime):

    draw_text(
        screen,
        f"CYBEREYE | MONITORING TIME: {uptime}",
        25, 740, 12, GREY
    )

    draw_text(
        screen,
        "PHASE 1 - DASHBOARD DESIGN",
        1100, 740, 12, YELLOW
    )


# COMPLETE DASHBOARD
def draw_dashboard(screen, frame, uptime,stats):

    screen.fill(BACKGROUND)

    draw_header(screen)
    draw_statistics(screen)
    draw_system_monitor(screen, stats)
    draw_eye(screen, frame)
    draw_live_status(screen)
    draw_alerts(screen)
    draw_traffic(screen, frame)
    draw_footer(screen, uptime)
