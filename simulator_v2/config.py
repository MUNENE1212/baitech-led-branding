"""
BAITECH LED Matrix Simulator V2 - Configuration
================================================

All configuration constants for the LED simulator.
Matches Wokwi hardware implementation exactly.

Hardware: 4 chained 16x16 matrices = 64x16 = 1024 LEDs
Coordinate System: Row-major progressive (NOT serpentine)
"""

from typing import Dict, List, Tuple

# =============================================================================
# HARDWARE DIMENSIONS
# =============================================================================

MATRIX_WIDTH = 64
MATRIX_HEIGHT = 16
NUM_LEDS = MATRIX_WIDTH * MATRIX_HEIGHT  # 1024

# Single matrix dimensions (for coordinate mapping)
SINGLE_MATRIX_WIDTH = 16
LEDS_PER_MATRIX = 256  # 16 * 16

# =============================================================================
# SIMULATOR DISPLAY SETTINGS
# =============================================================================

PIXEL_SIZE = 10  # Each LED rendered as 10x10 square
WINDOW_WIDTH = MATRIX_WIDTH * PIXEL_SIZE  # 640
WINDOW_HEIGHT = MATRIX_HEIGHT * PIXEL_SIZE  # 160
WINDOW_TITLE = "BAITECH LED Simulator V2 - Clean Typography"

# =============================================================================
# BAITECH BRAND COLORS
# =============================================================================

COLORS: Dict[str, Tuple[int, int, int]] = {
    # Primary brand colors
    "TECH_BLUE": (0, 100, 255),
    "NEON_CYAN": (0, 220, 220),
    "ELECTRIC_GREEN": (0, 255, 100),
    "PROMO_ORANGE": (255, 150, 0),
    "GOLD_ACCENT": (255, 200, 50),
    "ALERT_RED": (255, 50, 50),
    "DEEP_SPACE": (2, 5, 15),
    "DIM_WHITE": (100, 100, 120),
    # Vivid variants for better visibility
    "VIVID_CYAN": (0, 255, 255),
    "VIVID_MAGENTA": (255, 0, 255),
    "VIVID_LIME": (128, 255, 0),
    "VIVID_ORANGE": (255, 128, 0),
    "VIVID_GOLD": (255, 215, 0),
    "VIVID_RED": (255, 50, 50),
    "SOFT_WHITE": (200, 200, 220),
    # Off state
    "OFF": (0, 0, 0),
}

# =============================================================================
# SERVICE CATEGORY COLORS (11 Services)
# =============================================================================

SERVICE_COLORS: Dict[str, Tuple[int, int, int]] = {
    "SECURITY": (0, 120, 255),      # Alert Blue - CCTV (brighter)
    "ENTERTAIN": (255, 215, 0),     # Vivid Gold - TV Mounting, Theater
    "COMPUTER": (0, 255, 255),      # Vivid Cyan - PC Repair, Data, IT
    "NETWORK": (0, 255, 220),       # Network Teal - Network
    "SOLAR": (128, 255, 0),         # Vivid Lime - Solar
    "MOBILE": (255, 180, 0),        # Vivid Orange - Phone Repair
    "SMART": (180, 100, 255),       # Smart Purple - Smart Home
    "LED_BRAND": (255, 0, 255),     # Vivid Magenta - LED Branding (special!)
}

# =============================================================================
# SERVICES DATA - All 11 Services
# =============================================================================

SERVICES: List[Dict] = [
    {"id": 1, "name": "CCTV SYSTEMS", "color": SERVICE_COLORS["SECURITY"], "special": False},
    {"id": 2, "name": "TV MOUNTING", "color": SERVICE_COLORS["ENTERTAIN"], "special": False},
    {"id": 3, "name": "PC REPAIR", "color": SERVICE_COLORS["COMPUTER"], "special": False},
    {"id": 4, "name": "NETWORK SETUP", "color": SERVICE_COLORS["NETWORK"], "special": False},
    {"id": 5, "name": "HOME THEATER", "color": SERVICE_COLORS["ENTERTAIN"], "special": False},
    {"id": 6, "name": "SOLAR POWER", "color": SERVICE_COLORS["SOLAR"], "special": False},
    {"id": 7, "name": "PHONE REPAIR", "color": SERVICE_COLORS["MOBILE"], "special": False},
    {"id": 8, "name": "DATA RECOVERY", "color": SERVICE_COLORS["COMPUTER"], "special": False},
    {"id": 9, "name": "SMART HOME", "color": SERVICE_COLORS["SMART"], "special": False},
    {"id": 10, "name": "IT SUPPORT", "color": SERVICE_COLORS["COMPUTER"], "special": False},
    {"id": 11, "name": "LED BRANDING", "color": SERVICE_COLORS["LED_BRAND"], "special": True},
]

# Service features for showcase pattern
SERVICE_FEATURES: Dict[str, str] = {
    "CCTV SYSTEMS": "24/7 SURVEILLANCE",
    "TV MOUNTING": "WALL INSTALL",
    "PC REPAIR": "FAST DIAGNOSIS",
    "NETWORK SETUP": "WIFI MESH",
    "HOME THEATER": "SURROUND SOUND",
    "SOLAR POWER": "CLEAN ENERGY",
    "PHONE REPAIR": "SCREEN FIX",
    "DATA RECOVERY": "LOST FILES",
    "SMART HOME": "AUTOMATION",
    "IT SUPPORT": "BUSINESS IT",
    "LED BRANDING": "CUSTOM ANIM",
}

# Promo deals
DEAL_MESSAGES: List[Dict] = [
    {"discount": "25% OFF!", "product": "SMART WATCH"},
    {"discount": "HOT DEAL!", "product": "TV MOUNTING"},
    {"discount": "SPECIAL!", "product": "CCTV SYSTEMS"},
    {"discount": "LIMITED!", "product": "COMPUTER REPAIR"},
]

# =============================================================================
# SCROLL TIMING CONSTANTS (From Wokwi)
# =============================================================================

SCROLL_SPEED = 1.8  # Pixels per frame
SCROLL_PAUSE_MS = 250  # Pause at edges in ms
TEXT_MARGIN = 4  # Horizontal margins

# =============================================================================
# TIMING CONSTANTS - From Wokwi Implementation
# =============================================================================

TIMING: Dict[str, float] = {
    # General display timing
    "SERVICE_DISPLAY_MS": 400,      # Time each service visible
    "TRANSITION_MS": 50,            # Flash transition time
    "PROMO_DISPLAY_MS": 1500,       # Promo item display time

    # Typewriter settings
    "TYPE_CHAR_DELAY": 25,          # 25ms per character
    "TYPE_HOLD_TIME": 800,          # Hold full text for 800ms
    "CURSOR_BLINK_RATE": 200,       # Cursor blink every 200ms

    # Horizontal scroll settings
    "SCROLL_SPEED": 1.8,            # Pixels per frame
    "SCROLL_PAUSE": 250,            # Pause at edges (ms)

    # Pattern-specific timing
    "P1_SERVICE_MS": 1100,          # Pattern 1: Show each service for 1.1s
    "P2_SERVICE_MS": 1800,          # Pattern 2: Service display time
    "P3_PROMO_MS": 1800,            # Pattern 3: Promo display time
    "P4_SERVICE_MS": 1800,          # Pattern 4: Service showcase time
    "P5_FORM_SPEED": 0.028,         # Pattern 5: Logo formation speed
    "P6_REVEAL_SPEED": 100,         # Pattern 6: Letter reveal speed (ms)

    # Display margins
    "TEXT_MARGIN_LEFT": 4,
    "TEXT_MARGIN_RIGHT": 4,
    "LETTER_SPACING": 1,

    # Auto-cycle interval
    "AUTO_CYCLE_INTERVAL": 7000,    # 7 seconds between patterns
}

# =============================================================================
# LAYOUT CONSTANTS
# =============================================================================

# 8+8 layout for all patterns (top 8 pixels, bottom 8 pixels)
TOP_ROW_Y = 0       # Service name row
BOTTOM_ROW_Y = 8    # Website/feature row

# Website reference
WEBSITE = "baitech.co.ke"

# =============================================================================
# BRIGHTNESS SETTINGS
# =============================================================================

BRIGHTNESS_MAX = 255

# Brightness percentages by pattern (matching Wokwi)
BRIGHTNESS_PERCENT = {
    "PATTERN_1": 50,    # Services Showcase
    "PATTERN_2": 70,    # Services (typewriter)
    "PATTERN_3": 85,    # Promo
    "PATTERN_4": 70,    # Showcase
    "PATTERN_5": 50,    # Logo
    "PATTERN_6": 70,    # Thank You
}
