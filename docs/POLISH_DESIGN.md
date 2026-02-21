# Baitech LED Branding - Pattern Polish Design Specification

## Document Overview

**Project**: Baitech Physical Shop LED Display - Pattern Redesign
**Location**: Nairobi, Kenya
**Website**: https://baitech.co.ke
**Created**: 2026-02-21
**Version**: 2.0 - Polish Update

---

## Global Requirements

### 1. REMOVE ALL PRICES

Services are price-relative only. No price displays anywhere in any pattern.

**Before (REMOVE)**:
```
CCTV SYSTEMS - Ksh 2,999
```

**After (KEEP)**:
```
CCTV SYSTEMS
```

### 2. Optimize Spacing for Maximum Clarity

- Minimum 2px spacing between text elements
- Minimum 1px spacing between UI elements
- Increase character spacing from 0px to 1px for readability
- Vertical centering of all text content

### 3. Website Reference

Add "baitech.co.ke" reference in appropriate patterns:
- Pattern 3 (Promo): Bottom sliding animation
- Pattern 5 (Logo): After "BAITECH" text
- Pattern 6 (Confetti/Thank You): Below main message

---

## Display Hardware Specifications

```
Display Panel: 64x16 RGB LED Matrix
Total LEDs: 1024 (64 columns x 16 rows)
LED Type: WS2812B (addressable RGB)
Controller: ESP32 DevKit V1

Coordinate System:
- X: 0-63 (left to right)
- Y: 0-15 (top to bottom)
- Origin: Top-left corner (0,0)
```

---

## Pattern 1: ServicesGrid - VERTICAL SCROLL REDESIGN

### Overview

```
Name: SERVICES_VERTICAL_SCROLL
Purpose: Display services one at a time, scrolling vertically
Previous: 3-column squeezed layout
NEW: Single service centered, scrolling UP (like movie credits)
```

### Animation Behavior

```
Direction: UP (bottom to top)
Movement: Continuous smooth scroll
Display Duration: ~2 seconds per service fully visible
Gap Between Services: 6 pixels (provides visual separation)
```

### Services List (NO PRICES)

```
INDEX | SERVICE NAME
------+------------------
0     | CCTV SYSTEMS
1     | TV MOUNTING
2     | PC REPAIR
3     | NETWORK SETUP
4     | HOME THEATER
5     | SOLAR POWER
6     | PHONE REPAIR
7     | DATA RECOVERY
8     | SMART HOME
9     | IT SUPPORT
10    | LED BRANDING
```

### Layout Specification

```
+------------------------------------------------------------------+
|                                            ^                      |
|                                            |                      |
|     [Previous service scrolling out]       | SCROLL              |
|                                            | DIRECTION           |
|                                            | (UP)                |
|  +--------------------------------------------------+            |
|  |              CCTV SYSTEMS                        |  <-- 12px height
|  |              (centered)                          |            |
|  +--------------------------------------------------+            |
|                                            |                      |
|     [6 pixel gap]                          |                      |
|                                            |                      |
|  +--------------------------------------------------+            |
|  |              TV MOUNTING                         |  <-- Next service
|  |              (scrolling in)                      |      entering
|  +--------------------------------------------------+            |
|                                            |                      |
|                                            v                      |
+------------------------------------------------------------------+

Frame Border: 2px from edges
Text Center Zone: X=8 to X=56 (48px usable width)
                 Y=2 to Y=14 (12px usable height)
```

### Pixel-Perfect Measurements

```yaml
Frame Border:
  top: 2px
  bottom: 2px
  left: 2px
  right: 2px
  color: NEON_CYAN (0, 220, 220)
  inner_shadow: CRGB(0, 30, 60)  # 1px inside

Text Specifications:
  font: 6x8 pixel font (larger than current 5x6)
  height: 8px
  width_variable: depends on service name length
  vertical_center: Y = 4 (starts at row 4, ends at row 11)
  horizontal_center: X = 32 - (text_width / 2)

Scroll Parameters:
  speed: 0.5 pixels per frame (smooth, readable)
  frame_interval: 33ms (~30 FPS)
  pixels_per_second: 15
  full_scroll_time: ~1 second per service
  visible_time_at_center: ~2 seconds
  total_cycle_time: ~35 seconds (11 services)

Brightness: 30% (49/255)
```

### Color Coding by Service

```yaml
CCTV SYSTEMS:   COLOR_SECURITY   (0, 80, 200)   # Alert Blue
TV MOUNTING:    COLOR_ENTERTAIN  (255, 200, 50) # Gold
PC REPAIR:      COLOR_COMPUTER   (0, 200, 220)  # Tech Cyan
NETWORK SETUP:  COLOR_NETWORK    (0, 220, 200)  # Network Cyan
HOME THEATER:   COLOR_ENTERTAIN  (255, 200, 50) # Gold
SOLAR POWER:    COLOR_SOLAR      (50, 255, 100) # Solar Green
PHONE REPAIR:   COLOR_MOBILE     (255, 150, 50) # Mobile Orange
DATA RECOVERY:  COLOR_COMPUTER   (0, 200, 220)  # Tech Cyan
SMART HOME:     COLOR_SMART      (100, 150, 255)# Smart Blue
IT SUPPORT:     COLOR_COMPUTER   (0, 200, 220)  # Tech Cyan
LED BRANDING:   COLOR_LED_BRAND  (180, 100, 255)# Neon Purple (animated shimmer)
```

### Implementation Details

```cpp
// Class: ServicesVerticalScrollPattern
// Inherits: Pattern

class ServicesVerticalScrollPattern : public Pattern {
private:
    float scrollY;              // Current Y position (float for smoothness)
    uint8_t currentService;     // Index of service at center
    uint32_t lastUpdateTime;    // millis() timing

    // Service heights with gaps
    const uint8_t SERVICE_HEIGHT = 10;  // 8px text + 2px padding
    const uint8_t GAP_HEIGHT = 6;

    // Calculate total scroll height
    // 11 services * 10px + 10 gaps * 6px = 110 + 60 = 170px
    const uint16_t TOTAL_SCROLL_HEIGHT = 170;

public:
    void init() override {
        scrollY = PANEL_HEIGHT;  // Start below visible area
        currentService = 0;
        lastUpdateTime = millis();
    }

    void update() override {
        uint32_t now = millis();
        float deltaTime = (now - lastUpdateTime) / 1000.0;
        lastUpdateTime = now;

        // Scroll up
        scrollY -= 15.0 * deltaTime;  // 15 pixels per second

        // Reset when all services scrolled
        if (scrollY < -TOTAL_SCROLL_HEIGHT) {
            scrollY = PANEL_HEIGHT;
        }

        // Render services at calculated positions
        renderServices();
    }
};
```

---

## Pattern 2: Services Scroll - FIX GAPS (Horizontal)

### Overview

```
Name: SERVICES_SCROLL_CONTINUOUS
Purpose: Fix blank screens by using comma-separated format
Issue: Previous version had gaps between services causing blank screens
Fix: Continuous comma-separated scroll, no gaps
```

### Format Change

**BEFORE (causes gaps)**:
```
CCTV SYSTEMS          [blank gap]          TV MOUNTING
```

**AFTER (continuous)**:
```
CCTV SYSTEMS, TV MOUNTING, PC REPAIR, NETWORK SETUP, HOME THEATER, SOLAR POWER, PHONE REPAIR, DATA RECOVERY, SMART HOME, IT SUPPORT, LED BRANDING
```

### Layout Specification

```
+------------------------------------------------------------------+
|  +-+-+                                                          |
|  | | |  <- 2px frame                                            |
|  +-+-+                                                          |
|    CCTV SYSTEMS, TV MOUNTING, PC REPAIR, NETWORK SETUP, ...     |
|    ^^^^^^^^^^^^                                                  |
|    Service name in its color                                     |
|                 ^ comma in white                                 |
|                   ^^^^^^^^^^^^                                   |
|                   Next service in its color                      |
+------------------------------------------------------------------+

Text Row: Y = 4 to Y = 9 (6px height, vertically centered)
Frame: 2px border on all sides
```

### Pixel-Perfect Measurements

```yaml
Scroll Direction: Left (right to left)
Speed: 1.0 pixel per frame
Frame Interval: 33ms

Text Specifications:
  font_height: 6px
  font_width: 5px per character (average)
  comma_width: 3px
  service_gap: 4px (after comma + space)

Color Rules:
  Service names: Each in its designated color
  Commas: WHITE (255, 255, 255) at 50% brightness
  Frame: NEON_CYAN (0, 220, 220)

Text String (full):
  "CCTV SYSTEMS, TV MOUNTING, PC REPAIR, NETWORK SETUP, HOME THEATER, SOLAR POWER, PHONE REPAIR, DATA RECOVERY, SMART HOME, IT SUPPORT, LED BRANDING"

Estimated total width:
  CCTV SYSTEMS (11 chars * 5) = 55px
  + comma space = 7px
  + TV MOUNTING (11 * 5) = 55px
  + comma space = 7px
  ... (11 services total)
  Total: ~700px

Scroll time: 700px / 30px/s = ~23 seconds per cycle

Brightness: 45% (75/255)
```

### Service Indicator Dots

```yaml
Position: Bottom row (Y = 14)
Spacing: 5px between dots
Current Service: Full brightness in service color
Other Services: Dim (30, 30, 30)

Layout:
  Dot 0  Dot 1  Dot 2  ... Dot 10
  X=3    X=8    X=13       X=53

When "CCTV SYSTEMS" is at center: Dot 0 is bright
When "TV MOUNTING" is at center: Dot 1 is bright
etc.
```

---

## Pattern 3: Promo - REDUCE MARGINS + WEBSITE REFERENCE

### Overview

```
Name: PROMO_SLIDING
Purpose: Eye-catching promotional display with more content space
Changes:
  - Frame margin: 3px -> 1px (more content space)
  - Add "baitech.co.ke" sliding animation
  - Enhanced visibility
```

### Layout Comparison

**BEFORE (3px margins)**:
```
+------------------------------------------------------------------+
|   +----------------------------------------------------------+   |
|   |                                                          |   |
|   |  [Content area: 58px x 10px]                             |   |
|   |                                                          |   |
|   +----------------------------------------------------------+   |
+------------------------------------------------------------------+
Usable: 58px x 10px
```

**AFTER (1px margins)**:
```
+------------------------------------------------------------------+
| +--------------------------------------------------------------+ |
| |                                                              | |
| | [Content area: 62px x 14px]                                  | |
| |                                                              | |
| +--------------------------------------------------------------+ |
+------------------------------------------------------------------+
Usable: 62px x 14px (7% more horizontal, 40% more vertical)
```

### Pixel-Perfect Layout

```yaml
Frame Border:
  width: 1px (reduced from 3px)
  color: PROMO_ORANGE (255, 150, 0)
  flash_rate: 200ms (alternates with GOLD_ACCENT)

Content Zones:
  Deal Text Zone:
    x: 2 to 61 (60px width)
    y: 2 to 7 (6px height)
    font: 5x6 promo font
    text: "HOT DEAL!" or rotating promo text

  Product Zone:
    x: 2 to 61
    y: 8 to 11 (4px height)
    font: 4x5 compact font
    text: Product name

  Website Zone (NEW):
    x: slides from 64 to -60 (sliding left)
    y: 13 (bottom row, just inside frame)
    font: 3x5 tiny font
    text: "baitech.co.ke"
    color: WHITE at 80% brightness
    animation: continuous slide left to right

Brightness: 65% (166/255 - maximum allowed)
```

### Sliding Website Animation

```
Time 0ms:     |                                        baitech.co.ke|
Time 1000ms:  |                            baitech.co.ke            |
Time 2000ms:  |                baitech.co.ke                        |
Time 3000ms:  |    baitech.co.ke                                    |
Time 4000ms:  |baitech.co.ke                                        |
Time 5000ms:  |                                                    b| (loops)
                ^                                                  ^
                X=0                                                X=63
```

```cpp
// Website sliding implementation
void drawSlidingWebsite() {
    uint32_t cycleTime = 5000;  // 5 seconds to cross screen
    uint32_t currentTime = millis() % cycleTime;
    float progress = currentTime / (float)cycleTime;

    // Start at X=64 (off right), end at X=-60 (off left)
    int16_t textX = 64 - (int16_t)(progress * 124);  // 64 + 60 = 124px travel

    const char* website = "baitech.co.ke";
    CRGB webColor = CRGB(200, 200, 200);  // 80% white

    drawTinyText(website, textX, 13, webColor);
}
```

### Content Structure

```yaml
Promo Cycle (10 seconds):
  - Frames 0-2000ms: "HOT DEAL!" with sparkles
  - Frames 2000-4000ms: "SPECIAL OFFER" with sparkles
  - Frames 4000-6000ms: "GRAND SALE" with sparkles
  - Frames 6000-8000ms: "BEST PRICES" with sparkles
  - Frames 8000-10000ms: "VISIT US" with sparkles
  [Loop]

Sparkle Effect:
  count: 15 particles per frame
  color: random hue cycling
  duration: 100ms per sparkle
```

---

## Pattern 4: TechWave - REPLACE with Service Showcase

### Overview

```
Name: SERVICE_SHOWCASE (replaces TechWave)
Purpose: Display rotating service highlights with brand-relevant content
Previous: Generic data stream visualization
NEW: Animated service icons/names with tech feel
```

### Rationale for Replacement

TechWave's abstract data streams do not directly communicate Baitech's services. The new Service Showcase pattern will:
1. Show actual service names with visual flair
2. Maintain the "tech" aesthetic with particle effects
3. Provide more brand-relevant content to passersby

### Layout Specification

```
+------------------------------------------------------------------+
|                                                                  |
|    * * *         * * *          * * *          * * *             |
|   *     *       *     *        *     *        *     *            |
|  *   C   *     *   T   *      *   P   *      *   N   *           |
|  *   C   *     *   V   *      *   C   *      *   E   *           |
|   *  T  *       *  *  *        *  *  *        *  T  *            |
|    * * *    +---+* * *+--------+* * *+--------+* * *+---+         |
|             | CCTV SYSTEMS   TV MOUNTING   PC REPAIR |           |
|             +------------------------------------------+          |
|                     < baitech.co.ke >                           |
+------------------------------------------------------------------+

Layout:
  - Animated service icons (top)
  - Service name ticker (bottom)
  - Website reference (very bottom)
```

### Animation Sequence

```yaml
Phase 1: Icon Reveal (0-1500ms)
  - Circular icon container pulses in
  - Service letter appears in center
  - Particle burst around icon

Phase 2: Name Display (1500-3500ms)
  - Service name slides in below icon
  - Particles continue to orbit
  - Subtle glow effect on text

Phase 3: Transition (3500-4000ms)
  - Current service fades out
  - New service begins Phase 1

Service Cycle Time: 4 seconds per service
Total Cycle: 44 seconds (11 services)
```

### Pixel-Perfect Measurements

```yaml
Icon Container:
  center_x: 32
  center_y: 6
  radius: 5 pixels
  color: Service-specific color
  pulse_amplitude: 1 pixel

Service Name Banner:
  x: 4 to 60
  y: 12
  height: 3px (small font)
  color: WHITE at 70% brightness

Website Reference:
  x: centered (32 - text_width/2)
  y: 15 (bottom row)
  text: "baitech.co.ke"
  color: NEON_CYAN at 50% brightness
  animation: subtle pulse (breathe effect)

Particles:
  count: 8 particles orbiting icon
  speed: 2 pixels per frame
  trail_length: 3 pixels
  colors: Brand palette (blue, cyan, green)

Brightness: 50% (83/255)
```

### Color Assignment per Service

```cpp
// Icon colors and particle colors match service category
const CRGB SERVICE_SHOWCASE_COLORS[] = {
    CRGB(0, 80, 200),    // CCTV - Security Blue
    CRGB(255, 200, 50),  // TV Mounting - Gold
    CRGB(0, 200, 220),   // PC Repair - Cyan
    CRGB(0, 220, 200),   // Network - Teal
    CRGB(255, 200, 50),  // Home Theater - Gold
    CRGB(50, 255, 100),  // Solar - Green
    CRGB(255, 150, 50),  // Phone - Orange
    CRGB(0, 200, 220),   // Data Recovery - Cyan
    CRGB(100, 150, 255), // Smart Home - Blue
    CRGB(0, 200, 220),   // IT Support - Cyan
    CRGB(180, 100, 255), // LED Branding - Purple (special shimmer)
};
```

---

## Pattern 5: Logo - ENHANCED LETTER-BY-LETTER ANIMATION

### Overview

```
Name: LOGO_ANIMATED_REVEAL
Purpose: Dramatic brand reveal with sequential letter animation
Changes:
  - Letters slide in ONE BY ONE (not all at once)
  - Add ".co.ke" after BAITECH
  - More color variation and style
  - Letter-by-letter animated reveal
```

### Animation Sequence

```
Phase 1: Letter Reveal (0-4200ms)
  - Each letter slides in from top
  - 600ms per letter
  - Sequence: B -> A -> I -> T -> E -> C -> H

Phase 2: Domain Reveal (4200-5400ms)
  - ".co.ke" types in from right
  - 200ms per character
  - Sequence: . -> c -> o -> . -> k -> e

Phase 3: Hold & Pulse (5400-8000ms)
  - Full logo displayed
  - Subtle glow pulse animation
  - Color gradient sweep

Phase 4: Reset (8000ms)
  - Brief fade out
  - Restart at Phase 1
```

### Letter-by-Letter Timing

```yaml
Letter Reveal Schedule:
  B: 0-600ms      (starts off-screen top, slides to position)
  A: 600-1200ms   (waits, then slides)
  I: 1200-1800ms
  T: 1800-2400ms
  E: 2400-3000ms
  C: 3000-3600ms
  H: 3600-4200ms

Domain Reveal Schedule:
  .: 4200-4400ms  (types in from right)
  c: 4400-4600ms
  o: 4600-4800ms
  .: 4800-5000ms
  k: 5000-5200ms
  e: 5200-5400ms

Total Animation: 8000ms (8 seconds)
```

### Pixel-Perfect Layout

```
+------------------------------------------------------------------+
|                                                                  |
|     BBBBB                                                         |
|     B    B    AAAA        IIIII   TTTTTTT   EEEEE   CCCC   HHHHH  |
|     BBBBB    A    A        I        T       E       C      H    H |
|     B    B   AAAAAA        I        T       EEE     C      HHHHHH |
|     BBBBB    A    A       IIIII     T       EEEEE   CCCC   H    H |
|                                                                  |
|                       . c o . k e                                |
|                       <-13px---->                                |
+------------------------------------------------------------------+

Logo Layout:
  B: X=0, width=9px
  A: X=10, width=9px
  I: X=20, width=4px
  T: X=25, width=9px
  E: X=35, width=9px
  C: X=45, width=9px
  H: X=55, width=9px

Total logo width: 64px (fills entire width)
Logo Y position: 2-13 (12px height)

Domain Layout:
  X: 26 (centered, 13 characters at ~1px each + spacing)
  Y: 14 (bottom row, above frame)
  Font: 3x5 tiny font
  Text: ".co.ke"
```

### Color Variation by Letter

```yaml
Standard Colors (cycling):
  B: TECH_BLUE (0, 100, 255)
  A: NEON_CYAN (0, 220, 220)
  I: ELECTRIC_GREEN (0, 255, 100)
  T: TECH_BLUE (0, 100, 255)
  E: NEON_CYAN (0, 220, 220)
  C: TECH_BLUE (0, 100, 255)
  H: NEON_CYAN (0, 220, 220)

Domain Color:
  .co.ke: DIM_WHITE (100, 100, 120)

Glow Effect:
  Active letter: Glow radius 2px, color matches letter
  Completed letters: Subtle 1px glow
  Full logo: Unified glow sweep left to right
```

### Letter Slide Animation

```cpp
void drawAnimatedLogo(uint32_t time) {
    const char* letters = "BAITECH";
    const uint8_t xPositions[] = {0, 10, 20, 25, 35, 45, 55};
    const CRGB colors[] = {
        TECH_BLUE, NEON_CYAN, ELECTRIC_GREEN,
        TECH_BLUE, NEON_CYAN, TECH_BLUE, NEON_CYAN
    };

    for (uint8_t i = 0; i < 7; i++) {
        uint32_t letterStart = i * 600;
        uint32_t letterEnd = letterStart + 600;

        if (time < letterStart) {
            // Letter not yet visible - draw above screen
            drawChar(letters[i], xPositions[i], -12, colors[i]);
        } else if (time < letterEnd) {
            // Letter is sliding in
            float progress = (time - letterStart) / 600.0;
            int8_t y = -12 + (int8_t)(progress * 14);  // -12 to +2
            drawChar(letters[i], xPositions[i], y, colors[i]);

            // Add glow to sliding letter
            addGlow(xPositions[i], y, colors[i], 2);
        } else {
            // Letter in final position
            drawChar(letters[i], xPositions[i], 2, colors[i]);
        }
    }

    // Draw domain after all letters
    if (time >= 4200) {
        drawDomain(time - 4200);
    }
}

void drawDomain(uint32_t domainTime) {
    const char* domain = ".co.ke";

    // Reveal character by character
    uint8_t charsToShow = min(domainTime / 200, 6);

    for (uint8_t i = 0; i < charsToShow; i++) {
        drawTinyChar(domain[i], 26 + i * 6, 14, DIM_WHITE);
    }
}
```

### Brightness

```yaml
Base Brightness: 25% (41/255)
Peak during letter reveal: 35% (58/255)
Domain brightness: 30% (50/255)
Glow brightness: 15% (25/255)
```

---

## Pattern 6: Confetti - SLOW THANK YOU ANIMATION

### Overview

```
Name: THANK_YOU_GRACEFUL
Purpose: ONE TIME slow, graceful appreciation animation
Changes:
  - ONE TIME animation (not continuous loop)
  - Slow, graceful particle movement
  - Clear "THANK YOU" message
  - Add "baitech.co.ke" reference below
  - Slower particle speed and fade
```

### Animation Behavior Change

**BEFORE**: Continuous loop every 2 seconds with fast particles

**AFTER**: Single graceful animation, then hold

```yaml
Animation Timeline:
  0-500ms:    Center glow builds
  500-3000ms: Particles expand slowly outward
  3000-5000ms: Particles drift and fade
  5000-6000ms: "THANK YOU" fades in
  6000-7000ms: "baitech.co.ke" fades in
  7000-10000ms: Hold display (message visible)
  10000ms: Return to previous pattern
```

### Particle Behavior

```yaml
Particle Count: 40 (reduced from 60 for cleaner look)
Initial Burst: Single expansion from center (not multiple bursts)

Movement:
  initial_speed: 0.8 pixels per frame (slow, was 1.5-4.0)
  gravity: 0.05 pixels per frame (very gentle, was 0.2)
  drift: Random horizontal wobble +/- 0.1 pixels

Lifetime:
  min: 2000ms (was 800ms)
  max: 4000ms (was 1500ms)
  fade_start: 50% of lifetime
  fade_curve: Linear

Colors: Brand palette
  - TECH_BLUE (0, 100, 255)
  - NEON_CYAN (0, 220, 220)
  - ELECTRIC_GREEN (0, 255, 100)
  - PROMO_ORANGE (255, 150, 0)
  - GOLD_ACCENT (255, 200, 50)
```

### Layout Specification

```
+------------------------------------------------------------------+
|          *                                                        |
|      *       *              (graceful spread)                     |
|    *           *                                                  |
|   *    THANK YOU!     *                                          |
|    *           *                                                  |
|      *       *                                                    |
|          *                                                        |
|                                                                  |
|         baitech.co.ke                                            |
+------------------------------------------------------------------+

Message Layout:
  THANK YOU:
    X: Centered (32 - text_width/2) = 32 - 35 = -3 -> X=2
    Y: 4-9 (6px height)
    Font: 6x6 standard
    Color: WHITE (255, 255, 255) at 90% brightness
    Animation: Fade in over 1000ms

  baitech.co.ke:
    X: Centered (32 - 39/2) = 32 - 19 = 13
    Y: 13
    Font: 3x5 tiny font
    Color: NEON_CYAN (0, 220, 220) at 70% brightness
    Animation: Fade in 1000ms after THANK YOU
```

### Pixel-Perfect Measurements

```yaml
THANK YOU Text:
  T: 5px wide, 6px tall
  H: 5px wide, 6px tall
  A: 5px wide, 6px tall
  N: 5px wide, 6px tall
  K: 5px wide, 6px tall
  (space): 3px
  Y: 5px wide, 6px tall
  O: 5px wide, 6px tall
  U: 5px wide, 6px tall
  !: 3px wide, 6px tall
  Total width: 5+5+5+5+5+3+5+5+5+3 = 46px
  Start X: (64 - 46) / 2 = 9

baitech.co.ke Text:
  Tiny font: 3px wide, 5px tall
  12 characters: 12 * 3 + 11 * 1 (spacing) = 47px
  Start X: (64 - 47) / 2 = 8 (rounded)

Frame:
  None - full screen particle animation
```

### Implementation Details

```cpp
class ThankYouPattern : public Pattern {
private:
    enum State {
        BUILDING,
        EXPANDING,
        DRIFTING,
        MESSAGE_FADEIN,
        HOLDING,
        COMPLETE
    };

    State currentState;
    uint32_t stateStartTime;
    Particle particles[40];
    uint8_t particleCount;
    float messageAlpha;      // 0.0 to 1.0
    float websiteAlpha;      // 0.0 to 1.0

public:
    void init() override {
        currentState = BUILDING;
        stateStartTime = millis();
        particleCount = 0;
        messageAlpha = 0.0;
        websiteAlpha = 0.0;

        // Create particles at center
        createParticles();
    }

    void update() override {
        uint32_t elapsed = millis() - stateStartTime;

        switch (currentState) {
            case BUILDING:
                if (elapsed > 500) {
                    currentState = EXPANDING;
                    stateStartTime = millis();
                }
                drawCenterGlow(elapsed / 500.0);
                break;

            case EXPANDING:
                if (elapsed > 2500) {
                    currentState = DRIFTING;
                    stateStartTime = millis();
                }
                updateParticles();
                break;

            case DRIFTING:
                if (elapsed > 2000) {
                    currentState = MESSAGE_FADEIN;
                    stateStartTime = millis();
                }
                updateParticles();
                break;

            case MESSAGE_FADEIN:
                messageAlpha = min(elapsed / 1000.0, 1.0);
                if (elapsed > 1000) {
                    websiteAlpha = min((elapsed - 1000) / 1000.0, 1.0);
                }
                if (elapsed > 2000) {
                    currentState = HOLDING;
                    stateStartTime = millis();
                }
                updateParticles();
                drawMessage();
                break;

            case HOLDING:
                if (elapsed > 3000) {
                    currentState = COMPLETE;
                }
                drawMessage();
                break;

            case COMPLETE:
                // Signal pattern manager to switch
                break;
        }
    }

    void createParticles() {
        for (uint8_t i = 0; i < 40; i++) {
            particles[i].x = 32.0;  // Center X
            particles[i].y = 8.0;   // Center Y

            // Random angle
            float angle = random(360) * 3.14159 / 180.0;

            // Slow speed (0.8 px/frame max)
            float speed = 0.3 + random(50) / 100.0;

            particles[i].vx = cos(angle) * speed;
            particles[i].vy = sin(angle) * speed;

            // Random brand color
            particles[i].color = confettiColors[random(6)];

            // Long lifetime
            particles[i].life = 2000 + random(2000);
            particles[i].maxLife = particles[i].life;
        }
        particleCount = 40;
    }

    void updateParticles() {
        for (uint8_t i = 0; i < particleCount; i++) {
            // Move
            particles[i].x += particles[i].vx;
            particles[i].y += particles[i].vy;

            // Gentle gravity
            particles[i].vy += 0.05;

            // Decrease life
            particles[i].life -= 33;  // ~30 FPS

            // Draw if alive and on screen
            if (particles[i].life > 0) {
                uint8_t px = (uint8_t)particles[i].x;
                uint8_t py = (uint8_t)particles[i].y;

                if (px < 64 && py < 16) {
                    uint8_t alpha = (particles[i].life * 255) / particles[i].maxLife;
                    CRGB faded = particles[i].color;
                    faded.nscale8(alpha);
                    leds[XY(px, py)] = faded;
                }
            }
        }
    }

    void drawMessage() {
        // Draw "THANK YOU!" with alpha
        if (messageAlpha > 0) {
            CRGB msgColor = CRGB(
                255 * messageAlpha,
                255 * messageAlpha,
                255 * messageAlpha
            );
            drawText("THANK YOU!", 9, 4, msgColor);
        }

        // Draw "baitech.co.ke" with alpha
        if (websiteAlpha > 0) {
            CRGB webColor = CRGB(
                0,
                220 * websiteAlpha * 0.7,
                220 * websiteAlpha * 0.7
            );
            drawTinyText("baitech.co.ke", 8, 13, webColor);
        }
    }
};
```

### Brightness

```yaml
Particle Brightness: 55% (91/255)
Message Brightness: 70% (116/255)
Website Brightness: 50% (83/255)
Center Glow Peak: 80% (133/255)
```

---

## Summary: Pattern Changes Overview

| Pattern | Change Type | Key Modifications |
|---------|-------------|-------------------|
| 1. ServicesGrid | COMPLETE REDESIGN | Vertical scroll, one service at time, centered |
| 2. Services Scroll | FIX | Comma-separated format, no gaps |
| 3. Promo | ENHANCE | 1px margins, sliding "baitech.co.ke" |
| 4. TechWave | REPLACE | New Service Showcase with rotating services |
| 5. Logo | ENHANCE | Letter-by-letter reveal, add ".co.ke" |
| 6. Confetti | REDESIGN | One-time slow animation, clear message |

---

## Global Constants Update

```cpp
// config.h updates

// REMOVED: All price-related constants
// No more SERVICE_PRICES array
// No more price display formatting

// Service data structure (updated)
struct ServiceData {
    const char* name;       // Service name only
    CRGB color;             // Category color
    bool isSpecial;         // Special animation flag
};

// Updated services data (no prices)
static const ServiceData SERVICES_DATA[] = {
    {"CCTV SYSTEMS", COLOR_SECURITY, false},
    {"TV MOUNTING", COLOR_ENTERTAIN, false},
    {"PC REPAIR", COLOR_COMPUTER, false},
    {"NETWORK SETUP", COLOR_NETWORK, false},
    {"HOME THEATER", COLOR_ENTERTAIN, false},
    {"SOLAR POWER", COLOR_SOLAR, false},
    {"PHONE REPAIR", COLOR_MOBILE, false},
    {"DATA RECOVERY", COLOR_COMPUTER, false},
    {"SMART HOME", COLOR_SMART, false},
    {"IT SUPPORT", COLOR_COMPUTER, false},
    {"LED BRANDING", COLOR_LED_BRAND, true},
};

// Website reference constant
const char* BAITECH_WEBSITE = "baitech.co.ke";

// Animation timing updates
const uint16_t LETTER_REVEAL_MS = 600;      // Per letter
const uint16_t DOMAIN_REVEAL_MS = 200;      // Per character
const uint16_t THANK_YOU_HOLD_MS = 10000;   // Total animation time
const uint8_t PROMO_FRAME_MARGIN = 1;       // Reduced from 3
```

---

## Testing Checklist

```markdown
## Pattern 1: Vertical Services Scroll
- [ ] Services scroll smoothly upward
- [ ] One service visible at center at a time
- [ ] No prices displayed
- [ ] 6px gap between services
- [ ] Colors match service categories
- [ ] LED BRANDING has shimmer effect

## Pattern 2: Services Scroll Horizontal
- [ ] No blank gaps between services
- [ ] Comma separators visible (white)
- [ ] Continuous scroll
- [ ] No prices displayed
- [ ] Service indicator dots work correctly

## Pattern 3: Promo
- [ ] 1px frame margin (not 3px)
- [ ] More content visible
- [ ] "baitech.co.ke" slides across bottom
- [ ] Sparkle effects work
- [ ] No prices displayed

## Pattern 4: Service Showcase (NEW)
- [ ] Services rotate with icons
- [ ] Particle effects around icons
- [ ] "baitech.co.ke" visible
- [ ] No prices displayed
- [ ] Smooth transitions between services

## Pattern 5: Logo Animated
- [ ] Letters reveal ONE BY ONE
- [ ] Each letter takes 600ms
- [ ] ".co.ke" types in after BAITECH
- [ ] Color variation on letters
- [ ] Glow effects present

## Pattern 6: Thank You
- [ ] ONE TIME animation (not looping)
- [ ] Slow, graceful particles
- [ ] "THANK YOU" message clear
- [ ] "baitech.co.ke" appears below
- [ ] Animation completes in ~10 seconds
```

---

## Implementation Priority

1. **HIGH**: Pattern 1 (Vertical Scroll) - Complete redesign
2. **HIGH**: Pattern 5 (Logo Animation) - Brand impact
3. **MEDIUM**: Pattern 2 (Services Scroll) - Gap fix
4. **MEDIUM**: Pattern 3 (Promo) - Margin reduction
5. **MEDIUM**: Pattern 6 (Thank You) - User experience
6. **LOW**: Pattern 4 (Service Showcase) - Replacement

---

**Document Version**: 2.0
**Last Updated**: 2026-02-21
**Author**: UX Design Agent
**Status**: Ready for Implementation
