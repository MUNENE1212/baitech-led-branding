#!/usr/bin/env python3
"""
Baitech LED Branding System Simulator

Simulates the 64x16 LED display for Baitech Physical Shop.
Provides real-time preview of all animation patterns without hardware.

Services: CCTV Systems, TV Mounting, Computer Repair, Network Setup
Location: Nairobi, Kenya

Usage:
    python baitech_simulator.py

Controls:
    1-5: Switch patterns (Circuit, Services, Promo, TechWave, Logo)
    Space: Next pattern
    A: Toggle auto-cycle
    B: Toggle brightness display
    F: Toggle FPS display
    ESC/Q: Quit

Requirements:
    pip install pygame numpy

Author: Baitech Solutions
Version: 1.0
Date: February 2026
"""

import pygame
import numpy as np
import time
import math
import random
from typing import Tuple, List, Optional

# ============================================================================
# CONFIGURATION
# ============================================================================

# Display dimensions (matches firmware config.h)
PANEL_WIDTH = 64
PANEL_HEIGHT = 16
NUM_LEDS = PANEL_WIDTH * PANEL_HEIGHT  # 1024

# Simulator window settings
PIXEL_SIZE = 10  # Each LED pixel rendered as 10x10 square
WINDOW_WIDTH = PANEL_WIDTH * PIXEL_SIZE
WINDOW_HEIGHT = PANEL_HEIGHT * PIXEL_SIZE
WINDOW_TITLE = "Baitech LED Simulator - Premium Electronics & Tech Services"

# Baitech Brand Colors (per BRAND_DESIGN_SPEC.md)
TECH_BLUE = (0, 100, 255)                # Primary - Tech Blue
NEON_CYAN = (0, 220, 220)                # Secondary - Neon Cyan
ELECTRIC_GREEN = (0, 255, 100)           # Accent - Electric Green
PROMO_ORANGE = (255, 150, 0)             # Promotional - Promo Orange
GOLD_ACCENT = (255, 200, 50)             # Premium - Gold Accent
ALERT_RED = (255, 50, 50)                # Urgency - Alert Red
DEEP_SPACE = (2, 5, 15)                  # Background - Deep Space
CIRCUIT_BLUE = (20, 60, 120)             # Traces - Circuit Blue
DIM_WHITE = (100, 100, 120)              # Low-brightness text

# Service Category Colors (per SERVICES_DESIGN.md)
COLOR_SECURITY = (0, 80, 200)            # Alert Blue - CCTV
COLOR_ENTERTAIN = (255, 200, 50)         # Gold - TV Mounting, Home Theater
COLOR_COMPUTER = (0, 200, 220)           # Tech Cyan - PC Repair, Data Recovery, IT Support
COLOR_NETWORK = (0, 220, 200)            # Network Cyan - Network Setup
COLOR_SOLAR = (50, 255, 100)             # Solar Green - Solar Installation
COLOR_MOBILE = (255, 150, 50)            # Promo Orange - Mobile/Phone Repair
COLOR_SMART = (100, 150, 255)            # Smart Blue - Smart Home
COLOR_LED_BRAND = (180, 100, 255)        # Neon Purple - LED Design & Branding

# Legacy aliases for backward compatibility
BRAND_COLOR_PRIMARY = TECH_BLUE
BRAND_COLOR_SECONDARY = NEON_CYAN
BRAND_COLOR_ACCENT = ELECTRIC_GREEN
BRAND_COLOR_PROMO = PROMO_ORANGE
BRAND_COLOR_BACKGROUND = DEEP_SPACE
CIRCUIT_COLOR = CIRCUIT_BLUE

# Power management
BRIGHTNESS_MAX = 255  # Full brightness for visibility

# Brightness percentages by pattern - INCREASED for visibility
BRIGHTNESS_IDLE_PERCENT = 50        # Circuit Pulse - 50% (was 30%)
BRIGHTNESS_SERVICES_PERCENT = 70    # Service Scroll - 70% (was 45%)
BRIGHTNESS_PROMO_PERCENT = 85       # Promo Flash - 85% (was 65%)
BRIGHTNESS_TECHWAVE_PERCENT = 70    # TechWave - 70% (was 50%)
BRIGHTNESS_LOGO_PERCENT = 50        # Logo Pulse - 50% (was 25%)
BRIGHTNESS_CONFETTI_PERCENT = 70    # Confetti Burst - 70% (was 55%)

# Animation timing
FRAME_INTERVAL_DEFAULT = 33   # ~30 FPS
FRAME_INTERVAL_FAST = 25      # ~40 FPS
FRAME_INTERVAL_SLOW = 66      # ~15 FPS

# Pattern-specific constants (per BRAND_DESIGN_SPEC.md)
# Circuit Pulse
CIRCUIT_PULSE_SPEED = 2
CIRCUIT_NODE_DENSITY = 15
CIRCUIT_TRACE_SPEED = 3
CIRCUIT_TRACE_COUNT = 8

# Service Scroll - continuous flow
SCROLL_SPEED = 0.8  # Slower for readability
CHAR_WIDTH = 4
CHAR_HEIGHT = 6
TEXT_GAP = 1  # Reduced gap for continuous flow

# Promo Flash - LONGER flash duration
FLASH_DURATION_MS = 500  # Increased from 200ms
FLASH_COLOR_CYCLE_SPEED = 3  # Slower color cycle
SPARKLE_DENSITY = 15
DEAL_DISPLAY_TIME_MS = 4000  # Longer display time

# TechWave
WAVE_SPEED = 2
WAVE_AMPLITUDE = 4
DATA_STREAM_COUNT = 5

# Logo Pulse
LOGO_PULSE_BPM = 8
LOGO_GLOW_INTENSITY = 50
LOGO_GLOW_RADIUS = 2

# Confetti Burst
CONFETTI_PARTICLE_COUNT = 60
CONFETTI_BURST_DURATION_MS = 2000
CONFETTI_PARTICLE_LIFETIME_MIN = 800
CONFETTI_PARTICLE_LIFETIME_MAX = 1500
CONFETTI_GRAVITY = 0.2

# Website reference
BAITECH_WEBSITE = "baitech.co.ke"

# Services text - ALL 11 Services (NO PRICES - price relative)
SERVICES_DATA = [
    {'id': 1, 'name': 'CCTV SYSTEMS', 'color': COLOR_SECURITY},
    {'id': 2, 'name': 'TV MOUNTING', 'color': COLOR_ENTERTAIN},
    {'id': 3, 'name': 'PC REPAIR', 'color': COLOR_COMPUTER},
    {'id': 4, 'name': 'NETWORK SETUP', 'color': COLOR_NETWORK},
    {'id': 5, 'name': 'HOME THEATER', 'color': COLOR_ENTERTAIN},
    {'id': 6, 'name': 'SOLAR POWER', 'color': COLOR_SOLAR},
    {'id': 7, 'name': 'PHONE REPAIR', 'color': COLOR_MOBILE},
    {'id': 8, 'name': 'DATA RECOVERY', 'color': COLOR_COMPUTER},
    {'id': 9, 'name': 'SMART HOME', 'color': COLOR_SMART},
    {'id': 10, 'name': 'IT SUPPORT', 'color': COLOR_COMPUTER},
    {'id': 11, 'name': 'LED BRANDING', 'color': COLOR_LED_BRAND, 'special': True},
]

# Legacy services list for backward compatibility
SERVICES = [s['name'] for s in SERVICES_DATA[:4]]

# ============================================================================
# COORDINATE MAPPING
# ============================================================================

def xy_to_index(x: int, y: int) -> int:
    """Convert XY coordinates to LED index for serpentine layout."""
    if x < 0 or x >= PANEL_WIDTH or y < 0 or y >= PANEL_HEIGHT:
        return NUM_LEDS - 1

    if y % 2 == 0:
        return y * PANEL_WIDTH + x
    else:
        return y * PANEL_WIDTH + (PANEL_WIDTH - 1 - x)

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def percent_to_brightness(percent: int) -> int:
    """Convert percentage to brightness value (0-166)."""
    return min(int((percent * BRIGHTNESS_MAX) / 100), BRIGHTNESS_MAX)

def hsv_to_rgb(h: int, s: int, v: int) -> Tuple[int, int, int]:
    """Convert HSV to RGB."""
    h = h % 256
    s = min(max(s, 0), 255)
    v = min(max(v, 0), 255)

    if s == 0:
        return (v, v, v)

    region = h // 43
    remainder = (h - (region * 43)) * 6

    p = (v * (255 - s)) >> 8
    q = (v * (255 - ((s * remainder) >> 8))) >> 8
    t = (v * (255 - ((s * (255 - remainder)) >> 8))) >> 8

    if region == 0:
        return (v, t, p)
    elif region == 1:
        return (q, v, p)
    elif region == 2:
        return (p, v, t)
    elif region == 3:
        return (p, q, v)
    elif region == 4:
        return (t, p, v)
    else:
        return (v, p, q)

def beatsin8(bpm: int, min_val: int, max_val: int, time_offset: float = 0) -> int:
    """Calculate sine wave value based on BPM."""
    beat_freq = bpm / 60.0
    current_time = time.time() + time_offset
    beat_position = current_time * beat_freq * 2 * math.pi
    sin_val = math.sin(beat_position)
    range_val = max_val - min_val
    result = min_val + int((sin_val + 1) / 2 * range_val)
    return result

def lerp8by8(a: int, b: int, t: int) -> int:
    """Linear interpolation between a and b using 8-bit t (0-255)."""
    return a + ((b - a) * t // 255)

def blend_colors(c1: Tuple[int, int, int], c2: Tuple[int, int, int], amount: int) -> Tuple[int, int, int]:
    """Blend two colors. Amount 0 = all c1, 255 = all c2."""
    return (
        lerp8by8(c1[0], c2[0], amount),
        lerp8by8(c1[1], c2[1], amount),
        lerp8by8(c1[2], c2[2], amount)
    )

# ============================================================================
# LED BUFFER CLASS
# ============================================================================

class LEDBuffer:
    """Manages the LED frame buffer."""

    def __init__(self):
        self.leds = [(0, 0, 0)] * NUM_LEDS
        self.brightness = BRIGHTNESS_MAX

    def clear(self, color: Tuple[int, int, int] = (0, 0, 0)):
        self.leds = [color] * NUM_LEDS

    def set_led(self, x: int, y: int, color: Tuple[int, int, int]):
        index = xy_to_index(x, y)
        if 0 <= index < NUM_LEDS:
            # Clamp color values
            self.leds[index] = (
                max(0, min(255, color[0])),
                max(0, min(255, color[1])),
                max(0, min(255, color[2]))
            )

    def set_led_index(self, index: int, color: Tuple[int, int, int]):
        if 0 <= index < NUM_LEDS:
            # Clamp color values
            self.leds[index] = (
                max(0, min(255, color[0])),
                max(0, min(255, color[1])),
                max(0, min(255, color[2]))
            )

    def fill_solid(self, color: Tuple[int, int, int]):
        self.leds = [color] * NUM_LEDS

    def fill_rainbow(self, start_hue: int, delta: int):
        for i in range(NUM_LEDS):
            hue = (start_hue + i * delta) % 256
            self.leds[i] = hsv_to_rgb(hue, 255, 255)

    def fade_to_black(self, rate: int):
        for i in range(NUM_LEDS):
            r, g, b = self.leds[i]
            self.leds[i] = (
                max(0, r - (r * rate // 256)),
                max(0, g - (g * rate // 256)),
                max(0, b - (b * rate // 256))
            )

    def nscale8(self, scale: int):
        for i in range(NUM_LEDS):
            r, g, b = self.leds[i]
            self.leds[i] = (
                (r * scale) // 255,
                (g * scale) // 255,
                (b * scale) // 255
            )

    def get_render_color(self, index: int) -> Tuple[int, int, int]:
        if 0 <= index < NUM_LEDS:
            r, g, b = self.leds[index]
            scale = self.brightness / 255.0
            # Clamp values to valid range 0-255
            return (
                max(0, min(255, int(r * scale))),
                max(0, min(255, int(g * scale))),
                max(0, min(255, int(b * scale)))
            )
        return (0, 0, 0)

    def copy(self) -> 'LEDBuffer':
        new_buffer = LEDBuffer()
        new_buffer.leds = self.leds.copy()
        new_buffer.brightness = self.brightness
        return new_buffer

# ============================================================================
# PATTERN BASE CLASS
# ============================================================================

class Pattern:
    """Base class for animation patterns."""

    def __init__(self, name: str, brightness_percent: int, frame_interval: int):
        self.name = name
        self.target_brightness = percent_to_brightness(brightness_percent)
        self.frame_interval = frame_interval
        self.leds = LEDBuffer()

    def init(self):
        pass

    def update(self):
        pass

# ============================================================================
# VERTICAL SCROLL PATTERN - Services scroll up vertically (Pattern 1)
# ============================================================================

class VerticalScrollPattern(Pattern):
    """
    Vertical Scroll pattern - Services scroll UP like credits.
    One service at a time, centered horizontally.
    Brightness: 30%, Frame interval: 66ms (15 FPS)
    """

    def __init__(self):
        super().__init__("ServicesUp", BRIGHTNESS_IDLE_PERCENT, FRAME_INTERVAL_SLOW)
        self.current_service = 0
        self.scroll_y = PANEL_HEIGHT  # Start below screen
        self.service_height = 10  # Height per service
        self.gap = 6  # Gap between services
        self.scroll_speed = 0.5  # Pixels per frame

    def init(self):
        self.current_service = 0
        self.scroll_y = PANEL_HEIGHT
        self.leds.clear(DEEP_SPACE)

    def update(self):
        self.leds.clear(DEEP_SPACE)

        # Scroll up
        self.scroll_y -= self.scroll_speed

        # Check if current service scrolled off top
        if self.scroll_y < -self.service_height:
            self.current_service = (self.current_service + 1) % len(SERVICES_DATA)
            self.scroll_y = PANEL_HEIGHT  # Reset to bottom

        # Draw current service
        service = SERVICES_DATA[self.current_service]
        y_pos = int(self.scroll_y)

        # Only draw if visible
        if -self.service_height < y_pos < PANEL_HEIGHT:
            self._draw_service_centered(service['name'], y_pos, service['color'])

        # Draw next service peeking from bottom
        next_idx = (self.current_service + 1) % len(SERVICES_DATA)
        next_y = y_pos + self.service_height + self.gap
        if next_y < PANEL_HEIGHT:
            next_service = SERVICES_DATA[next_idx]
            self._draw_service_centered(next_service['name'], next_y, next_service['color'])

    def _draw_service_centered(self, text: str, y: int, color: Tuple[int, int, int]):
        """Draw text centered horizontally."""
        text_width = len(text) * 4  # Approximate width
        x = (PANEL_WIDTH - text_width) // 2
        scaled_color = tuple(int(c * 0.30) for c in color)  # 30% brightness
        self._draw_text(text, x, y, scaled_color)

    def _draw_text(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw text using 3x5 font."""
        current_x = x
        for char in text:
            self._draw_char(char, current_x, y, color)
            current_x += 4

    def _draw_char(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw a single character using 3x5 font."""
        font = {
            'A': [0b111, 0b101, 0b111, 0b101, 0b101],
            'B': [0b110, 0b101, 0b110, 0b101, 0b110],
            'C': [0b111, 0b100, 0b100, 0b100, 0b111],
            'D': [0b110, 0b101, 0b101, 0b101, 0b110],
            'E': [0b111, 0b100, 0b110, 0b100, 0b111],
            'F': [0b111, 0b100, 0b110, 0b100, 0b100],
            'G': [0b111, 0b100, 0b101, 0b101, 0b111],
            'H': [0b101, 0b101, 0b111, 0b101, 0b101],
            'I': [0b111, 0b010, 0b010, 0b010, 0b111],
            'J': [0b111, 0b001, 0b001, 0b101, 0b110],
            'K': [0b101, 0b110, 0b110, 0b101, 0b101],
            'L': [0b100, 0b100, 0b100, 0b100, 0b111],
            'M': [0b101, 0b111, 0b111, 0b101, 0b101],
            'N': [0b101, 0b111, 0b111, 0b111, 0b101],
            'O': [0b111, 0b101, 0b101, 0b101, 0b111],
            'P': [0b111, 0b101, 0b111, 0b100, 0b100],
            'Q': [0b111, 0b101, 0b101, 0b111, 0b001],
            'R': [0b111, 0b101, 0b111, 0b101, 0b101],
            'S': [0b111, 0b100, 0b111, 0b001, 0b111],
            'T': [0b111, 0b010, 0b010, 0b010, 0b010],
            'U': [0b101, 0b101, 0b101, 0b101, 0b111],
            'V': [0b101, 0b101, 0b101, 0b010, 0b010],
            'W': [0b101, 0b101, 0b111, 0b111, 0b101],
            'X': [0b101, 0b101, 0b010, 0b101, 0b101],
            'Y': [0b101, 0b101, 0b010, 0b010, 0b010],
            'Z': [0b111, 0b001, 0b010, 0b100, 0b111],
            ' ': [0b000, 0b000, 0b000, 0b000, 0b000],
        }

        if c not in font:
            return

        char_data = font[c]
        for row in range(5):
            row_data = char_data[row]
            for col in range(3):
                if row_data & (1 << (2 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)


# Legacy aliases
ServicesGridPattern = VerticalScrollPattern
IdlePattern = VerticalScrollPattern

# ============================================================================
# SERVICES PATTERN - Scrolling Services with Colors (Pattern 2)
# ============================================================================

class ServicesPattern(Pattern):
    """
    Continuous scrolling display of ALL services - slow flow with minimal gaps.
    Brightness: 70%, continuous slow scroll.
    """

    def __init__(self):
        super().__init__("Services", BRIGHTNESS_SERVICES_PERCENT, FRAME_INTERVAL_DEFAULT)
        self.scroll_position = 0
        self.last_scroll_time = 0
        self.brightness_scale = 0.70  # 70% brightness
        self.scroll_speed = 0.6  # Slower continuous scroll
        self.full_text_width = 0
        self._build_continuous_text()

    def _build_continuous_text(self):
        """Build continuous text string with all services."""
        # Calculate total width: services separated by comma+space
        self.services_text = []
        self.service_positions = []
        current_pos = 0

        for i, service in enumerate(SERVICES_DATA):
            self.service_positions.append(current_pos)
            self.services_text.append(service['name'])
            current_pos += len(service['name']) * 4 + 2  # Reduced gap
            current_pos += 3  # Comma and space

        self.full_text_width = current_pos

    def init(self):
        self.scroll_position = PANEL_WIDTH
        self.last_scroll_time = time.time()
        self._build_continuous_text()
        self.leds.clear(DEEP_SPACE)

    def update(self):
        self.leds.clear(DEEP_SPACE)

        current_time = time.time()

        # Continuous slow scroll - no pauses
        if current_time - self.last_scroll_time >= 0.033:  # ~30 FPS
            self.scroll_position -= self.scroll_speed
            self.last_scroll_time = current_time

            # Reset when text scrolls off screen
            if self.scroll_position < -self.full_text_width:
                self.scroll_position = PANEL_WIDTH

        # Draw all services continuously
        self._draw_continuous_services()

        # Draw website at bottom
        self._draw_website()

    def _draw_continuous_services(self):
        """Draw all services as continuous flowing text."""
        x = int(self.scroll_position)

        for i, service in enumerate(SERVICES_DATA):
            service_x = x + self.service_positions[i]

            # Only draw if potentially visible
            if -100 < service_x < PANEL_WIDTH + 50:
                color = service['color']
                # Scale to brightness
                scaled_color = tuple(int(c * self.brightness_scale) for c in color)

                # Special shimmer for LED BRANDING
                if service.get('special', False):
                    shimmer = beatsin8(30, 180, 255)
                    scaled_color = tuple(int(c * shimmer / 255) for c in scaled_color)

                self._draw_text(service['name'], service_x, 4, scaled_color)

                # Draw comma+space separator (small gap)
                if i < len(SERVICES_DATA) - 1:
                    comma_x = service_x + len(service['name']) * 4 + 1
                    self._draw_text(", ", comma_x, 4, (200, 200, 200))

    def _draw_website(self):
        """Draw website at bottom of screen."""
        website = "baitech.co.ke"
        text_width = len(website) * 3
        x = (PANEL_WIDTH - text_width) // 2
        y = 13

        color = tuple(int(c * self.brightness_scale) for c in ELECTRIC_GREEN)
        self._draw_small_text(website, x, y, color)

    def _draw_small_text(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw small 3x3 text."""
        small_font = {
            'b': [0b101, 0b110, 0b101], 'a': [0b111, 0b101, 0b011],
            'i': [0b010, 0b010, 0b010], 't': [0b111, 0b010, 0b010],
            'e': [0b111, 0b110, 0b111], 'c': [0b111, 0b100, 0b111],
            'h': [0b101, 0b111, 0b101], '.': [0b000, 0b000, 0b010],
            'k': [0b101, 0b110, 0b101], 'o': [0b111, 0b101, 0b111],
            '.': [0b000, 0b000, 0b010],
        }

        current_x = x
        for char in text:
            if char in small_font:
                char_data = small_font[char]
                for row in range(3):
                    row_data = char_data[row]
                    for col in range(3):
                        if row_data & (1 << (2 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                                self.leds.set_led(px, py, color)
            current_x += 4

    def _draw_text(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw text at position using 4x5 font."""
        current_x = x
        for char in text:
            self._draw_char(char, current_x, y, color)
            current_x += 4  # Reduced from 5 for tighter spacing

    def _draw_char(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw a single character using 4x5 font."""
        font = {
            'A': [0b111, 0b101, 0b111, 0b101, 0b101],
            'B': [0b110, 0b101, 0b110, 0b101, 0b110],
            'C': [0b111, 0b100, 0b100, 0b100, 0b111],
            'D': [0b110, 0b101, 0b101, 0b101, 0b110],
            'E': [0b111, 0b100, 0b110, 0b100, 0b111],
            'F': [0b111, 0b100, 0b110, 0b100, 0b100],
            'G': [0b111, 0b100, 0b101, 0b101, 0b111],
            'H': [0b101, 0b101, 0b111, 0b101, 0b101],
            'I': [0b111, 0b010, 0b010, 0b010, 0b111],
            'J': [0b111, 0b001, 0b001, 0b101, 0b110],
            'K': [0b101, 0b110, 0b110, 0b101, 0b101],
            'L': [0b100, 0b100, 0b100, 0b100, 0b111],
            'M': [0b101, 0b111, 0b111, 0b101, 0b101],
            'N': [0b101, 0b111, 0b111, 0b111, 0b101],
            'O': [0b111, 0b101, 0b101, 0b101, 0b111],
            'P': [0b111, 0b101, 0b111, 0b100, 0b100],
            'Q': [0b111, 0b101, 0b101, 0b111, 0b001],
            'R': [0b111, 0b101, 0b111, 0b101, 0b101],
            'S': [0b111, 0b100, 0b111, 0b001, 0b111],
            'T': [0b111, 0b010, 0b010, 0b010, 0b010],
            'U': [0b101, 0b101, 0b101, 0b101, 0b111],
            'V': [0b101, 0b101, 0b101, 0b010, 0b010],
            'W': [0b101, 0b101, 0b111, 0b111, 0b101],
            'X': [0b101, 0b101, 0b010, 0b101, 0b101],
            'Y': [0b101, 0b101, 0b010, 0b010, 0b010],
            'Z': [0b111, 0b001, 0b010, 0b100, 0b111],
            ' ': [0b000, 0b000, 0b000, 0b000, 0b000],
            ',': [0b000, 0b000, 0b000, 0b010, 0b100],
            '.': [0b000, 0b000, 0b000, 0b000, 0b010],
            '!': [0b010, 0b010, 0b010, 0b000, 0b010],
        }

        if c not in font:
            return

        char_data = font[c]
        for row in range(5):
            row_data = char_data[row]
            for col in range(3):
                if row_data & (1 << (2 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_char(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw a single character using 5x6 font."""
        # Extended 5x6 font
        font = {
            'A': [0x0E, 0x11, 0x1F, 0x11, 0x11],
            'B': [0x1E, 0x11, 0x1E, 0x11, 0x1E],
            'C': [0x0F, 0x10, 0x10, 0x10, 0x0F],
            'D': [0x1E, 0x11, 0x11, 0x11, 0x1E],
            'E': [0x1F, 0x10, 0x1E, 0x10, 0x1F],
            'F': [0x1F, 0x10, 0x1E, 0x10, 0x10],
            'G': [0x0F, 0x10, 0x17, 0x11, 0x0F],
            'H': [0x11, 0x11, 0x1F, 0x11, 0x11],
            'I': [0x0E, 0x04, 0x04, 0x04, 0x0E],
            'J': [0x07, 0x01, 0x01, 0x11, 0x0E],
            'K': [0x11, 0x12, 0x1C, 0x12, 0x11],
            'L': [0x10, 0x10, 0x10, 0x10, 0x1F],
            'M': [0x11, 0x1B, 0x15, 0x11, 0x11],
            'N': [0x11, 0x19, 0x15, 0x13, 0x11],
            'O': [0x0E, 0x11, 0x11, 0x11, 0x0E],
            'P': [0x1E, 0x11, 0x1E, 0x10, 0x10],
            'Q': [0x0E, 0x11, 0x15, 0x12, 0x0D],
            'R': [0x1E, 0x11, 0x1E, 0x14, 0x12],
            'S': [0x0F, 0x10, 0x0E, 0x01, 0x1E],
            'T': [0x1F, 0x04, 0x04, 0x04, 0x04],
            'U': [0x11, 0x11, 0x11, 0x11, 0x0E],
            'V': [0x11, 0x11, 0x11, 0x0A, 0x04],
            'W': [0x11, 0x11, 0x15, 0x1B, 0x11],
            'X': [0x11, 0x0A, 0x04, 0x0A, 0x11],
            'Y': [0x11, 0x0A, 0x04, 0x04, 0x04],
            'Z': [0x1F, 0x01, 0x02, 0x04, 0x1F],
            '0': [0x0E, 0x11, 0x13, 0x15, 0x0E],
            '1': [0x04, 0x0C, 0x04, 0x04, 0x0E],
            '2': [0x0E, 0x11, 0x02, 0x04, 0x1F],
            '3': [0x0E, 0x11, 0x0E, 0x01, 0x1E],
            '4': [0x12, 0x14, 0x1F, 0x10, 0x10],
            '5': [0x1F, 0x10, 0x1E, 0x01, 0x1E],
            '6': [0x0E, 0x10, 0x1E, 0x11, 0x0E],
            '7': [0x1F, 0x01, 0x02, 0x04, 0x08],
            '8': [0x0E, 0x11, 0x0E, 0x11, 0x0E],
            '9': [0x0E, 0x11, 0x0F, 0x01, 0x0E],
            ' ': [0x00, 0x00, 0x00, 0x00, 0x00],
            ',': [0x00, 0x00, 0x00, 0x04, 0x08],
            '.': [0x00, 0x00, 0x00, 0x00, 0x04],
            '-': [0x00, 0x00, 0x0E, 0x00, 0x00],
            'K': [0x11, 0x12, 0x1C, 0x12, 0x11],
            's': [0x00, 0x00, 0x0F, 0x10, 0x0E],
            'h': [0x10, 0x10, 0x1E, 0x11, 0x11],
        }

        if c not in font:
            return

        char_data = font[c]
        for row in range(5):
            row_data = char_data[row]
            for col in range(5):
                if row_data & (1 << (4 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_rect(self, x: int, y: int, w: int, h: int, color: Tuple[int, int, int]):
        """Draw a rectangle outline."""
        for i in range(w):
            if 0 <= x + i < PANEL_WIDTH:
                if 0 <= y < PANEL_HEIGHT:
                    self.leds.set_led(x + i, y, color)
                if 0 <= y + h - 1 < PANEL_HEIGHT:
                    self.leds.set_led(x + i, y + h - 1, color)
        for i in range(h):
            if 0 <= y + i < PANEL_HEIGHT:
                if 0 <= x < PANEL_WIDTH:
                    self.leds.set_led(x, y + i, color)
                if 0 <= x + w - 1 < PANEL_WIDTH:
                    self.leds.set_led(x + w - 1, y + i, color)

# ============================================================================
# PROMO PATTERN - Flash Deals
# ============================================================================

# Deal messages for promo pattern (NO PRICES)
DEAL_MESSAGES = [
    {"discount": "25% OFF!", "product": "SMART WATCH"},
    {"discount": "HOT DEAL!", "product": "TV MOUNTING"},
    {"discount": "SPECIAL!", "product": "CCTV SYSTEMS"},
    {"discount": "LIMITED!", "product": "COMPUTER REPAIR"},
]

class PromoPattern(Pattern):
    """Flash deals display with sparkles - 65% brightness, 40 FPS."""

    def __init__(self):
        super().__init__("Promo", BRIGHTNESS_PROMO_PERCENT, FRAME_INTERVAL_FAST)
        self.step = 0
        self.flash_state = False
        self.last_flash_time = 0
        self.deal_hue = 0
        self.current_deal_index = 0
        self.deal_change_time = 0
        self.sparkles: List[dict] = []

    def init(self):
        self.step = 0
        self.flash_state = False
        self.deal_hue = 0
        self.current_deal_index = 0
        self.deal_change_time = time.time()
        self.sparkles = []
        self.leds.clear(DEEP_SPACE)

    def update(self):
        current_time = time.time()

        # Change deal every DEAL_DISPLAY_TIME_MS
        if current_time - self.deal_change_time >= DEAL_DISPLAY_TIME_MS / 1000.0:
            self.current_deal_index = (self.current_deal_index + 1) % len(DEAL_MESSAGES)
            self.deal_change_time = current_time
            # Create sparkle burst on deal change
            self._create_sparkle_burst()

        # Flash effect (200ms per state)
        if current_time - self.last_flash_time >= FLASH_DURATION_MS / 1000.0:
            self.flash_state = not self.flash_state
            self.last_flash_time = current_time

        # Background with flash
        if self.flash_state:
            self.leds.fill_solid(PROMO_ORANGE)
            self.leds.fade_to_black(150)
        else:
            self.leds.fade_to_black(30)

        # Draw deal banner
        self._draw_deal_banner()

        # Update and draw sparkles
        self._update_sparkles()

        # Add ambient sparkles
        if random.random() < 0.3:
            self._add_sparkle()

        self.deal_hue = (self.deal_hue + FLASH_COLOR_CYCLE_SPEED) % 256
        self.step += 1

    def _create_sparkle_burst(self):
        """Create a burst of sparkles."""
        for _ in range(SPARKLE_DENSITY):
            x = random.randint(0, PANEL_WIDTH - 1)
            y = random.randint(0, PANEL_HEIGHT - 1)
            self.sparkles.append({
                'x': x,
                'y': y,
                'life': random.randint(10, 25),
                'color': random.choice([PROMO_ORANGE, GOLD_ACCENT, ALERT_RED, (255, 255, 255)])
            })

    def _add_sparkle(self):
        """Add a single sparkle."""
        x = random.randint(0, PANEL_WIDTH - 1)
        y = random.randint(0, PANEL_HEIGHT - 1)
        self.sparkles.append({
            'x': x,
            'y': y,
            'life': random.randint(5, 15),
            'color': random.choice([PROMO_ORANGE, GOLD_ACCENT, TECH_BLUE, NEON_CYAN])
        })

    def _update_sparkles(self):
        """Update and draw all sparkles."""
        sparkles_to_remove = []
        for i, sparkle in enumerate(self.sparkles):
            sparkle['life'] -= 1
            if sparkle['life'] <= 0:
                sparkles_to_remove.append(i)
            else:
                # Fade sparkle
                life_ratio = sparkle['life'] / 25.0
                color = sparkle['color']
                faded_color = tuple(int(c * life_ratio) for c in color)
                self.leds.set_led(sparkle['x'], sparkle['y'], faded_color)

        for i in reversed(sparkles_to_remove):
            self.sparkles.pop(i)

    def _draw_deal_banner(self):
        deal = DEAL_MESSAGES[self.current_deal_index]

        # Draw banner border with alternating colors
        banner_color = PROMO_ORANGE if self.flash_state else GOLD_ACCENT

        # Fill banner area with dark background
        for y in range(1, PANEL_HEIGHT - 1):
            for x in range(1, PANEL_WIDTH - 1):
                self.leds.set_led(x, y, (0, 0, 20))

        # Draw animated border
        pulse = beatsin8(10, 150, 255, self.step * 0.1)
        border_color = tuple(int(c * pulse / 255) for c in banner_color)

        for x in range(PANEL_WIDTH):
            self.leds.set_led(x, 0, border_color)
            self.leds.set_led(x, PANEL_HEIGHT - 1, border_color)
        for y in range(PANEL_HEIGHT):
            self.leds.set_led(0, y, border_color)
            self.leds.set_led(PANEL_WIDTH - 1, y, border_color)

        # Draw discount text (top row) - LARGER 5x5 font
        discount_text = deal["discount"]
        text_color = (255, 255, 255) if self.flash_state else GOLD_ACCENT
        start_x = (PANEL_WIDTH - len(discount_text) * 5) // 2
        for i, char in enumerate(discount_text):
            self._draw_char_large(char, start_x + i * 5, 1, text_color)

        # Draw product/service text (middle) - LARGER 5x5 font
        product_text = deal["product"]
        product_color = NEON_CYAN
        start_x = (PANEL_WIDTH - len(product_text) * 5) // 2
        for i, char in enumerate(product_text):
            self._draw_char_large(char, start_x + i * 5, 7, product_color)

        # Draw website PROMINENTLY at bottom - LARGER
        website_text = "baitech.co.ke"
        website_color = ELECTRIC_GREEN if not self.flash_state else GOLD_ACCENT
        start_x = (PANEL_WIDTH - len(website_text) * 4) // 2
        for i, char in enumerate(website_text):
            self._draw_char_medium(char, start_x + i * 4, 12, website_color)

    def _draw_char_large(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw LARGE 5x5 character for main content."""
        large_font = {
            'H': [0b10001, 0b10001, 0b11111, 0b10001, 0b10001],
            'O': [0b01110, 0b10001, 0b10001, 0b10001, 0b01110],
            'T': [0b11111, 0b00100, 0b00100, 0b00100, 0b00100],
            'D': [0b11110, 0b10001, 0b10001, 0b10001, 0b11110],
            'E': [0b11111, 0b10000, 0b11110, 0b10000, 0b11111],
            'A': [0b01110, 0b10001, 0b11111, 0b10001, 0b10001],
            'L': [0b10000, 0b10000, 0b10000, 0b10000, 0b11111],
            '!': [0b00100, 0b00100, 0b00100, 0b00000, 0b00100],
            ' ': [0b00000, 0b00000, 0b00000, 0b00000, 0b00000],
            'S': [0b01111, 0b10000, 0b01110, 0b00001, 0b11110],
            'P': [0b11110, 0b10001, 0b11110, 0b10000, 0b10000],
            'C': [0b01111, 0b10000, 0b10000, 0b10000, 0b01111],
            'I': [0b01110, 0b00100, 0b00100, 0b00100, 0b01110],
            'K': [0b10001, 0b10010, 0b11100, 0b10010, 0b10001],
            'W': [0b10001, 0b10001, 0b10101, 0b11011, 0b10001],
            'M': [0b10001, 0b11011, 0b10101, 0b10001, 0b10001],
            'U': [0b10001, 0b10001, 0b10001, 0b10001, 0b01110],
            'N': [0b10001, 0b11001, 0b10101, 0b10011, 0b10001],
            'Y': [0b10001, 0b01010, 0b00100, 0b00100, 0b00100],
            'G': [0b01111, 0b10000, 0b10111, 0b10001, 0b01110],
            'R': [0b11110, 0b10001, 0b11110, 0b10100, 0b10010],
            '%': [0b10001, 0b00010, 0b00100, 0b01000, 0b10001],
            'V': [0b10001, 0b10001, 0b01010, 0b00100, 0b00100],
            'F': [0b11111, 0b10000, 0b11110, 0b10000, 0b10000],
            '2': [0b01110, 0b10001, 0b00010, 0b00100, 0b11111],
            '5': [0b11111, 0b10000, 0b11110, 0b00001, 0b11110],
            '0': [0b01110, 0b10001, 0b10101, 0b10001, 0b01110],
            '1': [0b00100, 0b01100, 0b00100, 0b00100, 0b01110],
            '3': [0b01110, 0b00001, 0b00110, 0b00001, 0b01110],
            '4': [0b01001, 0b10001, 0b11111, 0b00001, 0b00001],
            '6': [0b01110, 0b10000, 0b11110, 0b10001, 0b01110],
            '7': [0b11111, 0b00001, 0b00010, 0b00100, 0b00100],
            '8': [0b01110, 0b10001, 0b01110, 0b10001, 0b01110],
            '9': [0b01110, 0b10001, 0b01111, 0b00001, 0b01110],
        }

        if c not in large_font:
            return

        char_data = large_font[c]
        for row in range(5):
            row_data = char_data[row]
            for col in range(5):
                if row_data & (1 << (4 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_char_medium(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw medium 4x4 character for website."""
        medium_font = {
            'b': [0b1010, 0b1100, 0b1010, 0b1100],
            'a': [0b1110, 0b1010, 0b1110, 0b0010],
            'i': [0b0100, 0b0100, 0b0100, 0b0100],
            't': [0b1110, 0b0100, 0b0100, 0b0100],
            'e': [0b1110, 0b1100, 0b1000, 0b1110],
            'c': [0b1110, 0b1000, 0b1000, 0b1110],
            'h': [0b1010, 0b1110, 0b1010, 0b1010],
            '.': [0b0000, 0b0000, 0b0000, 0b0100],
            'k': [0b1010, 0b1100, 0b1100, 0b1010],
            'o': [0b1110, 0b1010, 0b1010, 0b1110],
            '/': [0b0010, 0b0010, 0b0100, 0b1000],
        }

        if c not in medium_font:
            return

        char_data = medium_font[c]
        for row in range(4):
            row_data = char_data[row]
            for col in range(4):
                if row_data & (1 << (3 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_char_small(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        small_font = {
            'H': [0b101, 0b111, 0b101],
            'O': [0b111, 0b101, 0b111],
            'T': [0b111, 0b010, 0b010],
            'D': [0b110, 0b101, 0b110],
            'E': [0b111, 0b110, 0b111],
            'A': [0b111, 0b101, 0b111],
            'L': [0b100, 0b100, 0b111],
            '!': [0b010, 0b010, 0b001],
            ' ': [0b000, 0b000, 0b000],
            'S': [0b111, 0b100, 0b011],
            'P': [0b111, 0b101, 0b110],
            'C': [0b111, 0b100, 0b100],
            'I': [0b010, 0b010, 0b010],
            'K': [0b101, 0b110, 0b101],
            '1': [0b110, 0b010, 0b111],
            '2': [0b111, 0b011, 0b111],
            '3': [0b111, 0b011, 0b111],
            '4': [0b101, 0b111, 0b001],
            '5': [0b111, 0b110, 0b111],
            '6': [0b111, 0b110, 0b111],
            '7': [0b111, 0b001, 0b001],
            '8': [0b111, 0b111, 0b111],
            '9': [0b111, 0b111, 0b001],
            '0': [0b111, 0b101, 0b111],
            'R': [0b111, 0b101, 0b111],
            'W': [0b111, 0b111, 0b101],
            'M': [0b111, 0b010, 0b111],
            'U': [0b101, 0b101, 0b111],
            'N': [0b111, 0b011, 0b111],
            'Y': [0b101, 0b010, 0b010],
            'G': [0b111, 0b101, 0b011],
            '%': [0b101, 0b010, 0b101],
            '/': [0b001, 0b010, 0b100],
            ',': [0b000, 0b001, 0b010],
            'F': [0b111, 0b100, 0b100],
            'V': [0b101, 0b101, 0b010],
        }

        if c not in small_font:
            return

        char_data = small_font[c]
        for row in range(3):
            row_data = char_data[row]
            for col in range(3):
                if row_data & (1 << (2 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

# ============================================================================
# SERVICE SHOWCASE PATTERN - Feature Slides (Pattern 4)
# ============================================================================

class ServiceShowcasePattern(Pattern):
    """
    Showcase each service with sliding features - replaces TechWave.
    Displays service name with animated feature highlights.
    Brightness: 50%, Frame interval: 66ms (15 FPS)
    """

    # Feature descriptions for each service
    SERVICE_FEATURES = {
        'CCTV SYSTEMS': ['24/7 SURVEILLANCE', 'REMOTE VIEWING', 'NIGHT VISION'],
        'TV MOUNTING': ['WALL INSTALL', 'CABLE HIDE', 'PERFECT ANGLE'],
        'PC REPAIR': ['FAST DIAGNOSIS', 'VIRUS REMOVAL', 'UPGRADES'],
        'NETWORK SETUP': ['WIFI MESH', 'SECURE CONN', 'FULL COVERAGE'],
        'HOME THEATER': ['SURROUND SOUND', '4K DISPLAY', 'SMART CONTROL'],
        'SOLAR POWER': ['CLEAN ENERGY', 'SAVE COSTS', 'RELIABLE'],
        'PHONE REPAIR': ['SCREEN FIX', 'BATTERY SWAP', 'SAME DAY'],
        'DATA RECOVERY': ['LOST FILES', 'HDD RECOVERY', 'SECURE'],
        'SMART HOME': ['AUTOMATION', 'VOICE CTRL', 'ENERGY SAVE'],
        'IT SUPPORT': ['BUSINESS IT', 'HELP DESK', 'MAINTENANCE'],
        'LED BRANDING': ['CUSTOM ANIM', 'SHOP DISPLAY', 'EYE CATCH'],
    }

    def __init__(self):
        super().__init__("Showcase", BRIGHTNESS_TECHWAVE_PERCENT, FRAME_INTERVAL_SLOW)
        self.current_service = 0
        self.current_feature = 0
        self.feature_scroll_x = PANEL_WIDTH
        self.hold_time = 0
        self.hold_duration = 2.0  # seconds to hold each feature
        self.brightness_scale = 0.50

    def init(self):
        self.current_service = 0
        self.current_feature = 0
        self.feature_scroll_x = PANEL_WIDTH
        self.hold_time = time.time()
        self.leds.clear(DEEP_SPACE)

    def update(self):
        self.leds.clear(DEEP_SPACE)

        service = SERVICES_DATA[self.current_service]
        service_name = service['name']
        service_color = service['color']
        scaled_color = tuple(int(c * self.brightness_scale) for c in service_color)

        # Draw decorative border
        self._draw_border(scaled_color)

        # Draw service name at top (static)
        self._draw_service_name(service_name, scaled_color)

        # Get features for this service
        features = self.SERVICE_FEATURES.get(service_name, ['QUALITY SERVICE', 'EXPERT TEAM', 'FAST DELIVERY'])

        # Scroll feature text
        current_time = time.time()
        if self.feature_scroll_x > 0:
            self.feature_scroll_x -= 0.8
        elif current_time - self.hold_time >= self.hold_duration:
            # Move to next feature
            self.current_feature = (self.current_feature + 1) % len(features)
            self.feature_scroll_x = PANEL_WIDTH
            self.hold_time = current_time

            # If we've shown all features, move to next service
            if self.current_feature == 0:
                self.current_service = (self.current_service + 1) % len(SERVICES_DATA)

        # Draw current feature (scrolling)
        feature_text = features[self.current_feature]
        feature_color = tuple(int(c * self.brightness_scale * 0.8) for c in NEON_CYAN)
        self._draw_feature_text(feature_text, int(self.feature_scroll_x), feature_color)

        # Draw website at bottom
        self._draw_website()

        # Draw feature indicator dots
        self._draw_feature_dots(len(features))

    def _draw_border(self, color: Tuple[int, int, int]):
        """Draw animated border."""
        pulse = beatsin8(15, 100, 200)
        border_color = tuple(int(c * pulse / 255) for c in color)
        for x in range(PANEL_WIDTH):
            self.leds.set_led(x, 0, border_color)
            self.leds.set_led(x, PANEL_HEIGHT - 1, (0, 20, 40))
        for y in range(PANEL_HEIGHT):
            self.leds.set_led(0, y, border_color)
            self.leds.set_led(PANEL_WIDTH - 1, y, border_color)

    def _draw_service_name(self, name: str, color: Tuple[int, int, int]):
        """Draw service name centered at top."""
        text_width = len(name) * 4
        x = (PANEL_WIDTH - text_width) // 2
        self._draw_text_row(name, max(1, x), 2, color)

    def _draw_feature_text(self, text: str, x: int, color: Tuple[int, int, int]):
        """Draw scrolling feature text in middle."""
        self._draw_text_row(text, x, 8, color)

    def _draw_website(self):
        """Draw website at bottom."""
        website = "baitech.co.ke"
        text_width = len(website) * 3
        x = (PANEL_WIDTH - text_width) // 2
        color = tuple(int(c * self.brightness_scale) for c in ELECTRIC_GREEN)
        self._draw_text_small(website, x, 13, color)

    def _draw_feature_dots(self, total: int):
        """Draw dots indicating current feature."""
        dot_y = 15
        start_x = (PANEL_WIDTH - total * 4) // 2
        for i in range(total):
            dot_x = start_x + i * 4
            if i == self.current_feature:
                self.leds.set_led(dot_x, dot_y, NEON_CYAN)
            else:
                self.leds.set_led(dot_x, dot_y, (30, 30, 30))

    def _draw_text_row(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw text using 4x5 font."""
        font = {
            'A': [0b111, 0b101, 0b111, 0b101, 0b101],
            'B': [0b110, 0b101, 0b110, 0b101, 0b110],
            'C': [0b111, 0b100, 0b100, 0b100, 0b111],
            'D': [0b110, 0b101, 0b101, 0b101, 0b110],
            'E': [0b111, 0b100, 0b110, 0b100, 0b111],
            'F': [0b111, 0b100, 0b110, 0b100, 0b100],
            'G': [0b111, 0b100, 0b101, 0b101, 0b111],
            'H': [0b101, 0b101, 0b111, 0b101, 0b101],
            'I': [0b111, 0b010, 0b010, 0b010, 0b111],
            'J': [0b111, 0b001, 0b001, 0b101, 0b110],
            'K': [0b101, 0b110, 0b110, 0b101, 0b101],
            'L': [0b100, 0b100, 0b100, 0b100, 0b111],
            'M': [0b101, 0b111, 0b111, 0b101, 0b101],
            'N': [0b101, 0b111, 0b111, 0b111, 0b101],
            'O': [0b111, 0b101, 0b101, 0b101, 0b111],
            'P': [0b111, 0b101, 0b111, 0b100, 0b100],
            'Q': [0b111, 0b101, 0b101, 0b111, 0b001],
            'R': [0b111, 0b101, 0b111, 0b101, 0b101],
            'S': [0b111, 0b100, 0b111, 0b001, 0b111],
            'T': [0b111, 0b010, 0b010, 0b010, 0b010],
            'U': [0b101, 0b101, 0b101, 0b101, 0b111],
            'V': [0b101, 0b101, 0b101, 0b010, 0b010],
            'W': [0b101, 0b101, 0b111, 0b111, 0b101],
            'X': [0b101, 0b101, 0b010, 0b101, 0b101],
            'Y': [0b101, 0b101, 0b010, 0b010, 0b010],
            'Z': [0b111, 0b001, 0b010, 0b100, 0b111],
            ' ': [0b000, 0b000, 0b000, 0b000, 0b000],
            '/': [0b001, 0b010, 0b100, 0b010, 0b001],
            '7': [0b111, 0b001, 0b010, 0b010, 0b010],
            '4': [0b101, 0b101, 0b111, 0b001, 0b001],
            '/': [0b001, 0b001, 0b010, 0b100, 0b100],
        }

        current_x = x
        for char in text.upper():
            if char in font:
                char_data = font[char]
                for row in range(5):
                    row_data = char_data[row]
                    for col in range(3):
                        if row_data & (1 << (2 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += 4
            else:
                current_x += 4

    def _draw_text_small(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw small text using 3x3 font."""
        font = {
            'B': [0b110, 0b101, 0b110],
            'A': [0b111, 0b101, 0b111],
            'I': [0b111, 0b010, 0b111],
            'T': [0b111, 0b010, 0b010],
            'E': [0b111, 0b110, 0b111],
            'C': [0b111, 0b100, 0b111],
            'H': [0b101, 0b111, 0b101],
            '.': [0b000, 0b000, 0b010],
            'K': [0b101, 0b110, 0b101],
            'O': [0b111, 0b101, 0b111],
            '/': [0b001, 0b010, 0b100],
            'W': [0b111, 0b111, 0b101],
            'M': [0b101, 0b111, 0b101],
        }

        current_x = x
        for char in text.upper():
            if char in font:
                char_data = font[char]
                for row in range(3):
                    row_data = char_data[row]
                    for col in range(3):
                        if row_data & (1 << (2 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += 4
            else:
                current_x += 4


# Legacy alias for backward compatibility
TechWavePattern = ServiceShowcasePattern

# ============================================================================
# LOGO PATTERN - Brand Display with Full-Width Typography
# ============================================================================

# Variable-width pixel-perfect font for BAITECH (fills entire 64px width)
BAITECH_FONT = {
    'B': {'width': 9, 'height': 12, 'data': [
        0b111111100, 0b100000010, 0b100000010, 0b100000010, 0b100000100,
        0b111111100, 0b100000100, 0b100000010, 0b100000010, 0b100000010,
        0b100000010, 0b111111100
    ]},
    'A': {'width': 9, 'height': 12, 'data': [
        0b000010000, 0b000010000, 0b000101000, 0b000101000, 0b001000100,
        0b001000100, 0b010000010, 0b010000010, 0b111111110, 0b100000010,
        0b100000010, 0b100000010
    ]},
    'I': {'width': 4, 'height': 12, 'data': [
        0b1110, 0b0100, 0b0100, 0b0100, 0b0100, 0b0100,
        0b0100, 0b0100, 0b0100, 0b0100, 0b0100, 0b1110
    ]},
    'T': {'width': 9, 'height': 12, 'data': [
        0b111111110, 0b000010000, 0b000010000, 0b000010000, 0b000010000,
        0b000010000, 0b000010000, 0b000010000, 0b000010000, 0b000010000,
        0b000010000, 0b000010000
    ]},
    'E': {'width': 9, 'height': 12, 'data': [
        0b111111110, 0b100000000, 0b100000000, 0b100000000, 0b100000000,
        0b111111100, 0b100000000, 0b100000000, 0b100000000, 0b100000000,
        0b100000000, 0b111111110
    ]},
    'C': {'width': 9, 'height': 12, 'data': [
        0b001111110, 0b010000010, 0b100000000, 0b100000000, 0b100000000,
        0b100000000, 0b100000000, 0b100000000, 0b100000000, 0b100000000,
        0b010000010, 0b001111110
    ]},
    'H': {'width': 9, 'height': 12, 'data': [
        0b100000010, 0b100000010, 0b100000010, 0b100000010, 0b100000010,
        0b111111110, 0b100000010, 0b100000010, 0b100000010, 0b100000010,
        0b100000010, 0b100000010
    ]},
}

# Pre-calculated positions for "BAITECH" - fills entire 64px width
# B(9) + gap(1) + A(9) + gap(1) + I(4) + gap(1) + T(9) + gap(1) + E(9) + gap(1) + C(9) + gap(1) + H(9) = 64
BAITECH_POSITIONS = [
    {'char': 'B', 'x': 0,  'width': 9},
    {'char': 'A', 'x': 10, 'width': 9},
    {'char': 'I', 'x': 20, 'width': 4},
    {'char': 'T', 'x': 25, 'width': 9},
    {'char': 'E', 'x': 35, 'width': 9},
    {'char': 'C', 'x': 45, 'width': 9},
    {'char': 'H', 'x': 55, 'width': 9},
]


class LogoPattern(Pattern):
    """BAITECH logo with letter-by-letter animation - 25% brightness, 15 FPS."""

    def __init__(self):
        super().__init__("Logo", BRIGHTNESS_LOGO_PERCENT, FRAME_INTERVAL_SLOW)
        self.glow_phase = 0
        self.frame_count = 0
        self.logo_y = 1  # Logo at top (12px height, with space for .co.ke below)
        self.website_y = 14  # Website text at bottom
        # Letter-by-letter animation state
        self.letters_revealed = 0  # How many letters are currently shown
        self.letter_reveal_time = 0
        self.letter_reveal_interval = 0.3  # seconds between each letter
        self.animation_complete = False
        self.hold_time = 0
        self.hold_duration = 5.0  # Hold full logo for 5 seconds before restart

    def init(self):
        self.glow_phase = 0
        self.frame_count = 0
        self.letters_revealed = 0
        self.letter_reveal_time = time.time()
        self.animation_complete = False
        self.hold_time = 0
        self.leds.clear(DEEP_SPACE)

    def update(self):
        self.frame_count += 1
        current_time = time.time()

        # Clear and redraw with animation effects
        self.leds.fill_solid(DEEP_SPACE)

        # Draw animated glow background first
        self._draw_glow_background()

        # Handle letter-by-letter animation
        if not self.animation_complete:
            if current_time - self.letter_reveal_time >= self.letter_reveal_interval:
                if self.letters_revealed < len(BAITECH_POSITIONS):
                    self.letters_revealed += 1
                    self.letter_reveal_time = current_time
                else:
                    self.animation_complete = True
                    self.hold_time = current_time
        else:
            # Check if we should restart animation
            if current_time - self.hold_time >= self.hold_duration:
                self.letters_revealed = 0
                self.letter_reveal_time = current_time
                self.animation_complete = False

        # Draw the BAITECH logo with current reveal state
        self._draw_logo()

        # Draw ".co.ke" below the logo
        self._draw_website()

        # Apply breathing pulse
        pulse_value = beatsin8(LOGO_PULSE_BPM, 200, 255, self.glow_phase * 0.08)
        self.leds.nscale8(pulse_value)

        self.glow_phase += 1

    def _draw_logo(self):
        """Draw BAITECH letters one by one."""
        for i, pos in enumerate(BAITECH_POSITIONS):
            if i < self.letters_revealed:
                # This letter should be visible - animate the newest letter
                if i == self.letters_revealed - 1 and not self.animation_complete:
                    # New letter gets a special highlight color
                    highlight = beatsin8(30, 150, 255)
                    color = (0, highlight // 2, highlight)  # Bright cyan flash
                else:
                    color = TECH_BLUE
                self._draw_char(pos['char'], pos['x'], self.logo_y, color)

    def _draw_website(self):
        """Draw .co.ke below the logo."""
        # Only show website after all letters are revealed
        if self.letters_revealed >= len(BAITECH_POSITIONS):
            website = ".co.ke"
            text_width = len(website) * 4
            x = (PANEL_WIDTH - text_width) // 2
            color = NEON_CYAN

            # Pulse effect for website
            pulse = beatsin8(10, 150, 255, self.glow_phase * 0.1)
            pulsed_color = tuple(int(c * pulse / 255) for c in color)

            self._draw_small_text(website, x, self.website_y, pulsed_color)

    def _draw_small_text(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw small text using 3x3 font."""
        font = {
            '.': [0b000, 0b000, 0b010],
            'C': [0b111, 0b100, 0b111],
            'O': [0b111, 0b101, 0b111],
            '/': [0b001, 0b010, 0b100],
            'K': [0b101, 0b110, 0b101],
            'E': [0b111, 0b110, 0b111],
        }

        current_x = x
        for char in text.upper():
            if char in font:
                char_data = font[char]
                for row in range(3):
                    row_data = char_data[row]
                    for col in range(3):
                        if row_data & (1 << (2 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += 4
            else:
                current_x += 4

    def _draw_char(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw a single character using the pixel-perfect font."""
        if c not in BAITECH_FONT:
            return

        char_data = BAITECH_FONT[c]
        width = char_data['width']
        height = char_data['height']
        data = char_data['data']

        for row in range(height):
            row_bits = data[row]
            for col in range(width):
                # Check if bit is set (MSB first)
                if row_bits & (1 << (width - 1 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_glow_background(self):
        """Draw animated glow effect behind the logo."""
        # Subtle horizontal gradient bars
        glow_intensity = beatsin8(LOGO_PULSE_BPM, 5, 15, self.glow_phase * 0.05)

        # Draw faint glow lines at top and bottom
        for x in range(PANEL_WIDTH):
            # Top glow line (row 0)
            intensity = glow_intensity + int(5 * math.sin(x * 0.1 + self.glow_phase * 0.02))
            self.leds.set_led(x, 0, (0, intensity // 2, intensity))

        # Corner accents
        corner_glow = beatsin8(LOGO_PULSE_BPM * 2, 10, 30, self.glow_phase * 0.1)

        # Top-left corner
        for i in range(4):
            for j in range(4):
                dist = i + j
                if dist < 4:
                    intensity = corner_glow // (dist + 1)
                    self.leds.set_led(i, j, (0, intensity, intensity))

        # Top-right corner
        for i in range(4):
            for j in range(4):
                dist = i + j
                if dist < 4:
                    intensity = corner_glow // (dist + 1)
                    self.leds.set_led(PANEL_WIDTH - 1 - i, j, (0, intensity, intensity))

# ============================================================================
# THANK YOU PATTERN - Slow One-Time Animation (Pattern 6)
# ============================================================================

class ConfettiPattern(Pattern):
    """
    Slow one-time "THANK YOU" animation with gentle particle effects.
    Brightness: 55%, Frame interval: 66ms (15 FPS) - slow and elegant.
    """

    # Brand color palette for confetti
    BRAND_COLORS = [
        TECH_BLUE,       # (0, 100, 255)
        NEON_CYAN,       # (0, 220, 220)
        ELECTRIC_GREEN,  # (0, 255, 100)
        GOLD_ACCENT,     # (255, 200, 50)
    ]

    def __init__(self):
        super().__init__("ThankYou", BRIGHTNESS_CONFETTI_PERCENT, FRAME_INTERVAL_SLOW)
        self.particles: List[dict] = []
        self.center_x = PANEL_WIDTH // 2
        self.center_y = PANEL_HEIGHT // 2
        self.animation_phase = 0  # 0: fade in, 1: hold, 2: fade out, 3: restart
        self.phase_start_time = 0
        self.letters_revealed = 0
        self.letter_reveal_time = 0
        self.brightness_scale = 0.55

    def init(self):
        self.particles = []
        self.animation_phase = 0
        self.phase_start_time = time.time()
        self.letters_revealed = 0
        self.letter_reveal_time = time.time()
        self.leds.clear(DEEP_SPACE)

    def update(self):
        current_time = time.time()
        self.leds.fade_to_black(20)

        # Phase 0: Fade in and reveal letters one by one
        if self.animation_phase == 0:
            # Reveal letters slowly (0.5 seconds per letter)
            if current_time - self.letter_reveal_time >= 0.5:
                if self.letters_revealed < 10:  # "THANK YOU!" = 10 characters
                    self.letters_revealed += 1
                    self.letter_reveal_time = current_time
                    # Add a few particles for each letter
                    self._add_gentle_particles(5)
                else:
                    self.animation_phase = 1
                    self.phase_start_time = current_time

        # Phase 1: Hold the message
        elif self.animation_phase == 1:
            if current_time - self.phase_start_time >= 4.0:  # Hold for 4 seconds
                self.animation_phase = 2
                self.phase_start_time = current_time

        # Phase 2: Fade out
        elif self.animation_phase == 2:
            fade_progress = (current_time - self.phase_start_time) / 2.0  # 2 second fade
            if fade_progress >= 1.0:
                self.animation_phase = 3
                self.phase_start_time = current_time

        # Phase 3: Wait then restart
        elif self.animation_phase == 3:
            if current_time - self.phase_start_time >= 1.0:
                self.letters_revealed = 0
                self.letter_reveal_time = current_time
                self.animation_phase = 0
                self.particles = []

        # Update and draw particles
        self._update_particles()

        # Draw THANK YOU message
        self._draw_thank_you()

        # Draw website at bottom during hold phase
        if self.animation_phase >= 1:
            self._draw_website()

    def _add_gentle_particles(self, count: int):
        """Add gentle floating particles."""
        for _ in range(count):
            x = random.randint(0, PANEL_WIDTH - 1)
            y = random.randint(0, PANEL_HEIGHT - 1)
            self.particles.append({
                'x': float(x),
                'y': float(y),
                'vx': random.uniform(-0.3, 0.3),
                'vy': random.uniform(-0.5, -0.1),  # Float upward
                'color': random.choice(self.BRAND_COLORS),
                'life': random.randint(40, 80),
                'max_life': 80
            })

    def _update_particles(self):
        """Update and draw particles."""
        particles_to_remove = []
        for i, particle in enumerate(self.particles):
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['life'] -= 1

            if particle['life'] <= 0 or particle['y'] < 0:
                particles_to_remove.append(i)
            else:
                life_ratio = particle['life'] / particle['max_life']
                color = particle['color']
                faded_color = tuple(int(c * life_ratio * self.brightness_scale) for c in color)

                x = int(particle['x'])
                y = int(particle['y'])

                if 0 <= x < PANEL_WIDTH and 0 <= y < PANEL_HEIGHT:
                    self.leds.set_led(x, y, faded_color)

        for i in reversed(particles_to_remove):
            if i < len(self.particles):
                self.particles.pop(i)

    def _draw_thank_you(self):
        """Draw THANK YOU! with letter-by-letter reveal."""
        text = "THANK YOU!"
        start_x = (PANEL_WIDTH - len(text) * 5) // 2
        y = 5

        # Calculate fade for phase 2
        alpha = 1.0
        if self.animation_phase == 2:
            current_time = time.time()
            alpha = max(0, 1.0 - (current_time - self.phase_start_time) / 2.0)

        for i, char in enumerate(text):
            if i < self.letters_revealed:
                # Color based on position - rainbow effect
                hue_offset = i * 25
                char_color = self._get_rainbow_color(hue_offset)
                char_color = tuple(int(c * alpha) for c in char_color)
                self._draw_char_5x5(char, start_x + i * 6, y, char_color)

    def _get_rainbow_color(self, offset: int) -> Tuple[int, int, int]:
        """Get a color from brand palette based on offset."""
        colors = [TECH_BLUE, NEON_CYAN, ELECTRIC_GREEN, GOLD_ACCENT]
        return colors[offset % len(colors)]

    def _draw_website(self):
        """Draw website at bottom."""
        website = "baitech.co.ke"
        text_width = len(website) * 3
        x = (PANEL_WIDTH - text_width) // 2
        y = 13

        alpha = 1.0
        if self.animation_phase == 2:
            current_time = time.time()
            alpha = max(0, 1.0 - (current_time - self.phase_start_time) / 2.0)

        color = tuple(int(c * alpha * self.brightness_scale) for c in NEON_CYAN)
        self._draw_small_text(website, x, y, color)

    def _draw_char_5x5(self, c: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw a 5x5 character."""
        font = {
            'T': [0b11111, 0b00100, 0b00100, 0b00100, 0b00100],
            'H': [0b10001, 0b10001, 0b11111, 0b10001, 0b10001],
            'A': [0b01110, 0b10001, 0b11111, 0b10001, 0b10001],
            'N': [0b10001, 0b11001, 0b10101, 0b10011, 0b10001],
            'K': [0b10011, 0b10101, 0b11000, 0b10101, 0b10011],
            ' ': [0b00000, 0b00000, 0b00000, 0b00000, 0b00000],
            'Y': [0b10001, 0b01010, 0b00100, 0b00100, 0b00100],
            'O': [0b01110, 0b10001, 0b10001, 0b10001, 0b01110],
            'U': [0b10001, 0b10001, 0b10001, 0b10001, 0b01110],
            '!': [0b00100, 0b00100, 0b00100, 0b00000, 0b00100],
        }

        if c not in font:
            return

        char_data = font[c]
        for row in range(5):
            row_data = char_data[row]
            for col in range(5):
                if row_data & (1 << (4 - col)):
                    px, py = x + col, y + row
                    if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                        self.leds.set_led(px, py, color)

    def _draw_small_text(self, text: str, x: int, y: int, color: Tuple[int, int, int]):
        """Draw small text using 3x3 font."""
        font = {
            'B': [0b110, 0b101, 0b110],
            'A': [0b111, 0b101, 0b111],
            'I': [0b111, 0b010, 0b111],
            'T': [0b111, 0b010, 0b010],
            'E': [0b111, 0b110, 0b111],
            'C': [0b111, 0b100, 0b111],
            'H': [0b101, 0b111, 0b101],
            '.': [0b000, 0b000, 0b010],
            'K': [0b101, 0b110, 0b101],
            'O': [0b111, 0b101, 0b111],
            '/': [0b001, 0b010, 0b100],
            'W': [0b111, 0b111, 0b101],
            'M': [0b101, 0b111, 0b101],
        }

        current_x = x
        for char in text.upper():
            if char in font:
                char_data = font[char]
                for row in range(3):
                    row_data = char_data[row]
                    for col in range(3):
                        if row_data & (1 << (2 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < PANEL_WIDTH and 0 <= py < PANEL_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += 4
            else:
                current_x += 4

# ============================================================================
# SIMULATOR CLASS
# ============================================================================

class BaitechSimulator:
    """Main simulator class that handles rendering and user input."""

    def __init__(self):
        pygame.init()

        # Create window
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)

        # Create patterns (6 total per BRAND_DESIGN_SPEC.md)
        self.patterns = [
            ServicesGridPattern(),  # 1. Services Grid (30% brightness, 15 FPS) - Shows all 11 services
            ServicesPattern(),      # 2. Services Scroll (45% brightness, 30 FPS) - Scrolling services
            PromoPattern(),         # 3. Promo Flash (65% brightness, 40 FPS)
            TechWavePattern(),      # 4. TechWave (50% brightness, 30 FPS)
            LogoPattern(),          # 5. Logo Pulse (25% brightness, 15 FPS)
            ConfettiPattern()       # 6. Confetti Burst (55% brightness, 40 FPS)
        ]

        self.current_pattern_index = 0
        self.current_pattern = self.patterns[0]
        self.current_pattern.init()

        # Timing
        self.last_frame_time = time.time()
        self.running = True
        self.clock = pygame.time.Clock()

        # Display options
        self.show_fps = True
        self.show_brightness = True
        self.auto_cycle = True
        self.last_pattern_change = time.time()
        self.auto_cycle_interval = 10  # seconds for demo

        # Transition state
        self.transitioning = False
        self.transition_progress = 0.0
        self.transition_start_time = 0
        self.transition_duration = 0.5
        self.old_buffer = None
        self.next_pattern = None

        # Font for UI
        self.font = pygame.font.Font(None, 24)

    def set_pattern(self, index: int, with_transition: bool = True):
        if index < 0 or index >= len(self.patterns):
            return

        if with_transition and self.current_pattern:
            self.start_transition(self.patterns[index])
        else:
            self.current_pattern_index = index
            self.current_pattern = self.patterns[index]
            self.current_pattern.init()

    def start_transition(self, pattern: Pattern):
        self.old_buffer = self.current_pattern.leds.copy()
        self.next_pattern = pattern
        self.next_pattern.init()
        self.transitioning = True
        self.transition_progress = 0.0
        self.transition_start_time = time.time()

    def update_transition(self):
        elapsed = time.time() - self.transition_start_time
        self.transition_progress = min(elapsed / self.transition_duration, 1.0)

        if self.transition_progress >= 1.0:
            self.current_pattern = self.next_pattern
            self.current_pattern_index = self.patterns.index(self.next_pattern)
            self.transitioning = False
            self.next_pattern = None
            self.last_pattern_change = time.time()

    def cycle_pattern(self):
        next_index = (self.current_pattern_index + 1) % len(self.patterns)
        self.set_pattern(next_index)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.cycle_pattern()
                elif event.key == pygame.K_1:
                    self.set_pattern(0)
                elif event.key == pygame.K_2:
                    self.set_pattern(1)
                elif event.key == pygame.K_3:
                    self.set_pattern(2)
                elif event.key == pygame.K_4:
                    self.set_pattern(3)
                elif event.key == pygame.K_5:
                    self.set_pattern(4)
                elif event.key == pygame.K_6:
                    self.set_pattern(5)
                elif event.key == pygame.K_f:
                    self.show_fps = not self.show_fps
                elif event.key == pygame.K_b:
                    self.show_brightness = not self.show_brightness
                elif event.key == pygame.K_a:
                    self.auto_cycle = not self.auto_cycle

    def update(self):
        current_time = time.time()

        # Auto-cycle patterns
        if self.auto_cycle and not self.transitioning:
            if current_time - self.last_pattern_change >= self.auto_cycle_interval:
                self.cycle_pattern()

        if self.transitioning:
            self.update_transition()
            if self.next_pattern:
                self.next_pattern.update()
        else:
            elapsed = current_time - self.last_frame_time
            frame_interval = self.current_pattern.frame_interval / 1000.0

            if elapsed >= frame_interval:
                self.current_pattern.update()
                self.last_frame_time = current_time

    def render(self):
        self.screen.fill((20, 20, 20))

        if self.transitioning and self.next_pattern:
            blend_amount = int(self.transition_progress * 255)
            self.render_blended(blend_amount)
        else:
            self.render_buffer(self.current_pattern.leds)

        self.render_ui()
        pygame.display.flip()

    def render_buffer(self, buffer: LEDBuffer):
        for index in range(NUM_LEDS):
            y = index // PANEL_WIDTH
            x = index % PANEL_WIDTH

            if y % 2 == 1:
                x = PANEL_WIDTH - 1 - x

            color = buffer.get_render_color(index)

            rect = pygame.Rect(
                x * PIXEL_SIZE,
                y * PIXEL_SIZE,
                PIXEL_SIZE - 1,
                PIXEL_SIZE - 1
            )
            pygame.draw.rect(self.screen, color, rect)

    def render_blended(self, blend_amount: int):
        for index in range(NUM_LEDS):
            y = index // PANEL_WIDTH
            x = index % PANEL_WIDTH

            if y % 2 == 1:
                x = PANEL_WIDTH - 1 - x

            old_color = self.old_buffer.leds[index] if self.old_buffer else (0, 0, 0)
            new_color = self.next_pattern.leds.leds[index]

            blended = blend_colors(old_color, new_color, blend_amount)

            brightness = lerp8by8(
                self.old_buffer.brightness if self.old_buffer else BRIGHTNESS_MAX,
                self.next_pattern.leds.brightness,
                blend_amount
            )
            scale = brightness / 255.0
            # Clamp color values to valid range
            color = (
                max(0, min(255, int(blended[0] * scale))),
                max(0, min(255, int(blended[1] * scale))),
                max(0, min(255, int(blended[2] * scale)))
            )

            rect = pygame.Rect(
                x * PIXEL_SIZE,
                y * PIXEL_SIZE,
                PIXEL_SIZE - 1,
                PIXEL_SIZE - 1
            )
            pygame.draw.rect(self.screen, color, rect)

    def render_ui(self):
        # Pattern name
        name_text = f"Pattern: {self.current_pattern.name}"
        name_surface = self.font.render(name_text, True, (255, 255, 255))
        self.screen.blit(name_surface, (5, 5))

        # Mode number
        mode_text = f"Mode: {self.current_pattern_index + 1}/{len(self.patterns)}"
        mode_surface = self.font.render(mode_text, True, (255, 255, 255))
        self.screen.blit(mode_surface, (5, 25))

        # Brightness
        if self.show_brightness:
            bright_text = f"Brightness: {self.current_pattern.target_brightness}/255"
            bright_surface = self.font.render(bright_text, True, (255, 255, 255))
            self.screen.blit(bright_surface, (5, 45))

        # FPS
        if self.show_fps:
            fps_text = f"FPS: {int(self.clock.get_fps())}"
            fps_surface = self.font.render(fps_text, True, (255, 255, 255))
            self.screen.blit(fps_surface, (5, 65))

        # Auto-cycle status
        auto_text = f"Auto-cycle: {'ON' if self.auto_cycle else 'OFF'}"
        auto_surface = self.font.render(auto_text, True, (0, 255, 0) if self.auto_cycle else (255, 100, 100))
        self.screen.blit(auto_surface, (5, 85))

        # Transition indicator
        if self.transitioning:
            trans_text = "Transitioning..."
            trans_surface = self.font.render(trans_text, True, (255, 255, 0))
            self.screen.blit(trans_surface, (5, 105))

        # Controls help (bottom)
        help_text = "1-6: Pattern | Space: Next | A: Auto | F: FPS | B: Brightness | Q: Quit"
        help_surface = self.font.render(help_text, True, (150, 150, 150))
        self.screen.blit(help_surface, (5, WINDOW_HEIGHT - 20))

    def run(self):
        print("=" * 60)
        print("  BAITECH LED BRANDING SIMULATOR")
        print("  Premium Electronics & Tech Services - Nairobi, Kenya")
        print("=" * 60)
        print()
        print("Controls:")
        print("  1-6    - Switch patterns directly")
        print("  Space  - Next pattern")
        print("  A      - Toggle auto-cycle")
        print("  F      - Toggle FPS display")
        print("  B      - Toggle brightness display")
        print("  Q/ESC  - Quit")
        print()
        print("Patterns:")
        print("  1. ServicesGrid - Services Grid (30% brightness, 15 FPS)")
        print("  2. Services     - Services Scroll (45% brightness, 30 FPS)")
        print("  3. Promo        - Promo Flash (65% brightness, 40 FPS)")
        print("  4. TechWave     - TechWave (50% brightness, 30 FPS)")
        print("  5. Logo         - Logo Pulse (25% brightness, 15 FPS)")
        print("  6. Confetti     - Confetti Burst (55% brightness, 40 FPS)")
        print()

        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)

        pygame.quit()

# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    simulator = BaitechSimulator()
    simulator.run()

if __name__ == "__main__":
    main()
