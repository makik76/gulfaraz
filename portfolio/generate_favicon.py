"""
Generate a professional favicon for the AutoCAD portfolio.
Creates a modern, sleek favicon with gradient colors and geometric design.
"""
import struct
import zlib
import math
import os

def create_png(width, height, pixels):
    """Create a PNG file from raw RGBA pixel data."""
    def make_chunk(chunk_type, data):
        chunk = chunk_type + data
        return struct.pack('>I', len(data)) + chunk + struct.pack('>I', zlib.crc32(chunk) & 0xffffffff)
    
    # PNG signature
    signature = b'\x89PNG\r\n\x1a\n'
    
    # IHDR chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)  # 8-bit RGBA
    ihdr = make_chunk(b'IHDR', ihdr_data)
    
    # IDAT chunk - pixel data
    raw_data = b''
    for y in range(height):
        raw_data += b'\x00'  # filter byte (none)
        for x in range(width):
            idx = (y * width + x) * 4
            raw_data += bytes(pixels[idx:idx+4])
    
    compressed = zlib.compress(raw_data, 9)
    idat = make_chunk(b'IDAT', compressed)
    
    # IEND chunk
    iend = make_chunk(b'IEND', b'')
    
    return signature + ihdr + idat + iend


def lerp_color(c1, c2, t):
    """Linear interpolation between two colors."""
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(len(c1)))


def draw_favicon(size=256):
    """Generate favicon pixel data."""
    pixels = [0] * (size * size * 4)
    
    # Colors
    bg_dark = (15, 15, 35)        # Deep navy
    accent_blue = (0, 180, 255)    # Electric blue
    accent_purple = (124, 58, 237) # Vibrant purple
    accent_cyan = (0, 212, 255)    # Cyan glow
    white = (255, 255, 255)
    
    center = size / 2
    corner_radius = size * 0.18
    
    def in_rounded_rect(x, y, x1, y1, x2, y2, r):
        """Check if point is inside a rounded rectangle."""
        if x < x1 or x > x2 or y < y1 or y > y2:
            return False, 0
        
        # Check corners
        corners = [(x1 + r, y1 + r), (x2 - r, y1 + r), (x1 + r, y2 - r), (x2 - r, y2 - r)]
        for cx, cy in corners:
            if (x < x1 + r or x > x2 - r) and (y < y1 + r or y > y2 - r):
                dx = x - cx
                dy = y - cy
                if (x - cx) * (x - corners[0][0] if cx == corners[0][0] else -1) > 0 or True:
                    dist = math.sqrt(dx*dx + dy*dy)
                    if dist > r:
                        return False, 0
                    elif dist > r - 1.5:
                        return True, max(0, (r - dist) / 1.5)
        return True, 1.0
    
    def is_in_rounded_square(px, py, margin, radius):
        """Simple rounded square check with anti-aliasing."""
        x1, y1 = margin, margin
        x2, y2 = size - margin, size - margin
        
        if px < x1 or px > x2 or py < y1 or py > y2:
            return 0.0
        
        r = radius
        # Check each corner
        for cx, cy in [(x1+r, y1+r), (x2-r, y1+r), (x1+r, y2-r), (x2-r, y2-r)]:
            in_corner_region = False
            if cx == x1+r and cy == y1+r and px < x1+r and py < y1+r:
                in_corner_region = True
            elif cx == x2-r and cy == y1+r and px > x2-r and py < y1+r:
                in_corner_region = True
            elif cx == x1+r and cy == y2-r and px < x1+r and py > y2-r:
                in_corner_region = True
            elif cx == x2-r and cy == y2-r and px > x2-r and py > y2-r:
                in_corner_region = True
            
            if in_corner_region:
                dist = math.sqrt((px-cx)**2 + (py-cy)**2)
                if dist > r:
                    return 0.0
                elif dist > r - 1.5:
                    return (r - dist) / 1.5
        
        return 1.0
    
    for y in range(size):
        for x in range(size):
            idx = (y * size + x) * 4
            
            # Rounded square background
            alpha = is_in_rounded_square(x, y, 4, corner_radius)
            
            if alpha <= 0:
                pixels[idx:idx+4] = [0, 0, 0, 0]
                continue
            
            # Gradient background (diagonal)
            t = (x + y) / (2 * size)
            bg = lerp_color(bg_dark, (20, 15, 50), t)
            
            r, g, b = bg
            
            # --- Draw the "F" letter with geometric/technical style ---
            
            # Normalized coordinates
            nx = x / size
            ny = y / size
            
            # Letter "F" dimensions
            f_left = 0.28
            f_right = 0.75
            f_top = 0.18
            f_bottom = 0.82
            stroke = 0.095  # stroke width
            
            in_letter = False
            letter_t = 0.0  # for gradient on the letter
            
            # Vertical bar of F
            if f_left <= nx <= f_left + stroke and f_top <= ny <= f_bottom:
                in_letter = True
                letter_t = (ny - f_top) / (f_bottom - f_top)
            
            # Top horizontal bar of F
            if f_left <= nx <= f_right and f_top <= ny <= f_top + stroke:
                in_letter = True
                letter_t = (nx - f_left) / (f_right - f_left) * 0.3
            
            # Middle horizontal bar of F
            mid_y = 0.46
            mid_right = 0.65
            if f_left <= nx <= mid_right and mid_y <= ny <= mid_y + stroke * 0.85:
                in_letter = True
                letter_t = 0.4 + (nx - f_left) / (mid_right - f_left) * 0.3
            
            if in_letter:
                # Gradient on the letter: blue to purple
                letter_color = lerp_color(accent_cyan, accent_purple, letter_t)
                r, g, b = letter_color
                
                # Add subtle inner glow
                dist_to_edge_v = min(abs(nx - f_left), abs(nx - (f_left + stroke))) / stroke
                glow = max(0, 1 - dist_to_edge_v * 2) * 0.3
                r = min(255, int(r + glow * 80))
                g = min(255, int(g + glow * 80))
                b = min(255, int(b + glow * 80))
            
            # --- Decorative elements ---
            
            # Small compass/crosshair element at bottom right
            cx_pos, cy_pos = 0.68, 0.72
            dist_to_cross = math.sqrt((nx - cx_pos)**2 + (ny - cy_pos)**2)
            
            # Outer ring
            ring_r = 0.08
            ring_width = 0.008
            if abs(dist_to_cross - ring_r) < ring_width:
                ring_alpha = 1.0 - abs(dist_to_cross - ring_r) / ring_width
                ring_color = lerp_color(accent_blue, accent_cyan, 0.5)
                r = int(r * (1 - ring_alpha * 0.7) + ring_color[0] * ring_alpha * 0.7)
                g = int(g * (1 - ring_alpha * 0.7) + ring_color[1] * ring_alpha * 0.7)
                b = int(b * (1 - ring_alpha * 0.7) + ring_color[2] * ring_alpha * 0.7)
            
            # Crosshair lines
            cross_len = 0.1
            cross_width = 0.005
            if (abs(nx - cx_pos) < cross_width and abs(ny - cy_pos) < cross_len) or \
               (abs(ny - cy_pos) < cross_width and abs(nx - cx_pos) < cross_len):
                if dist_to_cross > 0.03:  # Gap in center
                    cross_alpha = 0.5
                    r = int(r * (1 - cross_alpha) + accent_cyan[0] * cross_alpha)
                    g = int(g * (1 - cross_alpha) + accent_cyan[1] * cross_alpha)
                    b = int(b * (1 - cross_alpha) + accent_cyan[2] * cross_alpha)
            
            # Small dot at center of crosshair
            if dist_to_cross < 0.015:
                dot_alpha = 1.0 - dist_to_cross / 0.015
                r = int(r * (1 - dot_alpha) + 255 * dot_alpha)
                g = int(g * (1 - dot_alpha) + 255 * dot_alpha)
                b = int(b * (1 - dot_alpha) + 255 * dot_alpha)
            
            # Top-right small triangle/angle element
            tri_x, tri_y = 0.72, 0.22
            tri_size = 0.06
            line_w = 0.006
            # Angle bracket >
            if abs(nx - tri_x - (ny - tri_y + tri_size) * 0.5) < line_w and tri_y - tri_size <= ny <= tri_y:
                r, g, b = lerp_color(accent_blue, (255, 255, 255), 0.3)
            if abs(nx - tri_x - (tri_y + tri_size - ny) * 0.5) < line_w and tri_y <= ny <= tri_y + tri_size:
                r, g, b = lerp_color(accent_purple, (255, 255, 255), 0.3)
            
            # Subtle grid dots in background
            if not in_letter:
                grid_spacing = 0.06
                grid_x = (nx % grid_spacing) / grid_spacing
                grid_y = (ny % grid_spacing) / grid_spacing
                grid_dist = math.sqrt((grid_x - 0.5)**2 + (grid_y - 0.5)**2)
                if grid_dist < 0.08:
                    dot_a = (1.0 - grid_dist / 0.08) * 0.15
                    r = min(255, int(r + 40 * dot_a))
                    g = min(255, int(g + 50 * dot_a))
                    b = min(255, int(b + 70 * dot_a))
            
            # Subtle outer glow on the rounded square edge
            edge_glow = is_in_rounded_square(x, y, 4, corner_radius)
            inner_alpha = is_in_rounded_square(x, y, 8, corner_radius - 2)
            if edge_glow > 0 and inner_alpha < 1:
                glow_strength = (edge_glow - inner_alpha) * 0.4
                r = min(255, int(r + accent_blue[0] * glow_strength * 0.3))
                g = min(255, int(g + accent_blue[1] * glow_strength * 0.3))
                b = min(255, int(b + accent_blue[2] * glow_strength * 0.3))
            
            a = int(alpha * 255)
            pixels[idx:idx+4] = [min(255, max(0, r)), min(255, max(0, g)), min(255, max(0, b)), a]
    
    return pixels


def main():
    size = 256
    print("Generating favicon...")
    pixels = draw_favicon(size)
    
    print("Creating PNG file...")
    png_data = create_png(size, size, pixels)
    
    # Save to static/images/
    output_dir = os.path.join(os.path.dirname(__file__), 'static', 'images')
    os.makedirs(output_dir, exist_ok=True)
    
    favicon_path = os.path.join(output_dir, 'favicon.png')
    with open(favicon_path, 'wb') as f:
        f.write(png_data)
    
    print(f"Favicon saved to: {favicon_path}")
    print(f"   Size: {len(png_data):,} bytes ({size}x{size} pixels)")
    
    # Also save as logo.png so the nav logo matches
    logo_path = os.path.join(output_dir, 'logo.png')
    with open(logo_path, 'wb') as f:
        f.write(png_data)
    
    print(f"Logo saved to: {logo_path}")


if __name__ == '__main__':
    main()
