"""
BAITECH LED Matrix Animation Presets
====================================

Pre-defined animation effects for the BAITECH LED matrix display.
Includes color cycling, pulsing, shimmer, and combined effects.

Author: BAITECH Branding Team
Version: 1.0
"""

import math
import numpy as np
from renderer import LEDMatrixRenderer, AnimatedRenderer
from font_data import COLORS


class AnimationPresets:
    """
    Collection of animation presets for BAITECH display.
    """

    def __init__(self, width=64, height=16):
        self.width = width
        self.height = height
        self.renderer = AnimatedRenderer(width, height)

    def pulse(self, time_ms, color=None, min_brightness=0.3, max_brightness=1.0, cycle_ms=2000):
        """
        Breathing/pulse animation - smooth brightness oscillation.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            min_brightness: Minimum brightness level
            max_brightness: Maximum brightness level
            cycle_ms: Duration of one complete cycle in ms

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        self.renderer.render_baitech()

        # Calculate current brightness using sine wave
        phase = (time_ms / cycle_ms) * 2 * math.pi
        amplitude = (max_brightness - min_brightness) / 2
        midpoint = (max_brightness + min_brightness) / 2
        brightness = midpoint + amplitude * math.sin(phase)

        rgb = self.renderer.to_rgb_array(color=color)
        return self.renderer.apply_brightness(rgb, brightness)

    def shimmer(self, time_ms, color=None, sweep_ms=1500):
        """
        Horizontal shimmer effect - wave of brightness across display.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            sweep_ms: Time for wave to cross display

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        self.renderer.render_baitech()

        color = np.array(color, dtype=np.float32)
        rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        phase_offset = (time_ms / sweep_ms) * 2 * math.pi

        for x in range(self.width):
            # Calculate brightness for this column
            column_phase = phase_offset - (x / self.width) * 2 * math.pi
            brightness = 0.5 + 0.5 * math.sin(column_phase)

            for y in range(self.height):
                if self.renderer.framebuffer[y, x]:
                    rgb[y, x] = np.clip(color * brightness, 0, 255).astype(np.uint8)

        return rgb

    def wave_vertical(self, time_ms, color=None, cycle_ms=1000):
        """
        Vertical wave effect - brightness wave from top to bottom.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            cycle_ms: Duration of one wave cycle

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        self.renderer.render_baitech()

        color = np.array(color, dtype=np.float32)
        rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        phase_offset = (time_ms / cycle_ms) * 2 * math.pi

        for y in range(self.height):
            row_brightness = 0.6 + 0.4 * math.sin(phase_offset + y * 0.8)

            for x in range(self.width):
                if self.renderer.framebuffer[y, x]:
                    rgb[y, x] = np.clip(color * row_brightness, 0, 255).astype(np.uint8)

        return rgb

    def color_cycle(self, time_ms, saturation=1.0, value=1.0, cycle_ms=5000):
        """
        HSV color cycling - smoothly rotates through colors.

        Args:
            time_ms: Current time in milliseconds
            saturation: Color saturation (0.0 to 1.0)
            value: Color brightness/value (0.0 to 1.0)
            cycle_ms: Time for complete color rotation

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        self.renderer.render_baitech()

        # Calculate current hue (0-360 degrees)
        hue = ((time_ms % cycle_ms) / cycle_ms) * 360

        # Convert HSV to RGB
        rgb_color = self._hsv_to_rgb(hue, saturation, value)

        return self.renderer.to_rgb_array(color=rgb_color)

    def twinkle(self, time_ms, color=None, density=0.05, speed=3.0):
        """
        Random twinkling effect - random pixels brighten and dim.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            density: Fraction of pixels twinkling at once
            speed: Speed of twinkle animation

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        self.renderer.render_baitech()

        color = np.array(color, dtype=np.float32)
        rgb = self.renderer.to_rgb_array(color=tuple(color.astype(np.uint8)))

        # Set random seed based on time for reproducible randomness per frame
        np.random.seed(int(time_ms / 50))  # Change every 50ms

        # Find active pixel positions
        active_positions = np.argwhere(self.renderer.framebuffer)

        # Randomly select some to twinkle
        num_twinkle = max(1, int(len(active_positions) * density))
        if len(active_positions) > 0:
            twinkle_indices = np.random.choice(
                len(active_positions),
                min(num_twinkle, len(active_positions)),
                replace=False
            )

            for idx in twinkle_indices:
                y, x = active_positions[idx]
                # Random brightness boost
                boost = 0.3 + 0.7 * np.random.random()
                rgb[y, x] = np.clip(color * (1.0 + boost * 0.5), 0, 255).astype(np.uint8)

        return rgb

    def letter_reveal(self, time_ms, color=None, reveal_ms=100, pause_ms=500):
        """
        Sequential letter reveal animation.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            reveal_ms: Time per letter to reveal
            pause_ms: Pause time after all letters shown

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        from font_data import BAITECH_POSITIONS

        self.renderer.clear()

        total_reveal = len(BAITECH_POSITIONS) * reveal_ms
        total_cycle = total_reveal + pause_ms
        current_cycle_time = time_ms % total_cycle

        letters_to_show = int(current_cycle_time / reveal_ms)
        letters_to_show = min(letters_to_show, len(BAITECH_POSITIONS))

        for i in range(letters_to_show):
            pos = BAITECH_POSITIONS[i]
            self.renderer.render_char(pos['char'], pos['x'])

        return self.renderer.to_rgb_array(color=color)

    def bounce(self, time_ms, color=None, bounce_height=3, cycle_ms=2000):
        """
        Bouncing text animation.

        Args:
            time_ms: Current time in milliseconds
            color: RGB tuple (default: BAITECH blue)
            bounce_height: Maximum vertical displacement in pixels
            cycle_ms: Duration of one bounce cycle

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color is None:
            color = COLORS['baitech_blue']

        self.renderer.clear()

        # Calculate vertical offset using sine wave
        phase = (time_ms / cycle_ms) * 2 * math.pi
        y_offset = int(self.renderer.y_offset + bounce_height * abs(math.sin(phase)))

        # Render with custom Y offset
        from font_data import BAITECH_POSITIONS
        for pos in BAITECH_POSITIONS:
            self.renderer.render_char(pos['char'], pos['x'], y_offset=y_offset)

        return self.renderer.to_rgb_array(color=color)

    def gradient_horizontal(self, time_ms, color_start=None, color_end=None, cycle_ms=3000):
        """
        Horizontal color gradient with optional animation.

        Args:
            time_ms: Current time in milliseconds
            color_start: Left side color (default: BAITECH blue)
            color_end: Right side color (default: Cyan)
            cycle_ms: Time for gradient shift cycle

        Returns:
            numpy.ndarray: RGB framebuffer
        """
        if color_start is None:
            color_start = COLORS['baitech_blue']
        if color_end is None:
            color_end = COLORS['electric_cyan']

        self.renderer.render_baitech()

        color_start = np.array(color_start, dtype=np.float32)
        color_end = np.array(color_end, dtype=np.float32)

        rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        # Optional: animate gradient position
        phase = (time_ms / cycle_ms) * 2 * math.pi
        shift = 0.5 + 0.5 * math.sin(phase)  # 0 to 1 oscillation

        for x in range(self.width):
            # Calculate gradient position with shift
            t = (x / self.width + shift) % 1.0
            color = color_start * (1 - t) + color_end * t

            for y in range(self.height):
                if self.renderer.framebuffer[y, x]:
                    rgb[y, x] = color.astype(np.uint8)

        return rgb

    def _hsv_to_rgb(self, h, s, v):
        """
        Convert HSV to RGB color.

        Args:
            h: Hue (0-360 degrees)
            s: Saturation (0.0 to 1.0)
            v: Value/brightness (0.0 to 1.0)

        Returns:
            tuple: (R, G, B) values 0-255
        """
        h = h / 60.0
        i = int(h) % 6
        f = h - int(h)
        p = v * (1 - s)
        q = v * (1 - f * s)
        t = v * (1 - (1 - f) * s)

        if i == 0:
            r, g, b = v, t, p
        elif i == 1:
            r, g, b = q, v, p
        elif i == 2:
            r, g, b = p, v, t
        elif i == 3:
            r, g, b = p, q, v
        elif i == 4:
            r, g, b = t, p, v
        else:
            r, g, b = v, p, q

        return (int(r * 255), int(g * 255), int(b * 255))


def list_animations():
    """Return list of available animation names."""
    return [
        'pulse',
        'shimmer',
        'wave_vertical',
        'color_cycle',
        'twinkle',
        'letter_reveal',
        'bounce',
        'gradient_horizontal',
    ]


def demo_animation(animation_name, duration_ms=5000, fps=30):
    """
    Run a demo of a specific animation.

    Args:
        animation_name: Name of animation to demo
        duration_ms: Total duration in milliseconds
        fps: Frames per second for simulation
    """
    presets = AnimationPresets(64, 16)

    if not hasattr(presets, animation_name):
        print(f"Unknown animation: {animation_name}")
        print(f"Available: {list_animations()}")
        return

    anim_func = getattr(presets, animation_name)

    print(f"\nDemo: {animation_name}")
    print("=" * 50)

    frame_ms = 1000 // fps
    num_frames = duration_ms // frame_ms

    print(f"Duration: {duration_ms}ms, FPS: {fps}, Frames: {num_frames}")
    print("Animation running... (in production, would output to LED matrix)")

    # Simulate first and last frame
    for t in [0, duration_ms // 2, duration_ms - frame_ms]:
        rgb = anim_func(t)
        active = np.sum(rgb > 0) // 3
        print(f"  t={t}ms: {active} active LEDs")

    print("Demo complete!")


if __name__ == "__main__":
    print("BAITECH Animation Presets")
    print("=" * 50)
    print("\nAvailable animations:")
    for anim in list_animations():
        print(f"  - {anim}")

    print("\nRunning demos...")
    for anim in ['pulse', 'shimmer', 'color_cycle']:
        demo_animation(anim, duration_ms=3000, fps=30)
