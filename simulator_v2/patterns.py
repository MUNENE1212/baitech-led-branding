"""
BAITECH LED Matrix Simulator V2 - Patterns
===========================================

All 6 pattern classes matching Wokwi implementation.

Pattern 1: Services Showcase - Slide-in with random service selection
Pattern 2: Services - Typewriter effect with cursor
Pattern 3: Promo - Service + deal cycling
Pattern 4: Showcase - Scrolling title + feature
Pattern 5: Logo - BAITECH.co.ke stacked layout
Pattern 6: Thank You - Letter-by-letter reveal

Design Philosophy: Clean, sharp, readable - NO shadows/glows/decorations
"""

import time
import random
import math
from abc import ABC, abstractmethod
from typing import Tuple, List, Dict, Optional

from .led_buffer import LEDBuffer, xy_to_index
from .config import (
    MATRIX_WIDTH,
    MATRIX_HEIGHT,
    NUM_LEDS,
    COLORS,
    SERVICES,
    SERVICE_FEATURES,
    DEAL_MESSAGES,
    TIMING,
    WEBSITE,
    BRIGHTNESS_PERCENT,
    SCROLL_SPEED,
    SCROLL_PAUSE_MS,
    TEXT_MARGIN,
)
from .fonts import Font8px, Font5x7, BAITECHLogoFont


# =============================================================================
# HORIZONTAL SCROLLER - Ping-pong scrolling for long text
# =============================================================================

class HorizontalScroller:
    """
    Ping-pong horizontal scrolling for text that exceeds display width.

    Scrolls left until reaching the end, pauses, then scrolls right
    back to the start, pauses, and repeats.

    Attributes:
        text_width: Width of the text to scroll (in pixels)
        view_width: Width of the visible area (in pixels)
        speed: Scroll speed in pixels per frame
        pause_ms: Pause duration at edges in milliseconds
        offset: Current scroll offset (positive = scrolled right)
        direction: 1 = scrolling left, -1 = scrolling right
        paused: Whether currently paused at an edge
        max_scroll: Maximum scroll amount (text_width - view_width + margin)
        cycles_completed: Number of complete back-and-forth cycles
    """

    def __init__(self, text_width: int, view_width: int,
                 speed: float = SCROLL_SPEED, pause_ms: int = SCROLL_PAUSE_MS):
        """
        Initialize the horizontal scroller.

        Args:
            text_width: Width of text in pixels
            view_width: Width of visible area in pixels
            speed: Scroll speed in pixels per frame (default: 1.8)
            pause_ms: Pause at edges in milliseconds (default: 250)
        """
        self.text_width = text_width
        self.view_width = view_width
        self.speed = speed
        self.pause_ms = pause_ms
        self.offset = 0.0
        self.direction = 1  # 1 = scroll left, -1 = scroll right
        self.paused = False
        self.pause_start_time = 0.0
        self.max_scroll = max(0, text_width - view_width + TEXT_MARGIN)
        self.cycles_completed = 0
        self._reached_end = False  # Track if we've hit the right edge

    def update(self, current_time: float) -> float:
        """
        Update scroll position and return drawing offset.

        Args:
            current_time: Current time in seconds

        Returns:
            Negative offset for drawing (use as x offset in draw calls)
        """
        # If text fits, no scroll needed
        if self.max_scroll <= 0:
            return 0

        # Handle pause at edges
        if self.paused:
            elapsed_ms = (current_time - self.pause_start_time) * 1000
            if elapsed_ms >= self.pause_ms:
                self.paused = False
            else:
                return -self.offset

        # Update scroll position
        self.offset += self.direction * self.speed

        # Check boundaries and reverse
        if self.offset >= self.max_scroll:
            self.offset = self.max_scroll
            self.paused = True
            self.pause_start_time = current_time
            self.direction = -1
            self._reached_end = True
        elif self.offset <= 0:
            self.offset = 0
            self.paused = True
            self.pause_start_time = current_time
            self.direction = 1
            # Completed a full cycle (left -> right -> left)
            if self._reached_end:
                self.cycles_completed += 1
                self._reached_end = False

        return -self.offset  # Negative for drawing offset

    def reset(self) -> None:
        """Reset scroller to initial state."""
        self.offset = 0.0
        self.direction = 1
        self.paused = False
        self.cycles_completed = 0
        self._reached_end = False

    def is_complete(self) -> bool:
        """
        Check if scroll has completed at least one full back-and-forth cycle.

        Returns:
            True if at least one cycle has been completed
        """
        return self.cycles_completed >= 1

    def needs_scroll(self) -> bool:
        """Check if text requires scrolling (exceeds view width)."""
        return self.max_scroll > 0


class Pattern(ABC):
    """
    Base class for all animation patterns.

    Design Philosophy:
    - Clean, sharp, readable typography
    - No visual clutter (no shadows/glow effects)
    - No decorative elements (no gradients/separators/waves/sparkles)
    - Simple 8+8 layout for all patterns

    Completion Tracking:
    - Each pattern must track when its content cycle is complete
    - is_complete() returns True when all content has been shown
    - Used by auto-cycle to determine when to switch patterns
    """

    def __init__(self, name: str, brightness_percent: int):
        self.name = name
        self.brightness = int(255 * brightness_percent / 100)
        self.leds = LEDBuffer(self.brightness)
        self.start_time = time.time()
        self.frame_count = 0
        self._completion_hold_start = 0.0  # Time when completion was detected
        self._completion_hold_duration = 2.0  # Seconds to hold after completion

    def init(self) -> None:
        """Initialize pattern state. Called when pattern becomes active."""
        self.start_time = time.time()
        self.frame_count = 0
        self.leds.clear(COLORS["DEEP_SPACE"])
        self._completion_hold_start = 0.0

    @abstractmethod
    def update(self) -> None:
        """Update pattern animation. Called every frame."""
        pass

    def is_complete(self) -> bool:
        """
        Check if pattern has completed showing all its content.

        This base implementation provides a hold period after completion
        to prevent immediate switching. Subclasses should override
        _check_content_complete() to define their completion criteria.

        Returns:
            True if pattern cycle is complete and hold time has elapsed
        """
        if not self._check_content_complete():
            self._completion_hold_start = 0.0
            return False

        # Start hold timer on first detection of completion
        current_time = time.time()
        if self._completion_hold_start == 0.0:
            self._completion_hold_start = current_time

        # Check if hold duration has elapsed
        elapsed = current_time - self._completion_hold_start
        return elapsed >= self._completion_hold_duration

    def _check_content_complete(self) -> bool:
        """
        Check if pattern content cycle is complete (without hold).

        Subclasses should override this method to define their
        specific completion criteria.

        Returns:
            True if content cycle is complete
        """
        return False

    def get_time_ms(self) -> int:
        """Get elapsed time in milliseconds since pattern started."""
        return int((time.time() - self.start_time) * 1000)

    def draw_text_8px(self, text: str, x: int, y: int,
                      color: Tuple[int, int, int]) -> int:
        """
        Draw text using 8-pixel upright font.

        Args:
            text: Text to draw
            x: Starting X position
            y: Starting Y position (top of character)
            color: RGB color tuple

        Returns:
            Width of drawn text in pixels
        """
        current_x = x
        for char in text:
            char_data = Font8px.get_char_data(char)
            if char_data:
                data, width = char_data
                for row in range(Font8px.HEIGHT):
                    row_bits = data[row]
                    for col in range(8):  # Max 8 bits per row
                        if row_bits & (1 << (7 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < MATRIX_WIDTH and 0 <= py < MATRIX_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += width + 1  # +1 for letter spacing
            else:
                current_x += 4  # Unknown char spacing
        return current_x - x - 1  # Remove last spacing

    def draw_text_5x7(self, text: str, x: int, y: int,
                      color: Tuple[int, int, int]) -> int:
        """Draw text using 5x7 compact font."""
        current_x = x
        for char in text:
            char_data = Font5x7.get_char_data(char)
            if char_data:
                for row in range(Font5x7.HEIGHT):
                    row_bits = char_data[row]
                    for col in range(Font5x7.WIDTH):
                        if row_bits & (1 << (4 - col)):
                            px, py = current_x + col, y + row
                            if 0 <= px < MATRIX_WIDTH and 0 <= py < MATRIX_HEIGHT:
                                self.leds.set_led(px, py, color)
                current_x += Font5x7.WIDTH + 1
            else:
                current_x += 4
        return current_x - x - 1

    def draw_baitech_char(self, char: str, x: int, y: int,
                          color: Tuple[int, int, int]) -> None:
        """Draw a single BAITECH logo character."""
        char_data = BAITECHLogoFont.get_char_data(char)
        if char_data:
            width = char_data['width']
            height = char_data['height']
            data = char_data['data']

            for row in range(height):
                row_bits = data[row]
                for col in range(width):
                    if row_bits & (1 << (width - 1 - col)):
                        px, py = x + col, y + row
                        if 0 <= px < MATRIX_WIDTH and 0 <= py < MATRIX_HEIGHT:
                            self.leds.set_led(px, py, color)


# =============================================================================
# PATTERN 1: Services Showcase - Slide-in with random service selection
# =============================================================================

class Pattern1ServicesShowcase(Pattern):
    """
    Services Showcase - Slide-in animation with random service selection.

    Layout (8+8):
    - Top row (y=0): Service name slides in from left
    - Bottom row (y=8): Website "baitech.co.ke"

    Timing: P1_SERVICE_MS = 1100ms per service

    Completion: All 11 services shown once = 1 cycle complete
    """

    def __init__(self):
        super().__init__("Services Showcase", BRIGHTNESS_PERCENT["PATTERN_1"])
        self.current_service_idx = 0
        self.shuffled_indices = list(range(len(SERVICES)))
        self.slide_progress = 0.0
        self.service_start_time = 0
        self.animation_phase = 0  # 0=slide in, 1=hold, 2=slide out
        self.services_shown_in_cycle = 0  # Track services shown in current cycle
        self.cycle_complete = False

    def init(self) -> None:
        super().init()
        self.current_service_idx = 0
        random.shuffle(self.shuffled_indices)
        self.slide_progress = 0.0
        self.service_start_time = time.time()
        self.animation_phase = 0
        self.services_shown_in_cycle = 0
        self.cycle_complete = False

    def _check_content_complete(self) -> bool:
        """Check if all 11 services have been shown in this cycle."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])

        current_time = time.time()
        elapsed_ms = (current_time - self.service_start_time) * 1000

        service = SERVICES[self.shuffled_indices[self.current_service_idx]]

        # Animation phases
        slide_duration = 300  # 300ms slide
        hold_duration = TIMING["P1_SERVICE_MS"]  # 1100ms hold

        if self.animation_phase == 0:  # Slide in
            self.slide_progress = min(1.0, elapsed_ms / slide_duration)
            if self.slide_progress >= 1.0:
                self.animation_phase = 1
                self.service_start_time = current_time

        elif self.animation_phase == 1:  # Hold
            self.slide_progress = 1.0
            if elapsed_ms >= hold_duration:
                self.animation_phase = 2
                self.service_start_time = current_time

        elif self.animation_phase == 2:  # Slide out (quick)
            self.slide_progress = 1.0 - min(1.0, elapsed_ms / (slide_duration / 2))
            if self.slide_progress <= 0:
                # Track service shown
                self.services_shown_in_cycle += 1

                # Check if cycle complete (all 11 services shown)
                if self.services_shown_in_cycle >= len(SERVICES):
                    self.cycle_complete = True

                # Next service
                self.current_service_idx = (self.current_service_idx + 1) % len(SERVICES)
                if self.current_service_idx == 0:
                    random.shuffle(self.shuffled_indices)
                self.animation_phase = 0
                self.service_start_time = current_time
                self.slide_progress = 0.0

        # Calculate X position (ease-out slide from left)
        text_width = Font8px.get_text_width(service["name"], spacing=1)
        target_x = (MATRIX_WIDTH - text_width) // 2
        current_x = int(-text_width + (target_x + text_width) * self._ease_out(self.slide_progress))

        # Draw service name (top row, y=0)
        self.draw_text_8px(service["name"], current_x, 0, service["color"])

        # Draw website (bottom row, y=8)
        website_width = Font8px.get_text_width(WEBSITE, spacing=1)
        website_x = (MATRIX_WIDTH - website_width) // 2
        self.draw_text_8px(WEBSITE, website_x, 8, COLORS["ELECTRIC_GREEN"])

        self.frame_count += 1

    @staticmethod
    def _ease_out(t: float) -> float:
        """Ease-out cubic function."""
        return 1 - pow(1 - t, 3)


# =============================================================================
# PATTERN 2: Services - Typewriter effect with cursor
# =============================================================================

class Pattern2ServicesTypewriter(Pattern):
    """
    Services with typewriter effect and blinking cursor.

    Layout (8+8):
    - Top row (y=0): Service name typed character by character
    - Bottom row (y=8): Website

    Timing: TYPE_CHAR_DELAY = 25ms, TYPE_HOLD_TIME = 800ms

    Completion: All 11 services typed out once = 1 cycle complete
    """

    def __init__(self):
        super().__init__("Services Typewriter", BRIGHTNESS_PERCENT["PATTERN_2"])
        self.current_service_idx = 0
        self.chars_revealed = 0
        self.last_char_time = 0
        self.phase = 0  # 0=typing, 1=hold, 2=delete
        self.hold_start_time = 0
        self.cursor_visible = True
        self.last_cursor_toggle = 0
        self.services_typed_in_cycle = 0  # Track services typed in current cycle
        self.cycle_complete = False

    def init(self) -> None:
        super().init()
        self.current_service_idx = 0
        self.chars_revealed = 0
        self.last_char_time = time.time()
        self.phase = 0
        self.cursor_visible = True
        self.last_cursor_toggle = time.time()
        self.services_typed_in_cycle = 0
        self.cycle_complete = False

    def _check_content_complete(self) -> bool:
        """Check if all 11 services have been typed in this cycle."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])
        current_time = time.time()

        service = SERVICES[self.current_service_idx]
        text = service["name"]

        # Cursor blink
        if (current_time - self.last_cursor_toggle) * 1000 >= TIMING["CURSOR_BLINK_RATE"]:
            self.cursor_visible = not self.cursor_visible
            self.last_cursor_toggle = current_time

        # Typewriter phases
        if self.phase == 0:  # Typing
            if (current_time - self.last_char_time) * 1000 >= TIMING["TYPE_CHAR_DELAY"]:
                self.chars_revealed += 1
                self.last_char_time = current_time
                if self.chars_revealed >= len(text):
                    self.phase = 1
                    self.hold_start_time = current_time

        elif self.phase == 1:  # Hold
            if (current_time - self.hold_start_time) * 1000 >= TIMING["TYPE_HOLD_TIME"]:
                self.phase = 2
                self.last_char_time = current_time

        elif self.phase == 2:  # Delete
            if (current_time - self.last_char_time) * 1000 >= TIMING["TYPE_CHAR_DELAY"] / 2:
                self.chars_revealed -= 1
                self.last_char_time = current_time
                if self.chars_revealed <= 0:
                    # Track service typed
                    self.services_typed_in_cycle += 1

                    # Check if cycle complete (all 11 services typed)
                    if self.services_typed_in_cycle >= len(SERVICES):
                        self.cycle_complete = True

                    # Next service
                    self.current_service_idx = (self.current_service_idx + 1) % len(SERVICES)
                    self.chars_revealed = 0
                    self.phase = 0
                    self.last_char_time = current_time

        # Draw text (top row)
        visible_text = text[:self.chars_revealed]
        if visible_text:
            text_width = Font8px.get_text_width(visible_text, spacing=1)
            x = (MATRIX_WIDTH - Font8px.get_text_width(text, spacing=1)) // 2
            self.draw_text_8px(visible_text, x, 0, service["color"])

        # Draw cursor at end of text
        if self.phase in [0, 2] and self.cursor_visible:
            cursor_x = (MATRIX_WIDTH - Font8px.get_text_width(text, spacing=1)) // 2
            cursor_x += Font8px.get_text_width(visible_text, spacing=1) + 1 if visible_text else 0
            if 0 <= cursor_x < MATRIX_WIDTH:
                for row in range(8):
                    self.leds.set_led(cursor_x, row, COLORS["SOFT_WHITE"])

        # Draw website (bottom row)
        website_width = Font8px.get_text_width(WEBSITE, spacing=1)
        website_x = (MATRIX_WIDTH - website_width) // 2
        self.draw_text_8px(WEBSITE, website_x, 8, COLORS["ELECTRIC_GREEN"])

        self.frame_count += 1


# =============================================================================
# PATTERN 3: Promo - Service + deal cycling
# =============================================================================

class Pattern3Promo(Pattern):
    """
    Promo flash with service + deal cycling.

    Layout (8+8):
    - Top row (y=0): Discount text (e.g., "25% OFF!")
    - Bottom row (y=8): Product/service name

    Timing: P3_PROMO_MS = 1800ms per deal

    Completion: All 4 promo deals shown once = 1 cycle complete
    """

    def __init__(self):
        super().__init__("Promo", BRIGHTNESS_PERCENT["PATTERN_3"])
        self.current_deal_idx = 0
        self.deal_start_time = 0
        self.deals_shown_in_cycle = 0  # Track deals shown in current cycle
        self.cycle_complete = False

    def init(self) -> None:
        super().init()
        self.current_deal_idx = 0
        self.deal_start_time = time.time()
        self.deals_shown_in_cycle = 0
        self.cycle_complete = False

    def _check_content_complete(self) -> bool:
        """Check if all 4 promo deals have been shown in this cycle."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])
        current_time = time.time()

        # Check for deal change
        if (current_time - self.deal_start_time) * 1000 >= TIMING["P3_PROMO_MS"]:
            # Track deal shown
            self.deals_shown_in_cycle += 1

            # Check if cycle complete (all 4 deals shown)
            if self.deals_shown_in_cycle >= len(DEAL_MESSAGES):
                self.cycle_complete = True

            self.current_deal_idx = (self.current_deal_idx + 1) % len(DEAL_MESSAGES)
            self.deal_start_time = current_time

        deal = DEAL_MESSAGES[self.current_deal_idx]

        # Draw discount text (top row) - centered
        discount = deal["discount"]
        discount_width = Font8px.get_text_width(discount, spacing=1)
        discount_x = (MATRIX_WIDTH - discount_width) // 2
        self.draw_text_8px(discount, discount_x, 0, COLORS["GOLD_ACCENT"])

        # Draw product name (bottom row) - centered
        product = deal["product"]
        product_width = Font8px.get_text_width(product, spacing=1)
        product_x = (MATRIX_WIDTH - product_width) // 2
        self.draw_text_8px(product, product_x, 8, COLORS["PROMO_ORANGE"])

        self.frame_count += 1


# =============================================================================
# PATTERN 4: Showcase - Scrolling title + feature
# =============================================================================

class Pattern4Showcase(Pattern):
    """
    Showcase with scrolling title and feature text.

    Layout (8+8):
    - Top row (y=0): Service name (scrolling if too long)
    - Bottom row (y=8): Feature text (scrolling)

    Timing: P4_SERVICE_MS = 1800ms per service

    Completion: All 11 services with features shown once = 1 cycle complete
    """

    def __init__(self):
        super().__init__("Showcase", BRIGHTNESS_PERCENT["PATTERN_4"])
        self.current_service_idx = 0
        self.service_start_time = 0
        self.services_shown_in_cycle = 0  # Track services shown in current cycle
        self.cycle_complete = False
        self.scroller = None  # Will be initialized in init/update

    def init(self) -> None:
        super().init()
        self.current_service_idx = 0
        self.service_start_time = time.time()
        self.services_shown_in_cycle = 0
        self.cycle_complete = False
        self._init_scroller()

    def _init_scroller(self) -> None:
        """Initialize the horizontal scroller for current service."""
        if self.current_service_idx < len(SERVICES):
            service = SERVICES[self.current_service_idx]
            service_width = Font8px.get_text_width(service["name"], spacing=1)
            self.scroller = HorizontalScroller(service_width, MATRIX_WIDTH)

    def _check_content_complete(self) -> bool:
        """Check if all 11 services have been shown in this cycle."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])
        current_time = time.time()

        service = SERVICES[self.current_service_idx]
        feature = SERVICE_FEATURES.get(service["name"], "QUALITY SERVICE")

        # Initialize scroller if needed
        if self.scroller is None:
            self._init_scroller()

        # Check for service change
        if (current_time - self.service_start_time) * 1000 >= TIMING["P4_SERVICE_MS"]:
            # Track service shown
            self.services_shown_in_cycle += 1

            # Check if cycle complete (all 11 services shown)
            if self.services_shown_in_cycle >= len(SERVICES):
                self.cycle_complete = True

            self.current_service_idx = (self.current_service_idx + 1) % len(SERVICES)
            self.service_start_time = current_time
            self._init_scroller()  # Reset scroller for new service

        # Update scroller and get offset
        scroll_offset = 0
        if self.scroller:
            scroll_offset = self.scroller.update(current_time)

        # Draw service name (top row)
        service_width = Font8px.get_text_width(service["name"], spacing=1)
        if service_width <= MATRIX_WIDTH:
            service_x = (MATRIX_WIDTH - service_width) // 2
        else:
            service_x = int(scroll_offset) + TEXT_MARGIN

        self.draw_text_8px(service["name"], service_x, 0, service["color"])

        # Draw feature text (bottom row)
        feature_width = Font8px.get_text_width(feature, spacing=1)
        feature_x = max(TEXT_MARGIN, (MATRIX_WIDTH - feature_width) // 2)
        self.draw_text_8px(feature, feature_x, 8, COLORS["NEON_CYAN"])

        self.frame_count += 1


# =============================================================================
# PATTERN 5: Logo - BAITECH.co.ke stacked layout
# =============================================================================

class Pattern5Logo(Pattern):
    """
    BAITECH logo with .co.ke stacked layout.

    Layout:
    - BAITECH: Full-width (64px) centered at top (y=0-11)
    - .co.ke: Small text below (y=12-15)

    Timing: P5_FORM_SPEED = 0.028 (letter formation speed)

    Completion: Logo animation completes (formation + hold)
    """

    def __init__(self):
        super().__init__("Logo", BRIGHTNESS_PERCENT["PATTERN_5"])
        self.letters_revealed = 0
        self.last_reveal_time = 0
        self.animation_complete = False
        self.hold_start = 0
        self.cycle_complete = False

    def init(self) -> None:
        super().init()
        self.letters_revealed = 0
        self.last_reveal_time = time.time()
        self.animation_complete = False
        self.hold_start = 0
        self.cycle_complete = False

    def _check_content_complete(self) -> bool:
        """Check if logo animation has completed (formation + hold)."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])
        current_time = time.time()

        # Letter reveal animation
        if not self.animation_complete:
            if current_time - self.last_reveal_time >= TIMING["P5_FORM_SPEED"]:
                self.letters_revealed += 1
                self.last_reveal_time = current_time
                if self.letters_revealed >= len(BAITECHLogoFont.POSITIONS):
                    self.animation_complete = True
                    self.hold_start = current_time

        # Hold then mark complete (don't auto-reset - let auto-cycle handle it)
        if self.animation_complete:
            if current_time - self.hold_start >= 5.0:  # 5 second hold
                self.cycle_complete = True
                # Note: We don't reset here anymore - auto-cycle will switch patterns
                # If auto-cycle is off, pattern stays in complete state

        # Draw BAITECH letters
        for i, pos in enumerate(BAITECHLogoFont.POSITIONS):
            if i < self.letters_revealed:
                # Highlight newest letter
                if i == self.letters_revealed - 1 and not self.animation_complete:
                    color = COLORS["NEON_CYAN"]  # Bright cyan for new letter
                else:
                    color = COLORS["TECH_BLUE"]

                self.draw_baitech_char(pos['char'], pos['x'], 0, color)

        # Draw .co.ke below (when animation complete)
        if self.animation_complete:
            self.draw_text_8px(".co.ke", 22, 12, COLORS["NEON_CYAN"])

        self.frame_count += 1


# =============================================================================
# PATTERN 6: Thank You - Letter-by-letter reveal
# =============================================================================

class Pattern6ThankYou(Pattern):
    """
    Thank You message with letter-by-letter reveal.

    Layout (8+8):
    - Top row (y=0): "THANK YOU!"
    - Bottom row (y=8): Website

    Timing: P6_REVEAL_SPEED = 100ms per letter

    Completion: Thank You cycle completes (reveal + hold + fade)
    """

    def __init__(self):
        super().__init__("Thank You", BRIGHTNESS_PERCENT["PATTERN_6"])
        self.text = "THANK YOU!"
        self.letters_revealed = 0
        self.last_reveal_time = 0
        self.animation_complete = False
        self.hold_start = 0
        self.fade_alpha = 1.0
        self.cycle_complete = False

    def init(self) -> None:
        super().init()
        self.letters_revealed = 0
        self.last_reveal_time = time.time()
        self.animation_complete = False
        self.fade_alpha = 1.0
        self.cycle_complete = False

    def _check_content_complete(self) -> bool:
        """Check if Thank You cycle has completed (reveal + hold + fade)."""
        return self.cycle_complete

    def update(self) -> None:
        self.leds.clear(COLORS["DEEP_SPACE"])
        current_time = time.time()

        # Letter reveal
        if not self.animation_complete:
            if current_time - self.last_reveal_time >= TIMING["P6_REVEAL_SPEED"] / 1000:
                self.letters_revealed += 1
                self.last_reveal_time = current_time
                if self.letters_revealed >= len(self.text):
                    self.animation_complete = True
                    self.hold_start = current_time

        # Hold then fade
        if self.animation_complete:
            if current_time - self.hold_start >= 4.0:  # 4 second hold
                self.fade_alpha -= 0.02
                if self.fade_alpha <= 0:
                    # Mark cycle complete instead of auto-resetting
                    self.cycle_complete = True
                    # Note: We don't reset here anymore - auto-cycle will switch patterns

        # Draw THANK YOU with rainbow colors
        text_width = Font5x7.get_text_width(self.text, spacing=1)
        x = (MATRIX_WIDTH - text_width) // 2
        colors = [COLORS["TECH_BLUE"], COLORS["NEON_CYAN"], COLORS["ELECTRIC_GREEN"],
                  COLORS["GOLD_ACCENT"], COLORS["PROMO_ORANGE"]]

        current_x = x
        for i, char in enumerate(self.text):
            if i < self.letters_revealed:
                color = colors[i % len(colors)]
                if self.fade_alpha < 1.0:
                    color = tuple(int(c * self.fade_alpha) for c in color)
                char_data = Font5x7.get_char_data(char)
                if char_data:
                    for row in range(Font5x7.HEIGHT):
                        row_bits = char_data[row]
                        for col in range(Font5x7.WIDTH):
                            if row_bits & (1 << (4 - col)):
                                px, py = current_x + col, 2 + row  # Centered vertically
                                if 0 <= px < MATRIX_WIDTH and 0 <= py < MATRIX_HEIGHT:
                                    self.leds.set_led(px, py, color)
                current_x += Font5x7.WIDTH + 1
            else:
                current_x += Font5x7.WIDTH + 1

        # Draw website (bottom row)
        if self.animation_complete:
            website_color = COLORS["NEON_CYAN"]
            if self.fade_alpha < 1.0:
                website_color = tuple(int(c * self.fade_alpha) for c in website_color)
            website_width = Font8px.get_text_width(WEBSITE, spacing=1)
            website_x = (MATRIX_WIDTH - website_width) // 2
            self.draw_text_8px(WEBSITE, website_x, 8, website_color)

        self.frame_count += 1


# =============================================================================
# PATTERN REGISTRY
# =============================================================================

PATTERNS = [
    Pattern1ServicesShowcase,
    Pattern2ServicesTypewriter,
    Pattern3Promo,
    Pattern4Showcase,
    Pattern5Logo,
    Pattern6ThankYou,
]

PATTERN_NAMES = [
    "Services Showcase",
    "Services Typewriter",
    "Promo",
    "Showcase",
    "Logo",
    "Thank You",
]
