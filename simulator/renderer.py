"""
BAITECH LED Matrix Renderer
===========================

Renders BAITECH text and animations to a 64x16 LED matrix framebuffer.
Supports multiple output formats and visual effects.

Author: BAITECH Branding Team
Version: 1.0
"""

import numpy as np
from font_data import BAITECH_FONT, BAITECH_POSITIONS, COLORS, calculate_text_width


class LEDMatrixRenderer:
    """
    Renderer for 64x16 LED matrix display.

    Handles text rendering, color application, and framebuffer management.
    """

    def __init__(self, width=64, height=16):
        """
        Initialize the LED matrix renderer.

        Args:
            width: Display width in pixels (default: 64)
            height: Display height in pixels (default: 16)
        """
        self.width = width
        self.height = height
        self.framebuffer = np.zeros((height, width), dtype=bool)
        self.y_offset = 2  # Vertical centering (2px top padding)

    def clear(self):
        """Clear the framebuffer (all LEDs off)."""
        self.framebuffer.fill(False)

    def set_pixel(self, x, y, on=True):
        """
        Set a single pixel in the framebuffer.

        Args:
            x: Column position (0 to width-1)
            y: Row position (0 to height-1)
            on: True to turn on, False to turn off

        Returns:
            bool: True if pixel was within bounds
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            self.framebuffer[y][x] = on
            return True
        return False

    def get_pixel(self, x, y):
        """
        Get the state of a single pixel.

        Args:
            x: Column position
            y: Row position

        Returns:
            bool: Pixel state, or False if out of bounds
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.framebuffer[y][x]
        return False

    def render_char(self, char, x_pos, y_offset=None):
        """
        Render a single character to the framebuffer.

        Args:
            char: Single character to render
            x_pos: Starting X position (column)
            y_offset: Vertical offset (default: self.y_offset)

        Returns:
            int: Width of the rendered character, or 0 if invalid
        """
        if y_offset is None:
            y_offset = self.y_offset

        char_data = BAITECH_FONT.get(char.upper())
        if not char_data:
            return 0

        width = char_data['width']
        height = char_data['height']

        for row_idx, row_bits in enumerate(char_data['data']):
            y = y_offset + row_idx
            if y >= self.height:
                break

            for bit_idx in range(width):
                # Check if bit is set (MSB first)
                if row_bits & (1 << (width - 1 - bit_idx)):
                    x = x_pos + bit_idx
                    if x < self.width:
                        self.framebuffer[y][x] = True

        return width

    def render_text(self, text="BAITECH", center=True):
        """
        Render text to the framebuffer.

        Args:
            text: String to render (default: "BAITECH")
            center: Whether to center horizontally (default: True)

        Returns:
            numpy.ndarray: The framebuffer
        """
        self.clear()

        text_width = calculate_text_width(text)

        if center:
            x_pos = max(0, (self.width - text_width) // 2)
        else:
            x_pos = 0

        for char in text:
            char_width = self.render_char(char, x_pos)
            x_pos += char_width + 1  # +1 for spacing

        return self.framebuffer

    def render_baitech(self):
        """
        Render "BAITECH" using pre-calculated positions for perfect centering.

        Returns:
            numpy.ndarray: The framebuffer
        """
        self.clear()

        for pos in BAITECH_POSITIONS:
            self.render_char(pos['char'], pos['x'])

        return self.framebuffer

    def to_rgb_array(self, color=None, bg_color=None):
        """
        Convert boolean framebuffer to RGB array.

        Args:
            color: RGB tuple for ON pixels (default: BAITECH blue)
            bg_color: RGB tuple for OFF pixels (default: black)

        Returns:
            numpy.ndarray: Shape (height, width, 3) of uint8 RGB values
        """
        if color is None:
            color = COLORS['baitech_blue']
        if bg_color is None:
            bg_color = COLORS['off']

        rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        rgb[self.framebuffer] = color
        rgb[~self.framebuffer] = bg_color

        return rgb

    def apply_brightness(self, rgb_array, brightness=1.0):
        """
        Apply brightness multiplier to RGB array.

        Args:
            rgb_array: RGB numpy array
            brightness: Brightness multiplier (0.0 to 1.0)

        Returns:
            numpy.ndarray: Adjusted RGB array
        """
        return np.clip(rgb_array * brightness, 0, 255).astype(np.uint8)

    def apply_glow(self, color=None, intensity=0.3, radius=1):
        """
        Apply a glow effect around lit pixels.

        Args:
            color: RGB tuple for glow color (default: same as lit pixels)
            intensity: Glow intensity (0.0 to 1.0)
            radius: Glow radius in pixels (1 or 2 recommended)

        Returns:
            numpy.ndarray: RGB array with glow effect
        """
        if color is None:
            color = COLORS['baitech_blue']

        color = np.array(color, dtype=np.float32)

        # Create RGB output with glow
        rgb = np.zeros((self.height, self.width, 3), dtype=np.float32)

        # First pass: set original pixels
        rgb[self.framebuffer] = color

        # Second pass: add glow to neighbors
        for y in range(self.height):
            for x in range(self.width):
                if self.framebuffer[y, x]:
                    # Add dimmed glow to adjacent pixels
                    for dy in range(-radius, radius + 1):
                        for dx in range(-radius, radius + 1):
                            if dx == 0 and dy == 0:
                                continue

                            ny, nx = y + dy, x + dx
                            if 0 <= ny < self.height and 0 <= nx < self.width:
                                if not self.framebuffer[ny, nx]:
                                    distance = max(abs(dx), abs(dy))
                                    fade = intensity / distance
                                    rgb[ny, nx] += color * fade

        return np.clip(rgb, 0, 255).astype(np.uint8)

    def to_ascii(self, on_char='#', off_char='.'):
        """
        Generate ASCII representation of the framebuffer.

        Args:
            on_char: Character for ON pixels
            off_char: Character for OFF pixels

        Returns:
            str: ASCII art representation
        """
        lines = []
        for row in self.framebuffer:
            line = ''.join([on_char if pixel else off_char for pixel in row])
            lines.append(line)
        return '\n'.join(lines)

    def to_hex_array(self):
        """
        Convert framebuffer to array of hex bytes (for embedded systems).

        Each row is represented as 8 bytes (64 bits).

        Returns:
            list: List of 16 lists, each containing 8 hex byte values
        """
        hex_array = []
        for row in self.framebuffer:
            row_bytes = []
            for byte_idx in range(8):
                byte_val = 0
                for bit_idx in range(8):
                    col = byte_idx * 8 + bit_idx
                    if col < self.width and row[col]:
                        byte_val |= (1 << (7 - bit_idx))
                row_bytes.append(byte_val)
            hex_array.append(row_bytes)
        return hex_array

    def get_stats(self):
        """
        Get statistics about the current framebuffer.

        Returns:
            dict: Statistics including LED count, fill percentage, etc.
        """
        active = np.sum(self.framebuffer)
        total = self.width * self.height

        return {
            'active_leds': int(active),
            'total_leds': total,
            'fill_percentage': round(active / total * 100, 1),
            'dimensions': f"{self.width}x{self.height}",
        }


class AnimatedRenderer(LEDMatrixRenderer):
    """
    Extended renderer with animation support.
    """

    def __init__(self, width=64, height=16):
        super().__init__(width, height)
        self.animation_frame = 0

    def render_with_animation(self, text="BAITECH", animation_type='pulse', time_ms=0):
        """
        Render text with a specific animation applied.

        Args:
            text: Text to render
            animation_type: 'pulse', 'shimmer', 'wave', or 'none'
            time_ms: Current time in milliseconds for animation phase

        Returns:
            tuple: (rgb_array, animation_specific_data)
        """
        # First render the base text
        self.render_text(text)

        if animation_type == 'none':
            return self.to_rgb_array(), None

        elif animation_type == 'pulse':
            # Sinusoidal brightness variation
            import math
            phase = (time_ms / 1000.0) * math.pi * 2  # 1 second cycle
            brightness = 0.6 + 0.4 * math.sin(phase)  # Range: 0.2 to 1.0
            rgb = self.to_rgb_array()
            return self.apply_brightness(rgb, brightness), {'brightness': brightness}

        elif animation_type == 'shimmer':
            # Column-by-column wave effect
            import math
            rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            base_color = np.array(COLORS['baitech_blue'])

            phase_offset = (time_ms / 1500.0) * 2 * math.pi  # 1.5 second sweep

            for x in range(self.width):
                # Calculate brightness for this column
                column_phase = phase_offset - (x / self.width) * 2 * math.pi
                brightness = 0.5 + 0.5 * math.sin(column_phase)

                for y in range(self.height):
                    if self.framebuffer[y, x]:
                        rgb[y, x] = np.clip(base_color * brightness, 0, 255).astype(np.uint8)

            return rgb, {'phase': phase_offset}

        elif animation_type == 'wave':
            # Vertical wave effect
            import math
            rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            base_color = np.array(COLORS['baitech_blue'])

            phase_offset = (time_ms / 800.0) * 2 * math.pi

            for y in range(self.height):
                row_brightness = 0.6 + 0.4 * math.sin(phase_offset + y * 0.5)

                for x in range(self.width):
                    if self.framebuffer[y, x]:
                        rgb[y, x] = np.clip(base_color * row_brightness, 0, 255).astype(np.uint8)

            return rgb, {'phase': phase_offset}

        return self.to_rgb_array(), None


def demo():
    """Run a demonstration of the renderer."""
    print("=" * 70)
    print("BAITECH LED Matrix Renderer Demo")
    print("=" * 70)

    # Create renderer
    renderer = LEDMatrixRenderer(64, 16)

    # Render BAITECH
    renderer.render_baitech()

    # Show ASCII preview
    print("\nASCII Preview (64x16):")
    print("-" * 64)
    print(renderer.to_ascii())
    print("-" * 64)

    # Show statistics
    stats = renderer.get_stats()
    print(f"\nStatistics:")
    print(f"  Active LEDs: {stats['active_leds']} / {stats['total_leds']}")
    print(f"  Fill: {stats['fill_percentage']}%")

    # Show hex output (first 4 rows as sample)
    hex_array = renderer.to_hex_array()
    print(f"\nHex Data (first 4 rows):")
    for i, row in enumerate(hex_array[:4]):
        hex_str = ' '.join([f'{b:02X}' for b in row])
        print(f"  Row {i:2d}: {hex_str}")

    # Test glow effect
    print("\nGenerating glow effect...")
    glow_rgb = renderer.apply_glow(intensity=0.4, radius=1)
    print(f"  Glow RGB array shape: {glow_rgb.shape}")
    print(f"  Glow RGB dtype: {glow_rgb.dtype}")

    return renderer


if __name__ == "__main__":
    demo()
