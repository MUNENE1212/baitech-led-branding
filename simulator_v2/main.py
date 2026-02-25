#!/usr/bin/env python3
"""
BAITECH LED Matrix Simulator V2 - Main Entry Point
===================================================

Fresh Python simulation matching Wokwi hardware implementation.

Hardware Configuration:
- 4 chained 16x16 matrices = 64x16 = 1024 LEDs
- Coordinate system: Row-major progressive (NOT serpentine)
- Design philosophy: Clean, sharp, readable - NO shadows/glows/decorations

Usage:
    python -m simulator_v2.main
    or
    cd simulator_v2 && python main.py

Controls:
    1-6: Switch to specific pattern
    Space: Next pattern
    A: Toggle auto-cycle
    F: Toggle FPS display
    H: Toggle help overlay
    Q/ESC: Quit

Author: BAITECH Branding Team
Version: 2.0
"""

import time
import sys
from typing import List

from .config import (
    MATRIX_WIDTH,
    MATRIX_HEIGHT,
    NUM_LEDS,
    TIMING,
    COLORS,
)
from .led_buffer import LEDBuffer
from .patterns import (
    Pattern,
    Pattern1ServicesShowcase,
    Pattern2ServicesTypewriter,
    Pattern3Promo,
    Pattern4Showcase,
    Pattern5Logo,
    Pattern6ThankYou,
    PATTERNS,
    PATTERN_NAMES,
)
from .renderer import Renderer


class Simulator:
    """
    Main simulator class that coordinates patterns and rendering.

    Manages pattern switching, auto-cycling, and user input.
    """

    def __init__(self):
        """Initialize the simulator."""
        self.renderer = Renderer()

        # Create all patterns
        self.patterns: List[Pattern] = [
            Pattern1ServicesShowcase(),
            Pattern2ServicesTypewriter(),
            Pattern3Promo(),
            Pattern4Showcase(),
            Pattern5Logo(),
            Pattern6ThankYou(),
        ]

        # Current state
        self.current_pattern_idx = 0
        self.current_pattern = self.patterns[0]
        self.current_pattern.init()

        # Auto-cycle settings
        self.auto_cycle = True
        self.last_pattern_change = time.time()
        self.auto_cycle_interval = TIMING["AUTO_CYCLE_INTERVAL"] / 1000.0  # Convert to seconds

        # Timing
        self.last_frame_time = time.time()
        self.running = True

        # Frame rate control
        self.target_frame_interval = 1.0 / 30.0  # 30 FPS default

        self._print_welcome()

    def _print_welcome(self) -> None:
        """Print welcome message."""
        print("=" * 60)
        print("  BAITECH LED MATRIX SIMULATOR V2")
        print("  Fresh Python Implementation - Wokwi Compatible")
        print("=" * 60)
        print()
        print("Hardware: 4 chained 16x16 matrices = 64x16 = 1024 LEDs")
        print("Coordinate System: Row-major progressive (NOT serpentine)")
        print()
        print("Controls:")
        print("  1-6    - Switch to specific pattern")
        print("  Space  - Next pattern")
        print("  A      - Toggle auto-cycle")
        print("  F      - Toggle FPS display")
        print("  H      - Toggle help overlay")
        print("  Q/ESC  - Quit")
        print()
        print("Patterns:")
        for i, name in enumerate(PATTERN_NAMES):
            print(f"  {i + 1}. {name}")
        print()
        print("Design Philosophy: Clean, sharp, readable")
        print("NO shadows, glows, or decorative elements")
        print()
        print("-" * 60)

    def set_pattern(self, index: int) -> None:
        """
        Switch to a specific pattern.

        Args:
            index: Pattern index (0-based)
        """
        if 0 <= index < len(self.patterns):
            self.current_pattern_idx = index
            self.current_pattern = self.patterns[index]
            self.current_pattern.init()
            self.last_pattern_change = time.time()
            print(f"Switched to pattern {index + 1}: {PATTERN_NAMES[index]}")

    def next_pattern(self) -> None:
        """Switch to the next pattern in the cycle."""
        next_idx = (self.current_pattern_idx + 1) % len(self.patterns)
        self.set_pattern(next_idx)

    def handle_input(self, key: str) -> None:
        """
        Handle user input.

        Args:
            key: Key name that was pressed
        """
        if key == "space":
            self.next_pattern()
        elif key == "auto":
            self.auto_cycle = not self.auto_cycle
            status = "ON" if self.auto_cycle else "OFF"
            print(f"Auto-cycle: {status}")
        elif key == "fps":
            self.renderer.toggle_fps_display()
        elif key == "help":
            self.renderer.toggle_help()
        elif key in ["1", "2", "3", "4", "5", "6"]:
            self.set_pattern(int(key) - 1)

    def update(self) -> None:
        """Update simulation state."""
        current_time = time.time()

        # Check for auto-cycle - smart switching based on pattern completion
        if self.auto_cycle:
            if self.current_pattern.is_complete():
                # Pattern has completed its cycle and hold time
                self.next_pattern()
            else:
                # Fallback: Use time-based auto-cycle as backup
                elapsed = current_time - self.last_pattern_change
                if elapsed >= self.auto_cycle_interval:
                    self.next_pattern()

        # Update pattern at target frame rate
        elapsed = current_time - self.last_frame_time
        if elapsed >= self.target_frame_interval:
            self.current_pattern.update()
            self.last_frame_time = current_time

    def render(self) -> None:
        """Render current frame."""
        self.renderer.render_with_ui(
            self.current_pattern.leds,
            pattern_name=self.current_pattern.name,
            pattern_index=self.current_pattern_idx,
            total_patterns=len(self.patterns),
            auto_cycle=self.auto_cycle
        )

    def run(self) -> None:
        """Main simulation loop."""
        print("Starting simulation...")
        print()

        while self.running:
            # Process events
            self.running, key = Renderer.process_events()

            # Handle input
            if key:
                self.handle_input(key)

            # Update and render
            if self.running:
                self.update()
                self.render()
                self.renderer.tick()

        # Cleanup
        self.renderer.quit()
        print()
        print("Simulator stopped. Goodbye!")


def main():
    """Main entry point."""
    try:
        simulator = Simulator()
        simulator.run()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
