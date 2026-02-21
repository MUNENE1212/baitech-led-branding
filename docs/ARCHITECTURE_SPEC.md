# Baitech LED Branding System - Technical Architecture Specification

**Version:** 1.0
**Date:** February 2026
**Author:** System Architect
**Status:** Accepted

---

## Table of Contents

1. [System Overview](#1-system-overview)
2. [Hardware Constraints](#2-hardware-constraints)
3. [Pattern System Architecture](#3-pattern-system-architecture)
4. [Animation Engine Design](#4-animation-engine-design)
5. [Color Management System](#5-color-management-system)
6. [Coordinate System](#6-coordinate-system)
7. [Power Budgeting Strategy](#7-power-budgeting-strategy)
8. [Performance Targets](#8-performance-targets)
9. [Pattern Specifications](#9-pattern-specifications)
10. [Memory Architecture](#10-memory-architecture)
11. [Rendering Pipeline](#11-rendering-pipeline)
12. [Extension Guidelines](#12-extension-guidelines)

---

## 1. System Overview

### 1.1 Purpose

The Baitech LED Branding System provides animated display patterns for a retail electronics shop in Nairobi, Kenya. The system must deliver professional, eye-catching animations while respecting strict power constraints and ESP32 hardware limitations.

### 1.2 Architecture Pattern

This system implements a **Layered Architecture** with Clean Architecture principles adapted for embedded systems:

```
+------------------------------------------------------------------+
|                    PRESENTATION LAYER                             |
|  +------------------------------------------------------------+  |
|  |  Simulator (Python/Pygame)  |  Firmware (Arduino/ESP32)   |  |
|  +------------------------------------------------------------+  |
+------------------------------------------------------------------+
|                    APPLICATION LAYER                              |
|  +------------------------------------------------------------+  |
|  |              Animation Engine                              |  |
|  |  - Pattern Management    - Transition Controller          |  |
|  |  - Frame Timing          - Power Manager                  |  |
|  +------------------------------------------------------------+  |
+------------------------------------------------------------------+
|                    DOMAIN LAYER                                   |
|  +------------------------------------------------------------+  |
|  |              Pattern System                                |  |
|  |  - Pattern (Abstract Base)                                |  |
|  |  - IdlePattern    - ServicesPattern                       |  |
|  |  - PromoPattern   - TechWavePattern                       |  |
|  |  - LogoPattern    - Future Patterns                       |  |
|  +------------------------------------------------------------+  |
+------------------------------------------------------------------+
|                    INFRASTRUCTURE LAYER                           |
|  +------------------------------------------------------------+  |
|  |  Hardware Abstraction                                      |  |
|  |  - FastLED Library     - Coordinate Mapping               |  |
|  |  - LED Buffer          - Color Utilities                  |  |
|  +------------------------------------------------------------+  |
+------------------------------------------------------------------+
```

### 1.3 Key Design Principles

| Principle | Application |
|-----------|-------------|
| Dependency Inversion | Patterns depend on abstractions (base class), not concrete implementations |
| Single Responsibility | Each pattern handles one visual effect |
| Open/Closed | New patterns added without modifying existing code |
| Interface Segregation | Minimal base class interface (init, update) |
| Power Awareness | All patterns respect power budget constraints |

---

## 2. Hardware Constraints

### 2.1 Display Specifications

| Parameter | Value | Notes |
|-----------|-------|-------|
| Display Size | 64x16 pixels | 1024 total LEDs |
| LED Type | WS2812B | Addressable RGB |
| Panel Configuration | 4x 8x32 panels | 2x2 arrangement |
| Data Protocol | NRZ (800kHz) | Single data line |
| Refresh Rate | 800kHz | Fixed by WS2812B |

### 2.2 Controller Specifications

| Parameter | Value | Notes |
|-----------|-------|-------|
| Controller | ESP32 DevKit V1 | Dual-core 240MHz |
| RAM Available | ~200KB | After system overhead |
| Flash | 4MB | Program storage |
| GPIO | Data Pin 18 | Level shifter recommended |

### 2.3 Power Constraints

| Parameter | Value | Calculation |
|-----------|-------|-------------|
| Power Supply | 5V 10A (50W) | Maximum available |
| Safe Operating Limit | 8A (40W) | 80% derating |
| Per-LED Max Current | 60mA | At full white (RGB: 255,255,255) |
| Theoretical Max Current | 61.44A | 1024 LEDs x 60mA |
| Brightness Cap | 65% (166/255) | Power safety limit |

### 2.4 Brightness Derivation

```
Maximum Safe Brightness Calculation:

Available Current:     8A (safe limit)
Per-LED at 100%:       60mA
LEDs at 100%:          1024
Max Current at 100%:   61.44A

Safe Brightness = (8A / 61.44A) * 100%
                = 13% (all LEDs white)

Practical Calculation:
- Not all LEDs are white simultaneously
- Patterns use 25-65% brightness
- Average LED utilization: ~30%
- Effective headroom: 3-4x safety factor

BRIGHTNESS_MAX = 166 (65% of 255)
```

---

## 3. Pattern System Architecture

### 3.1 Class Hierarchy

```
                    +-------------------+
                    |     Pattern       |  (Abstract Base)
                    +-------------------+
                    | # name: char*     |
                    | # targetBrightness|
                    | # frameInterval   |
                    | # initialized     |
                    +-------------------+
                    | + init()          |
                    | + update()        |
                    +-------------------+
                            ^
                            |
        +-------+-------+---+---+-------+-------+
        |       |       |       |       |       |
   +----+  +----+  +----+  +----+  +----+  +----+
   |Idle|  |Serv|  |Prom|  |Tech|  |Logo|  |Future
   +----+  +----+  +----+  +----+  +----+  +----+
```

### 3.2 Pattern Interface Definition

```cpp
class Pattern {
public:
    // Identity
    const char* name;              // Pattern name for debugging

    // Display Properties
    uint8_t targetBrightness;      // 0-166 (capped at BRIGHTNESS_MAX)
    uint16_t frameInterval;        // Milliseconds between frames

    // Lifecycle
    Pattern(const char* n, uint8_t bright, uint16_t interval);
    virtual ~Pattern();

    // Core Interface (must implement)
    virtual void init() = 0;       // Reset state, clear buffer
    virtual void update() = 0;     // Render one frame

protected:
    bool initialized;              // Initialization guard
};
```

### 3.3 Pattern Categories

| Category | Purpose | Brightness Range | Examples |
|----------|---------|------------------|----------|
| Ambient | Background atmosphere | 20-35% | IdlePattern |
| Informational | Text/services display | 40-50% | ServicesPattern |
| Promotional | Attention-grabbing | 55-65% | PromoPattern |
| Branding | Static/slow brand display | 20-30% | LogoPattern |
| Technical | Tech-themed visuals | 45-55% | TechWavePattern |

### 3.4 Pattern State Machine

Each pattern follows this lifecycle:

```
    +---------+
    | CREATED |
    +---------+
         |
         | init()
         v
    +---------+
    |INITIALIZED|
    +---------+
         |
         | update() loop
         v
    +---------+
    | RUNNING |
    +---------+
         |
         | Transition request
         v
    +---------+
    | EXITING |
    +---------+
         |
         | Transition complete
         v
    (Return to CREATED or DESTROYED)
```

---

## 4. Animation Engine Design

### 4.1 Frame Timing Architecture

```
                    Frame Timing Diagram
    +--------------------------------------------------+
    |                                                  |
    |  Frame N         |  Frame N+1      |  Frame N+2 |
    |  +-----------+   |  +-----------+  |            |
    |  | Update    |   |  | Update    |  |            |
    |  | (pattern) |   |  | (pattern) |  |            |
    |  +-----------+   |  +-----------+  |            |
    |         |        |         |       |            |
    |         v        |         v       |            |
    |  +-----------+   |  +-----------+  |            |
    |  | FastLED   |   |  | FastLED   |  |            |
    |  | .show()   |   |  | .show()   |  |            |
    |  +-----------+   |  +-----------+  |            |
    |         |        |         |       |            |
    |  <------>|       |  <------>|      |            |
    |   frameInterval  |   frameInterval |            |
    |   (33ms typical) |   (33ms)        |            |
    |                                                  |
    +--------------------------------------------------+
```

### 4.2 Frame Rate Tiers

| Tier | Interval (ms) | FPS | Use Case |
|------|---------------|-----|----------|
| Fast | 25 | 40 | Promo, attention patterns |
| Default | 33 | 30 | Standard animations |
| Slow | 66 | 15 | Ambient, subtle effects |
| Very Slow | 100 | 10 | Static displays with pulse |

### 4.3 Non-Blocking Timing

All timing uses `millis()` comparison - NEVER `delay()`:

```cpp
void AnimationEngine::update() {
    uint32_t now = millis();

    // Check frame timing
    if (now - lastFrameTime >= currentPattern->frameInterval) {
        currentPattern->update();
        FastLED.show();
        lastFrameTime = now;
    }
}
```

### 4.4 Transition System

#### Transition Flow

```
+-------------+     startTransition()     +------------------+
| Pattern A   | ------------------------> | Transition State |
| (Running)   |                          | - Blend buffers  |
+-------------+                          | - Interp bright  |
      ^                                  +------------------+
      |                                          |
      |                                          | progress >= 100%
      |                                          v
      |                                  +------------------+
      +-------------------------------- | Pattern B        |
           completeTransition()         | (Running)        |
                                        +------------------+
```

#### Transition Parameters

| Parameter | Value | Notes |
|-----------|-------|-------|
| Duration | 500ms | Total transition time |
| Steps | 30 | Blend steps |
| Step Duration | ~16.67ms | 500ms / 30 steps |
| Blend Method | Linear interpolation | RGB channel blending |

#### Color Blending Algorithm

```cpp
CRGB blendColor(CRGB oldColor, CRGB newColor, uint8_t amount) {
    // amount: 0 = all old, 255 = all new
    uint16_t amt = amount;
    uint16_t invAmt = 255 - amount;

    return CRGB(
        (oldColor.r * invAmt + newColor.r * amt) / 255,
        (oldColor.g * invAmt + newColor.g * amt) / 255,
        (oldColor.b * invAmt + newColor.b * amt) / 255
    );
}
```

#### Brightness Interpolation

```cpp
uint8_t lerpBrightness(uint8_t oldBright, uint8_t newBright, uint8_t progress) {
    uint16_t oldVal = oldBright;
    uint16_t newVal = newBright;
    uint16_t prog = progress;

    return (uint8_t)((oldVal * (255 - prog) + newVal * prog) / 255);
}
```

### 4.5 Auto-Cycle System

| Parameter | Default Value | Configurable |
|-----------|---------------|--------------|
| Enabled | false | Yes |
| Interval | 30000ms (30s) | Yes |
| Pattern Sequence | 0->1->2->3->4->0 | Cyclic |

---

## 5. Color Management System

### 5.1 Color Space Support

#### RGB (Primary Working Space)

- Used for: LED buffer, FastLED operations
- Range: 0-255 per channel
- Memory: 3 bytes per pixel

#### HSV (Animation Convenience)

- Used for: Color cycling, rainbows, gradients
- Conversion: Software-based (FastLED CHSV)
- Range: H(0-255), S(0-255), V(0-255)

### 5.2 Brand Color Palette

| Name | RGB | Hex | Usage |
|------|-----|-----|-------|
| Primary (Tech Blue) | (0, 100, 255) | #0064FF | Main text, logos |
| Secondary (Neon Cyan) | (0, 220, 220) | #00DCDC | Accents, highlights |
| Accent (Electric Green) | (0, 255, 100) | #00FF64 | CTAs, emphasis |
| Promo (Orange) | (255, 150, 0) | #FF9600 | Deals, alerts |
| Background (Deep Space) | (2, 5, 15) | #02050F | Default fill |
| Circuit (Soft Blue) | (20, 60, 120) | #143C78 | Traces, lines |

### 5.3 Gamma Correction

WS2812B LEDs have non-linear response. For perceptual uniformity:

```cpp
// Pre-computed gamma lookup table (optional optimization)
static const uint8_t gamma8[] = {
    0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,
    0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  1,  1,  1,  1,
    1,  1,  1,  1,  1,  1,  1,  1,  1,  2,  2,  2,  2,  2,  2,  2,
    2,  3,  3,  3,  3,  3,  3,  3,  4,  4,  4,  4,  4,  5,  5,  5,
    5,  6,  6,  6,  6,  7,  7,  7,  7,  8,  8,  8,  9,  9,  9, 10,
   10, 10, 11, 11, 11, 12, 12, 13, 13, 13, 14, 14, 15, 15, 16, 16,
   17, 17, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 24, 24, 25,
   25, 26, 27, 27, 28, 29, 29, 30, 31, 32, 32, 33, 34, 35, 35, 36,
   37, 38, 39, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 50,
   51, 52, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 66, 67, 68,
   69, 70, 72, 73, 74, 76, 77, 78, 80, 81, 82, 84, 85, 87, 88, 90,
   91, 93, 94, 96, 97, 99,100,102,104,105,107,109,110,112,114,115,
  117,119,121,122,124,126,128,130,132,134,136,138,140,142,144,146,
  148,150,152,154,156,158,160,162,164,167,169,171,174,176,178,181,
  183,185,188,190,193,195,198,200,203,205,208,211,213,216,219,221,
  224,227,230,233,235,238,241,244,247,250,253,255
};

uint8_t applyGamma(uint8_t value) {
    return gamma8[value];
}
```

**Note:** Currently not implemented to save memory. Can be added if visual quality requires it.

### 5.4 Color Utility Functions

```cpp
// Scale brightness (0-255 scale factor)
void nscale8(CRGB* leds, uint16_t num, uint8_t scale);

// Fade to black (higher rate = faster fade)
void fadeToBlackBy(CRGB* leds, uint16_t num, uint8_t rate);

// Beat-synchronized sine wave
uint8_t beatsin8(uint8_t bpm, uint8_t lowest, uint8_t highest,
                 uint32_t timebase = 0, uint8_t phaseOffset = 0);

// HSV to RGB
CHSV hsv2rgb(CHSV hsv);
CRGB hsv2rgb_spectrum(CHSV hsv);
```

---

## 6. Coordinate System

### 6.1 Display Layout

```
Physical Layout (4 panels, 2x2 arrangement):

    Panel 0          Panel 1
+---------------+---------------+
| (0,0)         | (32,0)        |
|    32x8       |    32x8       |
|               |               |
+---------------+---------------+
| (0,8)         | (32,8)        |
|    32x8       |    32x8       |
|               |               |
+---------------+---------------+
    Panel 2          Panel 3

Effective Resolution: 64 (W) x 16 (H) = 1024 LEDs
```

### 6.2 Serpentine Wiring

LEDs are wired in serpentine pattern (alternating direction per row):

```
Row 0:  LED 0 ----> LED 63    (Left to Right)
Row 1:  LED 127 <---- LED 64  (Right to Left)
Row 2:  LED 128 ----> LED 191 (Left to Right)
Row 3:  LED 255 <---- LED 192 (Right to Left)
...and so on
```

### 6.3 Coordinate Mapping Function

```cpp
/**
 * Convert XY coordinates to LED index for serpentine layout
 *
 * @param x X coordinate (0-63)
 * @param y Y coordinate (0-15)
 * @return LED index (0-1023)
 */
uint16_t XY(uint8_t x, uint8_t y) {
    // Bounds check
    if (x >= PANEL_WIDTH || y >= PANEL_HEIGHT) {
        return NUM_LEDS - 1;  // Safe fallback
    }

    uint16_t index;
    if (y % 2 == 0) {
        // Even rows: left to right
        index = (y * PANEL_WIDTH) + x;
    } else {
        // Odd rows: right to left
        index = (y * PANEL_WIDTH) + (PANEL_WIDTH - 1 - x);
    }

    return index;
}
```

### 6.4 Panel-Aware Mapping (Alternative)

For multi-panel configurations where physical panel boundaries matter:

```cpp
/**
 * Panel-aware coordinate mapping
 * Accounts for 4-panel (2x2) arrangement
 */
uint16_t XY_Panel(uint8_t x, uint8_t y) {
    if (x >= PANEL_WIDTH || y >= PANEL_HEIGHT) {
        return NUM_LEDS - 1;
    }

    // Determine which panel (0-3)
    uint8_t panelX = x / SINGLE_PANEL_WIDTH;  // 0 or 1
    uint8_t panelY = y / SINGLE_PANEL_HEIGHT; // 0 or 1
    uint8_t panel = panelY * 2 + panelX;

    // Local coordinates within panel
    uint8_t localX = x % SINGLE_PANEL_WIDTH;  // 0-31
    uint8_t localY = y % SINGLE_PANEL_HEIGHT; // 0-7

    // Serpentine within panel
    uint16_t localIndex;
    if (localY % 2 == 0) {
        localIndex = localY * SINGLE_PANEL_WIDTH + localX;
    } else {
        localIndex = localY * SINGLE_PANEL_WIDTH +
                     (SINGLE_PANEL_WIDTH - 1 - localX);
    }

    // Global index
    return (panel * 256) + localIndex;
}
```

### 6.5 Visual Coordinate Reference

```
    X: 0    10   20   30   40   50   60   63
Y:  +----+----+----+----+----+----+----+----+
0   | *                                *   |
1   |   *                            *     |
2   |     *                        *       |
3   |       *                    *         |
4   |         *                *           |
5   |           *            *             |
6   |             *        *               |
7   |               *    *                 |
8   |                 **                  |
9   |               *    *                 |
10  |             *        *               |
11  |           *            *             |
12  |         *                *           |
13  |       *                    *         |
14  |     *                        *       |
15  | *                                *   |
    +----+----+----+----+----+----+----+----+
```

---

## 7. Power Budgeting Strategy

### 7.1 Power Calculation Model

```cpp
/**
 * Estimate power consumption for current frame
 *
 * Power = Sum of (LED brightness * color intensity) for all LEDs
 *
 * @return Estimated current in milliamps
 */
uint32_t estimateCurrentDraw() {
    uint32_t totalCurrent = 0;

    for (uint16_t i = 0; i < NUM_LEDS; i++) {
        // Per-channel current (approximate)
        uint8_t r = leds[i].r;
        uint8_t g = leds[i].g;
        uint8_t b = leds[i].b;

        // 20mA per channel at full brightness
        uint32_t ledCurrent = ((r + g + b) * 20) / 255;
        totalCurrent += ledCurrent;
    }

    return totalCurrent;
}
```

### 7.2 Per-Pattern Power Budget

| Pattern | Brightness | Active LEDs (est.) | Power (W) | Current (A) |
|---------|------------|-------------------|-----------|-------------|
| Idle | 30% | ~15% (153) | 2.3W | 0.46A |
| Services | 45% | ~25% (256) | 5.8W | 1.16A |
| Promo | 65% | ~40% (410) | 13.4W | 2.68A |
| TechWave | 50% | ~30% (307) | 7.7W | 1.54A |
| Logo | 25% | ~20% (205) | 2.6W | 0.52A |

### 7.3 Dynamic Power Limiting

```cpp
/**
 * Automatic brightness limiting based on frame content
 * Prevents overcurrent during bright frames
 */
void applyPowerLimiting() {
    uint32_t currentEstimate = estimateCurrentDraw();
    uint32_t maxCurrent = MAX_CURRENT_AMPS * 1000;  // 8000mA

    if (currentEstimate > maxCurrent) {
        // Calculate required scale factor
        uint8_t scale = (maxCurrent * 255) / currentEstimate;

        // Apply global dimming
        nscale8(leds, NUM_LEDS, scale);
    }
}
```

### 7.4 Power Safety Rules

1. **Never exceed 65% global brightness** (BRIGHTNESS_MAX = 166)
2. **Pattern-specific brightness caps** prevent accidental overcurrent
3. **FastLED power management** (optional): `setDither(0)` for stability
4. **Safe margin**: 80% of PSU capacity = 8A max continuous

### 7.5 Power Consumption Formula

```
For a single LED at brightness B (0-255):

Current_per_LED = (R + G + B) / 255 * 60mA * (B / 255)

Where:
- R, G, B are color channel values (0-255)
- 60mA is max current at full white
- B is global brightness

Example: Blue LED (0, 100, 255) at 65% brightness:
Current = (0 + 100 + 255) / 255 * 60mA * (166 / 255)
        = 1.39 * 60mA * 0.65
        = 54.2mA (per LED at max)
```

---

## 8. Performance Targets

### 8.1 Frame Timing Budget

| Operation | Target Time | Maximum |
|-----------|-------------|---------|
| Pattern Update | <5ms | 10ms |
| LED Data Transfer | ~1.3ms | 2ms |
| Total Frame | <33ms | 66ms |

### 8.2 Memory Budget

| Component | Size | Notes |
|-----------|------|-------|
| LED Buffer (primary) | 3,072 bytes | 1024 LEDs x 3 bytes |
| Transition Buffer | 3,072 bytes | Optional, for blending |
| Pattern State | ~100-500 bytes | Per pattern |
| FastLED Overhead | ~500 bytes | Library internal |
| **Total Static** | ~7,000 bytes | Conservative estimate |
| **Available Heap** | ~200KB | ESP32 typical |

### 8.3 Performance Metrics

| Metric | Target | Measurement Method |
|--------|--------|-------------------|
| Frame Rate (Fast) | 40 FPS | `1000 / frameInterval` |
| Frame Rate (Default) | 30 FPS | `1000 / frameInterval` |
| Frame Rate (Slow) | 15 FPS | `1000 / frameInterval` |
| Frame Jitter | <5ms | `millis()` variance |
| Memory Fragmentation | <10% | ESP32 heap analysis |

### 8.4 Optimization Techniques

1. **Avoid floating-point** in tight loops
2. **Use lookup tables** for sin/cos (FastLED provides `sin8()`, `cos8()`)
3. **Minimize memory allocations** (pre-allocate in `init()`)
4. **Bounds check elimination** where safe
5. **Direct buffer access** for performance-critical sections

---

## 9. Pattern Specifications

### 9.1 Pattern Overview Table

| # | Pattern | Interval | Brightness | Power | Memory | FPS |
|---|---------|----------|------------|-------|--------|-----|
| 0 | Idle (Circuit) | 66ms | 30% | 2.3W | 120B | 15 |
| 1 | Services | 33ms | 45% | 5.8W | 80B | 30 |
| 2 | Promo | 25ms | 65% | 13.4W | 60B | 40 |
| 3 | TechWave | 33ms | 50% | 7.7W | 100B | 30 |
| 4 | Logo | 100ms | 25% | 2.6W | 40B | 10 |

### 9.2 Detailed Pattern Specifications

---

#### Pattern 0: IdlePattern (Circuit Board)

**Purpose:** Ambient background effect during idle periods

**Visual Description:**
- Simulated circuit board traces
- Pulsing nodes at random positions
- Slow, meditative movement

**Technical Specifications:**

| Parameter | Value |
|-----------|-------|
| Frame Interval | 66ms (15 FPS) |
| Brightness | 30% (50/166) |
| Estimated Power | 2.3W |
| Memory Usage | 120 bytes |

**State Variables:**
```cpp
uint8_t pulsePhase;           // 1 byte
uint16_t tracePosition;       // 2 bytes
uint8_t nodePositions[20];    // 20 bytes
uint8_t nodeCount;            // 1 byte
uint32_t lastPulseTime;       // 4 bytes
// Total: ~28 bytes + overhead
```

**Algorithm:**
1. Fade buffer by 15/256 each frame
2. Draw 8 horizontal/vertical traces with fade
3. Draw 15 pulsing nodes at random positions
4. Increment trace position by 3 pixels

**Color Usage:**
- Trace color: Soft blue (20, 60, 120)
- Node color: Cyan pulse (0, pulseValue, pulseValue)
- Background: Deep space (2, 5, 15)

---

#### Pattern 1: ServicesPattern (Scrolling Services)

**Purpose:** Display scrolling list of Baitech services

**Visual Description:**
- Horizontal scrolling text
- Service names: "CCTV SYSTEMS", "TV MOUNTING", etc.
- Decorative border frame
- Service indicator dots

**Technical Specifications:**

| Parameter | Value |
|-----------|-------|
| Frame Interval | 33ms (30 FPS) |
| Brightness | 45% (75/166) |
| Estimated Power | 5.8W |
| Memory Usage | 80 bytes |

**State Variables:**
```cpp
int16_t scrollPosition;       // 2 bytes
uint8_t currentServiceIndex;  // 1 byte
uint32_t lastScrollTime;      // 4 bytes
uint16_t totalTextWidth;      // 2 bytes
// Total: ~9 bytes + font data
```

**Algorithm:**
1. Clear buffer with background color
2. Draw decorative frame (2 pixels wide)
3. Draw current service text at scrollPosition
4. Decrement scrollPosition by SCROLL_SPEED
5. When text fully exits left, advance to next service

**Font Specifications:**
- Character size: 5x6 pixels
- Character spacing: 1 pixel
- Supported: A-Z uppercase, space
- Font data stored in PROGMEM (flash)

**Services Displayed:**
1. "CCTV SYSTEMS"
2. "TV MOUNTING"
3. "COMPUTER REPAIR"
4. "NETWORK SETUP"

---

#### Pattern 2: PromoPattern (Flash Deals)

**Purpose:** Attention-grabbing promotional display

**Visual Description:**
- Flashing "HOT DEAL!" banner
- Color cycling sparkles
- High contrast for visibility
- Animated price indicators

**Technical Specifications:**

| Parameter | Value |
|-----------|-------|
| Frame Interval | 25ms (40 FPS) |
| Brightness | 65% (166/166 - MAX) |
| Estimated Power | 13.4W |
| Memory Usage | 60 bytes |

**State Variables:**
```cpp
uint16_t step;                // 2 bytes
uint8_t flashState;           // 1 byte
uint32_t lastFlashTime;       // 4 bytes
uint8_t currentDeal;          // 1 byte
uint8_t dealHue;              // 1 byte
uint8_t sparkleDensity;       // 1 byte
// Total: ~10 bytes
```

**Algorithm:**
1. Toggle flash state every 200ms
2. Clear/fade buffer based on flash state
3. Draw "HOT DEAL!" banner with border
4. Add random sparkles (10 per frame)
5. Cycle dealHue for color variation

**Power Considerations:**
- Uses MAXIMUM brightness (65%)
- Monitor for thermal issues
- Average power ~13W (within 40W budget)

---

#### Pattern 3: TechWavePattern (Data Stream)

**Purpose:** Tech-themed flowing data visualization

**Visual Description:**
- Multiple sine waves at different phases
- Particle streams with trails
- Cyan/blue color scheme
- Represents "data flow" concept

**Technical Specifications:**

| Parameter | Value |
|-----------|-------|
| Frame Interval | 33ms (30 FPS) |
| Brightness | 50% (83/166) |
| Estimated Power | 7.7W |
| Memory Usage | 100 bytes |

**State Variables:**
```cpp
uint8_t wavePhase;                      // 1 byte
uint16_t particlePositions[5];          // 10 bytes
uint8_t particleSpeeds[5];              // 5 bytes
uint8_t particleHues[5];                // 5 bytes
// Total: ~21 bytes
```

**Algorithm:**
1. Fade buffer by 20/256 each frame
2. Draw 5 sine waves with different phases
3. Update and draw 5 particles with trails
4. Increment wavePhase by 2 each frame

**Wave Parameters:**
- Base Y positions: 2, 5, 8, 11, 14
- Wave amplitude: +/- 4 pixels
- Particle trail length: 8 pixels

---

#### Pattern 4: LogoPattern (Brand Display)

**Purpose:** Static brand logo with subtle animation

**Visual Description:**
- "BAITECH" text centered
- Decorative lines above/below
- Corner glow effects
- Breathing brightness pulse

**Technical Specifications:**

| Parameter | Value |
|-----------|-------|
| Frame Interval | 100ms (10 FPS) |
| Brightness | 25% (42/166) |
| Estimated Power | 2.6W |
| Memory Usage | 40 bytes |

**State Variables:**
```cpp
bool logoDrawn;               // 1 byte
uint16_t pulsePosition;       // 2 bytes
uint8_t baseBrightness;       // 1 byte
uint8_t glowPhase;            // 1 byte
// Total: ~5 bytes
```

**Algorithm:**
1. Draw logo once on init (cached)
2. Apply breathing pulse effect (8 BPM)
3. Draw animated corner glow
4. Minimal per-frame updates

**Logo Font:**
- Custom 8x7 pixel font for BAITECH letters
- Letters: B, A, I, T, E, C, H
- Centered at Y = (16-7)/2 = 4

---

## 10. Memory Architecture

### 10.1 Memory Map

```
ESP32 Memory Layout (Approximate)

+------------------------+ 0x3Fxxxxxx
|   LED Buffer (3KB)     |
|   leds[1024]           |
+------------------------+
|   Transition Buffer    |
|   oldBuffer[1024]      | (3KB, optional)
+------------------------+
|   Pattern Instances    |
|   - IdlePattern        |
|   - ServicesPattern    |
|   - PromoPattern       |
|   - TechWavePattern    |
|   - LogoPattern        |
+------------------------+
|   FastLED Internal     |
|   - Color correction   |
|   - DMA buffers        |
+------------------------+
|   Stack / Heap         |
|   - Local variables    |
|   - Dynamic alloc      |
+------------------------+
```

### 10.2 Memory Optimization Strategies

| Strategy | Application |
|----------|-------------|
| PROGMEM | Store font data in flash (not RAM) |
| Packed structs | Minimize padding in state structs |
| Reuse buffers | Single LED buffer shared by all patterns |
| Lazy allocation | Allocate transition buffer only when needed |
| uint8_t preference | Use smallest sufficient integer type |

### 10.3 Memory Safety

```cpp
// Always bounds-check array access
if (x < PANEL_WIDTH && y < PANEL_HEIGHT) {
    uint16_t idx = XY(x, y);
    if (idx < NUM_LEDS) {
        leds[idx] = color;
    }
}
```

---

## 11. Rendering Pipeline

### 11.1 Pipeline Stages

```
+------------------+
| 1. FRAME START   |
+------------------+
         |
         v
+------------------+
| 2. PATTERN UPDATE|
|    - Clear/fade  |
|    - Draw shapes |
|    - Apply effects|
+------------------+
         |
         v
+------------------+
| 3. POWER LIMIT   |
|    (optional)    |
+------------------+
         |
         v
+------------------+
| 4. BRIGHTNESS    |
|    FastLED.show()|
+------------------+
         |
         v
+------------------+
| 5. FRAME END     |
|    Wait for next |
+------------------+
```

### 11.2 Drawing Primitives

| Primitive | Function | Implementation |
|-----------|----------|----------------|
| Point | `leds[XY(x,y)] = color` | Direct access |
| Line | `drawLine(x0,y0,x1,y1,color)` | Bresenham's algorithm |
| Rectangle | `drawRect(x,y,w,h,color)` | 4 lines |
| Filled Rect | `fillRect(x,y,w,h,color)` | Nested loops |
| Circle | `drawCircle(x,y,r,color)` | Midpoint algorithm |
| Text | `drawText(str,x,y,color)` | Font lookup + blit |

### 11.3 Effects Library

| Effect | Function | Parameters |
|--------|----------|------------|
| Fade | `fadeToBlackBy(leds, n, rate)` | rate: 0-255 |
| Blur | `blur1d(leds, n, blurAmount)` | Horizontal only |
| Scale | `nscale8(leds, n, scale)` | scale: 0-255 |
| Rainbow | `fill_rainbow(leds, n, hue, delta)` | HSV based |

---

## 12. Extension Guidelines

### 12.1 Adding New Patterns

1. **Create class** inheriting from `Pattern`
2. **Implement** `init()` and `update()` methods
3. **Define** brightness and frame interval
4. **Register** in `AnimationEngine::init()`
5. **Update** `PATTERN_COUNT` constant

```cpp
class NewPattern : public Pattern {
public:
    NewPattern()
        : Pattern("NewPattern", percentToBrightness(40), 33) {
        // Initialize state
    }

    void init() override {
        // Reset state
        initialized = true;
        fill_solid(leds, NUM_LEDS, BRAND_COLOR_BACKGROUND);
    }

    void update() override {
        // Render frame
        // IMPORTANT: Never call delay()
    }
};
```

### 12.2 Adding New Effects

For modern effects like Perlin noise, particle systems, etc.:

#### Perlin Noise

```cpp
// FastLED provides simplex noise
#include "noise.h"

void drawPerlinNoise() {
    for (uint8_t x = 0; x < PANEL_WIDTH; x++) {
        for (uint8_t y = 0; y < PANEL_HEIGHT; y++) {
            uint8_t noise = inoise8(x * 20, y * 20, millis() / 16);
            uint8_t hue = map(noise, 0, 255, 160, 220);  // Cyan-blue range
            leds[XY(x, y)] = CHSV(hue, 255, noise);
        }
    }
}
```

#### Particle System

```cpp
struct Particle {
    uint16_t x, y;        // Position (fixed-point)
    int16_t vx, vy;       // Velocity
    uint8_t life;         // Remaining frames
    uint8_t hue;          // Color
};

#define MAX_PARTICLES 32
Particle particles[MAX_PARTICLES];

void updateParticles() {
    for (uint8_t i = 0; i < MAX_PARTICLES; i++) {
        if (particles[i].life > 0) {
            // Update position
            particles[i].x += particles[i].vx;
            particles[i].y += particles[i].vy;

            // Draw
            uint8_t brightness = particles[i].life * 4;
            leds[XY(particles[i].x >> 8, particles[i].y >> 8)] =
                CHSV(particles[i].hue, 255, brightness);

            particles[i].life--;
        }
    }
}
```

#### Wave Interference

```cpp
void drawWaveInterference() {
    for (uint8_t x = 0; x < PANEL_WIDTH; x++) {
        for (uint8_t y = 0; y < PANEL_HEIGHT; y++) {
            // Two wave sources
            uint8_t d1 = sqrt16((x - 16) * (x - 16) + (y - 8) * (y - 8));
            uint8_t d2 = sqrt16((x - 48) * (x - 48) + (y - 8) * (y - 8));

            uint8_t wave1 = sin8(d1 * 8 - millis() / 4);
            uint8_t wave2 = sin8(d2 * 8 - millis() / 4);

            uint8_t combined = (wave1 + wave2) / 2;
            leds[XY(x, y)] = CHSV(160, 200, combined);
        }
    }
}
```

#### Gradient Blends

```cpp
void drawGradientBlend() {
    for (uint8_t x = 0; x < PANEL_WIDTH; x++) {
        // Blend between two colors
        uint8_t blend = x * 255 / PANEL_WIDTH;
        CRGB color = blend(BRAND_COLOR_PRIMARY, BRAND_COLOR_SECONDARY, blend);

        for (uint8_t y = 0; y < PANEL_HEIGHT; y++) {
            leds[XY(x, y)] = color;
        }
    }
}
```

#### Text Scrolling with Custom Fonts

```cpp
// Define custom font in PROGMEM
const uint8_t customFont[][5] PROGMEM = {
    // A-Z definitions (5x6 font)
    {0x0E, 0x11, 0x1F, 0x11, 0x11}, // A
    // ... more letters
};

void drawCustomText(const char* text, int16_t x, uint8_t y, CRGB color) {
    int16_t currentX = x;
    for (uint8_t i = 0; text[i] != '\0'; i++) {
        uint8_t charIndex = text[i] - 'A';
        for (uint8_t row = 0; row < 6; row++) {
            uint8_t rowData = pgm_read_byte(&customFont[charIndex][row]);
            for (uint8_t col = 0; col < 5; col++) {
                if (rowData & (1 << (4 - col))) {
                    int16_t px = currentX + col;
                    if (px >= 0 && px < PANEL_WIDTH) {
                        leds[XY(px, y + row)] = color;
                    }
                }
            }
        }
        currentX += 6;  // Char width + spacing
    }
}
```

### 12.3 Performance Optimization Checklist

When adding new patterns:

- [ ] No `delay()` calls - use `millis()` timing
- [ ] Bounds checking on all array access
- [ ] Memory usage within budget
- [ ] Brightness respects pattern cap
- [ ] `init()` properly resets all state
- [ ] Frame time within target (<33ms typical)
- [ ] Tested in simulator before hardware

---

## Appendix A: Configuration Constants

```cpp
// Hardware
#define NUM_LEDS           1024
#define PANEL_WIDTH        64
#define PANEL_HEIGHT       16
#define DATA_PIN           18

// Power
#define BRIGHTNESS_MAX     166    // 65% of 255
#define MAX_CURRENT_AMPS   8.0

// Timing (milliseconds)
#define FRAME_INTERVAL_DEFAULT  33
#define FRAME_INTERVAL_FAST     25
#define FRAME_INTERVAL_SLOW     66
#define TRANSITION_DURATION_MS  500

// Brightness by pattern (%)
#define BRIGHTNESS_IDLE_PERCENT     30
#define BRIGHTNESS_SERVICES_PERCENT 45
#define BRIGHTNESS_PROMO_PERCENT    65
#define BRIGHTNESS_TECHWAVE_PERCENT 50
#define BRIGHTNESS_LOGO_PERCENT     25
```

---

## Appendix B: File Structure

```
baitech-led-branding/
+-- firmware/
|   +-- baitech_led.ino      # Main entry point
|   +-- config.h             # Hardware/config constants
|   +-- patterns.h           # Pattern class declarations
|   +-- patterns.cpp         # Pattern implementations
|   +-- animation_engine.h   # Engine declaration
|   +-- animation_engine.cpp # Engine implementation
+-- simulator/
|   +-- baitech_simulator.py # Python simulator
+-- docs/
|   +-- ARCHITECTURE_SPEC.md # This document
|   +-- PROJECT_REQUIREMENTS.md
|   +-- README.md
```

---

## Appendix C: Simulator-Firmware Parity

To ensure simulator matches firmware output:

| Aspect | Firmware | Simulator | Match Status |
|--------|----------|-----------|--------------|
| Coordinate mapping | XY() function | xy_to_index() | Verified |
| Color palette | CRGB values | RGB tuples | Verified |
| Frame timing | millis() based | time.time() based | Equivalent |
| Brightness | 0-166 capped | 0-166 capped | Verified |
| Serpentine layout | Yes | Yes | Verified |

---

## Document Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-20 | System Architect | Initial specification |

---

**End of Architecture Specification Document**
