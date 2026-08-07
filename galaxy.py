import math
import random
import pygame

# --- Initialize Pygame ---
pygame.init()
WIDTH, HEIGHT = 960, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Galaxy - High Particle Noise on Zoom")
clock = pygame.time.Clock()
font = pygame.font.SysFont("monospace", 13)

# --- Video Galaxy Parameters (High Particle Count + 3D Scatter Noise) ---
NUM_PARTICLES = 32000
RADIUS = 340
BRANCHES = 3
SPIN = 1.45

# Video Colors: Amber Core -> Coral Mid -> Deep Magenta Outer Dust
COLOR_INSIDE = (255, 195, 110)
COLOR_MID    = (235, 80, 70)
COLOR_OUTSIDE = (160, 40, 95)

# --- Generate Galaxy Particles with Dual-Layer Noise ---
particles = []

for i in range(NUM_PARTICLES):
    r = (random.random() ** 1.15) * RADIUS
    
    branch_angle = ((i % BRANCHES) / BRANCHES) * math.pi * 2
    spin_angle = (r / RADIUS) * SPIN * math.pi * 2
    base_angle = branch_angle + spin_angle

    # 80% Arm particles, 20% Ambient scattered noise particles (matching the video frame)
    if random.random() < 0.8:
        # Tight arm spine scatter
        power = 3.8
        rand_mult = 0.22
    else:
        # Wide volumetric 3D noise cloud scatter
        power = 1.8
        rand_mult = 0.75

    # 3D Positional Noise Math
    rx = (random.random() ** power) * (1 if random.random() < 0.5 else -1) * (rand_mult * r)
    ry = (random.random() ** power) * (1 if random.random() < 0.5 else -1) * (rand_mult * r * 0.6)
    rz = (random.random() ** power) * (1 if random.random() < 0.5 else -1) * (rand_mult * r)

    x = math.cos(base_angle) * r + rx
    y = ry
    z = math.sin(base_angle) * r + rz

    # Color interpolation based on radius distance
    t = min(1.0, max(0.0, r / RADIUS))
    if t < 0.45:
        f = t / 0.45
        c = (
            int(COLOR_INSIDE[0] * (1 - f) + COLOR_MID[0] * f),
            int(COLOR_INSIDE[1] * (1 - f) + COLOR_MID[1] * f),
            int(COLOR_INSIDE[2] * (1 - f) + COLOR_MID[2] * f)
        )
    else:
        f = (t - 0.45) / 0.55
        c = (
            int(COLOR_MID[0] * (1 - f) + COLOR_OUTSIDE[0] * f),
            int(COLOR_MID[1] * (1 - f) + COLOR_OUTSIDE[1] * f),
            int(COLOR_MID[2] * (1 - f) + COLOR_OUTSIDE[2] * f)
        )

    particles.append({'x': x, 'y': y, 'z': z, 'color': c})

# Surface for translucent particle rendering
particle_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

# --- Camera States ---
camera_z = 640.0
target_camera_z = 640.0

angle_y = 0.0
PITCH = math.radians(35)
ROTATION_SPEED = 0.007

is_dragging_orbit = False
is_dragging_zoom = False
last_mouse_pos = (0, 0)

running = True
while running:
    screen.fill((2, 2, 6))  # Deep space background
    particle_surface.fill((0, 0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:    # Left Click: Orbit Rotation
                is_dragging_orbit = True
                last_mouse_pos = event.pos
            elif event.button == 3:  # Right Click Drag UP/DOWN: Extreme Zoom
                is_dragging_zoom = True
                last_mouse_pos = event.pos
            elif event.button == 4:  # Scroll Up -> Zoom Fly-In
                target_camera_z -= 45.0
            elif event.button == 5:  # Scroll Down -> Zoom Fly-Out
                target_camera_z += 45.0

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                is_dragging_orbit = False
            elif event.button == 3:
                is_dragging_zoom = False

        elif event.type == pygame.MOUSEMOTION:
            dx = event.pos[0] - last_mouse_pos[0]
            dy = event.pos[1] - last_mouse_pos[1]
            last_mouse_pos = event.pos

            if is_dragging_orbit:
                angle_y += dx * 0.005
                PITCH += dy * 0.005
                PITCH = max(math.radians(-85), min(math.radians(85), PITCH))

            elif is_dragging_zoom:
                target_camera_z += dy * 2.5

    # Clamp camera Z (allows flying directly through particle cloud down to 20px)
    target_camera_z = max(20.0, min(1400.0, target_camera_z))
    camera_z += (target_camera_z - camera_z) * 0.12  # Smooth camera lerp

    if not is_dragging_orbit:
        angle_y += ROTATION_SPEED

    cos_y, sin_y = math.cos(angle_y), math.sin(angle_y)
    cos_p, sin_p = math.cos(PITCH), math.sin(PITCH)

    rendered = []
    fov = 480.0

    # 3D Math Transformation
    for p in particles:
        # Spin Y
        x1 = p['x'] * cos_y - p['z'] * sin_y
        z1 = p['x'] * sin_y + p['z'] * cos_y
        y1 = p['y']

        # Pitch X (Tilt)
        y2 = y1 * cos_p - z1 * sin_p
        z2 = y1 * sin_p + z1 * cos_p
        x2 = x1

        # Real 3D Camera Translation
        z_depth = z2 + camera_z

        if z_depth < 10.0:
            continue

        scale = fov / z_depth

        px = int(WIDTH / 2 + x2 * scale)
        py = int(HEIGHT / 2 + y2 * scale)

        if -30 <= px < WIDTH + 30 and -30 <= py < HEIGHT + 30:
            rendered.append((z_depth, px, py, p['color'], scale))

    # Sort Back-to-Front
    rendered.sort(key=lambda item: item[0], reverse=True)

    # Render Dense 3D Noise Particles
    for z_depth, px, py, color, scale in rendered:
        star_radius = max(1, int(1.1 * scale))

        if star_radius <= 1:
            # Micro noise particle (creates the dense star-dust noise field on zoom)
            particle_surface.set_at((px, py), (*color, 210))
        else:
            # Main glowing star body
            pygame.draw.circle(particle_surface, (*color, 180), (px, py), star_radius)

            # Bright white pinpoint core for larger zoomed particles
            if star_radius >= 3:
                core_size = max(1, star_radius // 3)
                pygame.draw.circle(particle_surface, (255, 255, 255, 255), (px, py), core_size)

    # Additive Light Blending (creates glowing core + dense noisy arm dust)
    screen.blit(particle_surface, (0, 0), special_flags=pygame.BLEND_ADD)

    # UI Controls Info
    txt_dist = font.render(f"Camera Z-Distance: {camera_z:.1f}px", True, (240, 200, 110))
    txt_help = font.render("Controls: [Scroll / Right-Click Drag UP-DOWN] Zoom | [Left-Click Drag] Orbit", True, (150, 180, 220))
    screen.blit(txt_dist, (15, 15))
    screen.blit(txt_help, (15, 33))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()