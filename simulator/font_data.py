"""
BAITECH LED Matrix Font Data
============================

Pixel-perfect font definitions for 64x16 LED matrix display.
Each character is optimized for maximum visibility and readability.

Author: BAITECH Branding Team
Version: 1.0
"""

# Character dimensions and pixel data
# Data format: list of integers where each integer represents a row
# Bits are read MSB-first (left to right)

BAITECH_FONT = {
    'B': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111100,  # Row 0:  Top bar with serif
            0b100000010,  # Row 1:  Upper left vertical
            0b100000010,  # Row 2
            0b100000010,  # Row 3
            0b100000100,  # Row 4:  Upper bowl right edge
            0b111111100,  # Row 5:  Middle bar
            0b100000100,  # Row 6:  Lower bowl right edge
            0b100000010,  # Row 7
            0b100000010,  # Row 8
            0b100000010,  # Row 9
            0b100000010,  # Row 10: Lower left vertical
            0b111111100,  # Row 11: Bottom bar
        ],
        'description': 'Bold B with two bowls, left-aligned spine'
    },

    'A': {
        'width': 9,
        'height': 12,
        'data': [
            0b000010000,  # Row 0:  Apex (peak)
            0b000010000,  # Row 1
            0b000101000,  # Row 2:  Spreading from apex
            0b000101000,  # Row 3
            0b001000100,  # Row 4
            0b001000100,  # Row 5
            0b010000010,  # Row 6:  Legs spreading
            0b010000010,  # Row 7
            0b111111110,  # Row 8:  Crossbar
            0b100000010,  # Row 9:  Base legs
            0b100000010,  # Row 10
            0b100000010,  # Row 11
        ],
        'description': 'Triangular A with centered crossbar'
    },

    'I': {
        'width': 4,
        'height': 12,
        'data': [
            0b1110,  # Row 0:  Top serif
            0b0100,  # Row 1:  Centered stem
            0b0100,  # Row 2
            0b0100,  # Row 3
            0b0100,  # Row 4
            0b0100,  # Row 5
            0b0100,  # Row 6
            0b0100,  # Row 7
            0b0100,  # Row 8
            0b0100,  # Row 9
            0b0100,  # Row 10
            0b1110,  # Row 11: Bottom serif
        ],
        'description': 'Narrow I with serifs, minimal width'
    },

    'T': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111110,  # Row 0:  Full top bar
            0b000010000,  # Row 1:  Centered stem
            0b000010000,  # Row 2
            0b000010000,  # Row 3
            0b000010000,  # Row 4
            0b000010000,  # Row 5
            0b000010000,  # Row 6
            0b000010000,  # Row 7
            0b000010000,  # Row 8
            0b000010000,  # Row 9
            0b000010000,  # Row 10
            0b000010000,  # Row 11
        ],
        'description': 'T with full-width top bar and centered stem'
    },

    'E': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111110,  # Row 0:  Top bar
            0b100000000,  # Row 1:  Left spine
            0b100000000,  # Row 2
            0b100000000,  # Row 3
            0b100000000,  # Row 4
            0b111111100,  # Row 5:  Middle bar (shorter)
            0b100000000,  # Row 6
            0b100000000,  # Row 7
            0b100000000,  # Row 8
            0b100000000,  # Row 9
            0b100000000,  # Row 10
            0b111111110,  # Row 11: Bottom bar
        ],
        'description': 'E with three horizontal bars, classic form'
    },

    'C': {
        'width': 9,
        'height': 12,
        'data': [
            0b001111110,  # Row 0:  Top curve (open left)
            0b010000010,  # Row 1:  Top corners
            0b100000000,  # Row 2:  Left spine
            0b100000000,  # Row 3
            0b100000000,  # Row 4
            0b100000000,  # Row 5
            0b100000000,  # Row 6
            0b100000000,  # Row 7
            0b100000000,  # Row 8
            0b100000000,  # Row 9
            0b010000010,  # Row 10: Bottom corners
            0b001111110,  # Row 11: Bottom curve
        ],
        'description': 'C with curved terminals, open right side'
    },

    'H': {
        'width': 9,
        'height': 12,
        'data': [
            0b100000010,  # Row 0:  Two vertical stems
            0b100000010,  # Row 1
            0b100000010,  # Row 2
            0b100000010,  # Row 3
            0b100000010,  # Row 4
            0b111111110,  # Row 5:  Crossbar connecting stems
            0b100000010,  # Row 6
            0b100000010,  # Row 7
            0b100000010,  # Row 8
            0b100000010,  # Row 9
            0b100000010,  # Row 10
            0b100000010,  # Row 11
        ],
        'description': 'H with centered crossbar, two equal stems'
    },
}

# Pre-calculated positions for "BAITECH" centered in 64px width
# With 1px spacing between characters
BAITECH_POSITIONS = [
    {'char': 'B', 'x': 0,  'width': 9},
    {'char': 'A', 'x': 10, 'width': 9},
    {'char': 'I', 'x': 20, 'width': 4},
    {'char': 'T', 'x': 25, 'width': 9},
    {'char': 'E', 'x': 35, 'width': 9},
    {'char': 'C', 'x': 45, 'width': 9},
    {'char': 'H', 'x': 55, 'width': 9},
    # Total width used: 55 + 9 = 64 pixels (perfect fit)
]

# Color definitions for BAITECH branding
COLORS = {
    'baitech_blue': (0, 100, 255),      # #0064FF - Primary
    'electric_cyan': (0, 255, 255),     # #00FFFF - Accent
    'pure_white': (255, 255, 255),      # #FFFFFF - High visibility
    'amber_gold': (255, 180, 0),        # #FFB400 - Warm accent
    'deep_red': (255, 50, 50),          # #FF3232 - Alert
    'off': (0, 0, 0),                   # #000000 - LED off
}


def get_char_bitmap(char):
    """
    Get the bitmap data for a single character.

    Args:
        char: Single character string (case-insensitive)

    Returns:
        dict with 'width', 'height', and 'data' keys, or None if not found
    """
    return BAITECH_FONT.get(char.upper())


def get_row_bits(char, row):
    """
    Get the bit pattern for a specific row of a character.

    Args:
        char: Single character string
        row: Row index (0 to height-1)

    Returns:
        int: Bit pattern for that row, or 0 if invalid
    """
    char_data = get_char_bitmap(char)
    if char_data and 0 <= row < char_data['height']:
        return char_data['data'][row]
    return 0


def calculate_text_width(text):
    """
    Calculate total pixel width needed for text with 1px spacing.

    Args:
        text: String to measure

    Returns:
        int: Total width in pixels
    """
    total = 0
    for i, char in enumerate(text.upper()):
        if char in BAITECH_FONT:
            total += BAITECH_FONT[char]['width']
            if i < len(text) - 1:  # Add spacing except after last char
                total += 1
    return total


def validate_font():
    """
    Validate all font characters have consistent properties.

    Returns:
        bool: True if all valid
    """
    for char, data in BAITECH_FONT.items():
        # Check data length matches height
        if len(data['data']) != data['height']:
            print(f"ERROR: {char} data rows != height")
            return False

        # Check no row exceeds width
        max_val = (1 << data['width']) - 1
        for row in data['data']:
            if row > max_val:
                print(f"ERROR: {char} has row exceeding width")
                return False

    print("Font validation passed!")
    return True


if __name__ == "__main__":
    # Test the font data
    print("BAITECH Font Data Test")
    print("=" * 50)

    # Validate
    validate_font()

    # Show dimensions
    print(f"\nText 'BAITECH' width: {calculate_text_width('BAITECH')} pixels")

    # Print ASCII preview of each character
    print("\nCharacter Previews:")
    for char in "BAITECH":
        data = get_char_bitmap(char)
        if data:
            print(f"\n{char} ({data['width']}x{data['height']}):")
            for row_bits in data['data']:
                row_str = ""
                for i in range(data['width'] - 1, -1, -1):
                    row_str += "#" if (row_bits >> i) & 1 else "."
                print(f"  {row_str}")
