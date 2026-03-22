#!/usr/bin/env python3
import struct, zlib

def create_png(size):
    pixels = []
    cx, cy = size/2, size/2
    r = size * 0.4

    for y in range(size):
        row = []
        for x in range(size):
            dx = x - cx
            dy = y - cy
            dist = (dx*dx + dy*dy)**0.5

            if dist < r:
                # bomb body - dark circle
                t = dist / r
                red   = int(30 + t * 20)
                green = int(20 + t * 15)
                blue  = int(40 + t * 20)
                alpha = 255
            elif dist < r + size*0.06:
                # highlight rim
                red, green, blue, alpha = 80, 60, 100, 180
            else:
                red, green, blue, alpha = 26, 10, 46, 255

            # fuse on top
            fuse_x = int(cx + r * 0.3)
            fuse_y_top = int(cy - r * 1.5)
            fuse_y_bot = int(cy - r * 0.9)
            if abs(x - fuse_x) <= size*0.025 and fuse_y_top <= y <= fuse_y_bot:
                red, green, blue, alpha = 180, 130, 60, 255
            # spark at fuse tip
            if abs(x - fuse_x) <= size*0.06 and abs(y - fuse_y_top) <= size*0.06:
                red, green, blue, alpha = 255, 200, 50, 255

            row.extend([red, green, blue, alpha])
        pixels.append(bytes(row))

    def chunk(t, d):
        c = t + d
        return struct.pack('>I', len(d)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

    ihdr = struct.pack('>II', size, size) + bytes([8, 6, 0, 0, 0])
    raw  = b''.join(b'\x00' + row for row in pixels)
    png  = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', zlib.compress(raw))
    png += chunk(b'IEND', b'')
    return png

for sz in [192, 512]:
    with open(f'/home/claude/monkey-bomb/public/icon-{sz}.png', 'wb') as f:
        f.write(create_png(sz))
    print(f'icon-{sz}.png created')
