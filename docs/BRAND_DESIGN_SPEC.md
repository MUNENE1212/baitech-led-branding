# Baitech LED Branding Design Specification

## Document Overview

**Project**: Baitech Physical Shop LED Display Branding
**Location**: Nairobi, Kenya
**Website**: https://baitech.co.ke
**Created**: 2026-02-20
**Version**: 1.0

---

## 1. Brand Analysis

### 1.1 Website Analysis Summary

Based on comprehensive analysis of the Baitech website (baitech.co.ke), the following brand identity elements were identified:

#### Brand Positioning
- **Tagline**: "Premium Electronics & Tech Services in Kenya"
- **Value Proposition**: "Technical expertise meets on-demand sourcing"
- **Market Position**: Professional tech services + retail products

#### Business Services (Core Offerings)
| Service | Description | Starting Price |
|---------|-------------|----------------|
| Security Systems | CCTV, alarm systems, remote monitoring | Ksh 2,999.98 |
| TV Wall Mounting | Professional mounting up to 85 inches | Ksh 699.96 |
| Computer Repair | Hardware/software, virus removal, optimization | Ksh 1,000 |
| Network Setup | Router setup, WiFi optimization, security | Ksh 2,500 |

#### Product Categories
1. **Audio Sound** - Wireless microphones, speakers, lavalier systems
2. **Computer Accessories** - Keyboards, mice, power banks
3. **Mobile Accessories** - Smart watches, chargers, adapters
4. **Gaming** - Gaming peripherals and accessories
5. **Cables & Adapters** - Connectivity solutions

#### Trust Signals (From Website)
- 256-bit SSL encryption (Secure Payments)
- Full money-back guarantee (Buyer Protection)
- Nationwide shipping (Fast Delivery)
- 24/7 Support availability

### 1.2 Brand Personality Matrix

| Attribute | Rating (1-5) | Notes |
|-----------|--------------|-------|
| Professional | 5 | Tech services, certified work |
| Trustworthy | 5 | SSL, guarantees, support |
| Modern | 4 | Current products, digital-first |
| Accessible | 4 | Competitive pricing, clear info |
| Technical | 5 | Expertise-driven messaging |
| Energetic | 3 | Promotions exist but balanced |

### 1.3 Target Customer Personas

#### Persona 1: Tech-Seeking Consumer
- **Demographics**: 25-45 years, urban professional
- **Needs**: Quality electronics, reliable service
- **Pain Points**: Finding trustworthy tech providers
- **Context**: Passes by shop, attracted by display

#### Persona 2: Business Owner
- **Demographics**: 30-55 years, small-medium business
- **Needs**: CCTV, network setup, bulk purchases
- **Pain Points**: Professional installation, reliability
- **Context**: Looking for signage of professional services

---

## 2. Color Palette Specification

### 2.1 Primary Brand Colors

Based on research into modern tech branding and Baitech's professional positioning, the following color palette is designed for LED display:

#### Primary Color: Tech Blue
```
Name: BAITECH_BLUE
RGB: (0, 100, 255)
HEX: #0064FF
Usage: Primary brand elements, main text, trust indicators
Psychology: Reliability, technology, professionalism, trust
```

**Rationale**: Tech blue is the most commonly used color in tech branding (IBM, Intel, Dell, HP, Facebook, Samsung). It conveys trust, reliability, and technological expertise - perfect for Baitech's security and professional services.

#### Secondary Color: Neon Cyan
```
Name: BAITECH_CYAN
RGB: (0, 220, 220)
HEX: #00DCDC
Usage: Accents, highlights, modern tech feel, innovation
Psychology: Digital, futuristic, clean, innovative
```

**Rationale**: Cyan adds a modern, vibrant energy that differentiates from traditional blue. It suggests innovation and digital expertise, ideal for attracting attention in retail environments.

#### Accent Color: Electric Green
```
Name: BAITECH_GREEN
RGB: (0, 255, 100)
HEX: #00FF64
Usage: Success indicators, eco-friendly messaging, growth
Psychology: Growth, energy, freshness, action
```

**Rationale**: Green adds visual variety and represents growth/energy. Effective for "hot deals" and promotional content while maintaining professional appearance.

### 2.2 Extended Color Palette

#### Promotional Colors

| Color Name | RGB | HEX | Usage |
|------------|-----|-----|-------|
| Promo Orange | (255, 150, 0) | #FF9600 | Hot deals, urgency, call-to-action |
| Alert Red | (255, 50, 50) | #FF3232 | Important notices, limited offers |
| Gold Accent | (255, 200, 50) | #FFC832 | Premium feel, special offers |

#### Background & Neutral Colors

| Color Name | RGB | HEX | Usage |
|------------|-----|-----|-------|
| Deep Space | (2, 5, 15) | #02050F | Background, off-state |
| Circuit Blue | (20, 60, 120) | #143C78 | Circuit traces, subtle elements |
| Dim White | (100, 100, 120) | #646478 | Low-brightness text |

### 2.3 Color Combination Guidelines

#### High Contrast Pairs (Primary Use)
1. **Tech Blue + Deep Space** - Maximum visibility, professional
2. **Neon Cyan + Deep Space** - Modern, attention-grabbing
3. **Tech Blue + Neon Cyan** - Tech gradient feel, dynamic

#### Accent Combinations (Promotional)
1. **Promo Orange + Deep Space** - Deal announcements
2. **Electric Green + Tech Blue** - Success/growth messaging
3. **Gold + Deep Space** - Premium service highlight

### 2.4 Brightness Standards

| Pattern Type | Brightness | RGB Scaling | Power Impact |
|--------------|------------|-------------|--------------|
| Logo/Brand | 25% | Values * 0.25 | ~10W |
| Ambient/Idle | 30% | Values * 0.30 | ~15W |
| Services | 45% | Values * 0.45 | ~30W |
| TechWave | 50% | Values * 0.50 | ~40W |
| Promotional | 65% | Values * 0.65 | ~60W |

---

## 3. Pattern Specifications

### Pattern 1: Circuit Pulse (Idle/Ambient)

#### Overview
```
Name: CIRCUIT_PULSE
Purpose: Ambient display during idle periods
Energy Level: Low (calm, atmospheric)
Use Case: Shop open but no active promotion
```

#### Color Scheme
```
Primary:   Circuit Blue  (20, 60, 120) - Trace lines
Secondary: Tech Blue     (0, 100, 255) - Active nodes
Accent:    Neon Cyan     (0, 220, 220) - Pulse highlights
Background: Deep Space   (2, 5, 15)    - Off pixels
```

#### Animation Style
- **Type**: Pulse with random node activation
- **Metaphor**: Electronic circuit board with data flowing through traces
- **Movement**: Slow, organic pulse from node to node

#### Technical Specifications
```
Brightness: 30% (approx 15W power consumption)
Frame Rate: 15 FPS (66ms intervals)
Pulse Speed: 2 pixels per frame
Node Density: 15 nodes across display
Trace Count: 5-8 horizontal/vertical traces
Pulse Duration: 2000ms per cycle
```

#### Visual Description
```
+------------------------------------------------------------------+
|  *--->    *        *-----*        *                              |
|  |        |        |     |        |                              |
|  |    *---+--------+     +---*    |    *-----*                   |
|  |    |                              |    |     |                   |
|  *----+                        *-----+----+     |                   |
|                                    |            *----*              |
|                                    *-----*                          |
+------------------------------------------------------------------+

* = Pulsing node (cyan glow, then fade)
- = Circuit trace (blue, dim)
> = Data pulse traveling along trace
```

#### Animation Sequence
1. Random nodes pulse with cyan glow (200ms rise, 300ms hold, 200ms fall)
2. Data pulse travels between connected nodes
3. Trace lines have subtle brightness variation
4. New node activates every 500-800ms

---

### Pattern 2: Service Scroll (Information Display)

#### Overview
```
Name: SERVICE_SCROLL
Purpose: Display Baitech services to passersby
Energy Level: Medium (informative, steady)
Use Case: Default display during business hours
```

#### Color Scheme
```
Primary:   Tech Blue     (0, 100, 255) - Main text
Secondary: Neon Cyan     (0, 220, 220) - Service icons
Accent:    Electric Green (0, 255, 100) - Price/CTA
Background: Deep Space   (2, 5, 15)    - Off pixels
```

#### Animation Style
- **Type**: Horizontal scrolling text
- **Direction**: Right to left (standard reading flow)
- **Movement**: Smooth, continuous scroll

#### Services Display Sequence
```
1. "CCTV SYSTEMS"        (3 seconds display)
2. "TV MOUNTING"         (3 seconds display)
3. "COMPUTER REPAIR"     (3 seconds display)
4. "NETWORK SETUP"       (3 seconds display)
5. "BAITECH - Tech You Need" (separator, 2 seconds)
[Loop]
```

#### Technical Specifications
```
Brightness: 45% (approx 30W power consumption)
Frame Rate: 30 FPS (33ms intervals)
Scroll Speed: 1 pixel per frame (64 pixels = 2.1 seconds per pass)
Character Width: 4 pixels (compact font)
Character Height: 6 pixels (readable at distance)
Text Gap: 3 pixels between words
Display Pause: 1000ms when service fully visible
```

#### Visual Layout
```
+------------------------------------------------------------------+
|                                                                  |
|    C C T V   S Y S T E M S                                       |
|                                                                  |
|    [icon]                                  [Ksh 2,999+]          |
|                                                                  |
+------------------------------------------------------------------+

Text Position: Centered vertically (rows 5-11)
Service Icon:  Left side (rows 4-12, cols 2-10)
Price Badge:   Right side (optional, promo mode)
```

#### Animation Sequence
1. Service name scrolls in from right
2. Pause when fully visible (1000ms)
3. Continue scroll to left edge
4. Gap of 10 pixels
5. Next service enters

---

### Pattern 3: Promo Flash (Deals & Offers)

#### Overview
```
Name: PROMO_FLASH
Purpose: Attract attention to special offers
Energy Level: High (dynamic, eye-catching)
Use Case: Hot deals, seasonal promotions, new arrivals
```

#### Color Scheme
```
Primary:   Promo Orange  (255, 150, 0)   - Deal text, urgency
Secondary: Gold Accent   (255, 200, 50)  - Highlights, value
Accent:    Alert Red     (255, 50, 50)   - Limited time
Sparkle:   White         (255, 255, 255) - Confetti effects
Background: Deep Space   (2, 5, 15)      - Off pixels
```

#### Animation Style
- **Type**: Flash + sparkle burst
- **Energy**: High impact, short duration
- **Movement**: Rapid flash, particle effects

#### Promo Content Template
```
"25% OFF!"
"SMART WATCH"
"Ksh 1,499"
"LIMITED TIME"
```

#### Technical Specifications
```
Brightness: 65% (maximum, approx 60W power consumption)
Frame Rate: 40 FPS (25ms intervals)
Flash Duration: 200ms per state
Flash Count: 3 flashes per cycle
Sparkle Count: 15-25 particles per burst
Sparkle Duration: 800ms fade
Deal Display Time: 3000ms per deal
```

#### Visual Layout
```
+------------------------------------------------------------------+
|      *  *    *           *     *  *                              |
|  *        *  25% OFF!  *     *         *                         |
|    *  *        *           *     *  *                            |
|          SMART WATCH       *                                       |
|      *        *       *           *                               |
|        Ksh 1,499     *     *  *     *                             |
|  *      *       *         *      *    LIMITED TIME                |
|    *        *  *     *           *                               |
+------------------------------------------------------------------+

Discount: Large text, top-center (rows 2-5)
Product: Medium text, middle (rows 6-9)
Price: Emphasized, lower-middle (rows 10-12)
Urgency: Small text, bottom (rows 13-15)
Sparkles: Random positions, full display
```

#### Animation Sequence
1. Background flash (orange/white) x3
2. Deal text appears with sparkle burst
3. Price pulses for emphasis (2 seconds)
4. Sparkles continue at lower density
5. Fade out, next deal enters

---

### Pattern 4: TechWave (Digital Atmosphere)

#### Overview
```
Name: TECH_WAVE
Purpose: Create modern tech ambiance
Energy Level: Medium-High (dynamic, flowing)
Use Case: Active shop hours, drawing attention
```

#### Color Scheme
```
Primary:   Tech Blue     (0, 100, 255) - Main wave
Secondary: Neon Cyan     (0, 220, 220) - Wave crest
Accent:    Electric Green (0, 255, 100) - Data particles
Background: Deep Space   (2, 5, 15)    - Off pixels
```

#### Animation Style
- **Type**: Vertical wave with particle stream
- **Metaphor**: Data flowing through network
- **Movement**: Smooth sine wave, particle trails

#### Technical Specifications
```
Brightness: 50% (approx 40W power consumption)
Frame Rate: 30 FPS (33ms intervals)
Wave Speed: 2 pixels per frame horizontal shift
Wave Amplitude: 4 pixels vertical
Wave Count: 3 overlapping waves
Particle Count: 8-12 streaming particles
Particle Speed: 1-3 pixels per frame (varied)
```

#### Visual Layout
```
+------------------------------------------------------------------+
|        *                    *                    *               |
|      *   *                *   *                *   *             |
|    *       *            *       *            *       *           |
|  *           *        *           *        *           *         |
|*               *    *               *    *               *       |
|                  *                   *                   *       |
|                *   *               *   *               *   *     |
|              *       *           *       *           *       *   |
|            *           *       *           *       *           * |
|          *               *   *               *   *               |
|        *                   *                   *                 |
|      *   *               *   *               *   *               |
|    *       *           *       *           *       *             |
|  *           *       *           *       *           *           |
+------------------------------------------------------------------+

Waves: Sinusoidal patterns moving horizontally
Particles: Vertical streams at random X positions
Colors: Gradient from blue (base) to cyan (crest)
```

#### Animation Sequence
1. Three sine waves with different phases
2. Particles spawn at top, fall with trails
3. Wave amplitude subtly modulates
4. Color shifts blue -> cyan -> green
5. Continuous, seamless loop

---

### Pattern 5: Logo Pulse (Brand Identity)

#### Overview
```
Name: LOGO_PULSE
Purpose: Brand recognition, shop identifier
Energy Level: Low (calm, authoritative)
Use Case: Opening/closing, brand moments
```

#### Color Scheme
```
Primary:   Tech Blue     (0, 100, 255) - Logo text
Secondary: Neon Cyan     (0, 220, 220) - Glow effect
Accent:    Dim White     (100, 100, 120) - Tagline
Background: Deep Space   (2, 5, 15)    - Off pixels
```

#### Animation Style
- **Type**: Breathing glow pulse
- **Energy**: Subtle, confident
- **Movement**: Smooth brightness oscillation

#### Content Display
```
Main:    "BAITECH"
Tagline: "Tech You Need"
```

#### Technical Specifications
```
Brightness: 25% base, 40% peak (approx 10-20W)
Frame Rate: 15 FPS (66ms intervals)
Pulse BPM: 8 beats per minute (calm rhythm)
Glow Radius: 2 pixels around text
Pulse Duration: 7500ms per cycle
Hold Time: 500ms at peak brightness
```

#### Visual Layout
```
+------------------------------------------------------------------+
|                                                                  |
|                                                                  |
|         B B B                                                   |
|         A   A     II    TTTTT   EEEEE   CCCC   HHHHH             |
|        A     A    II     T     E       C       H   H             |
|        AAAAAAA    II     T     EEE     C       HHHHH             |
|        A     A    II     T     E       C       H   H             |
|        A     A    II     T     EEEEE   CCCC    H   H             |
|                                                                  |
|              "Tech You Need"                                     |
|                                                                  |
|         [glow effect around text]                                |
|                                                                  |
+------------------------------------------------------------------+

Logo: Centered, rows 3-10
Tagline: Centered, rows 12-13
Glow: Subtle bloom around letter edges
```

#### Animation Sequence
1. Logo drawn at base brightness
2. Brightness increases to peak (2500ms)
3. Hold at peak (500ms)
4. Brightness decreases to base (2500ms)
5. Repeat

---

### Pattern 6: Confetti Burst (Celebration/Special)

#### Overview
```
Name: CONFETTI_BURST
Purpose: Celebrate sales, special events, attract attention
Energy Level: Very High (explosive, joyful)
Use Case: Sale completed, milestone reached, grand opening
```

#### Color Scheme
```
Primary:   Multi-color rainbow (all brand colors)
Accent 1:  Tech Blue     (0, 100, 255)
Accent 2:  Neon Cyan     (0, 220, 220)
Accent 3:  Electric Green (0, 255, 100)
Accent 4:  Promo Orange  (255, 150, 0)
Accent 5:  Gold Accent   (255, 200, 50)
Background: Deep Space   (2, 5, 15)
```

#### Animation Style
- **Type**: Explosive particle burst
- **Energy**: Maximum impact
- **Movement**: Radial expansion with gravity simulation

#### Technical Specifications
```
Brightness: 55% (approx 45W power consumption)
Frame Rate: 40 FPS (25ms intervals)
Particle Count: 50-80 particles per burst
Burst Duration: 2000ms total
Particle Lifetime: 800-1500ms (varied)
Gravity Effect: 0.2 pixels per frame downward
```

#### Visual Layout
```
+------------------------------------------------------------------+
|                    *  *  *                                        |
|              *  *        *  *                                     |
|          *                      *                                 |
|        *    THANK YOU!      *     *                               |
|       *                        *                                  |
|      *     *              *      *                                |
|     *         *        *         *                                |
|    *    *        **        *     *                                |
|   *         *         *        *                                 |
|  *   *           *          *    *                               |
| *       *    *       *   *       *                               |
|*           *      *         *     *                              |
+------------------------------------------------------------------+

Origin: Center of display (x=32, y=8)
Message: "THANK YOU!" or "SOLD!"
Particles: Radial expansion from center
Colors: Random brand colors per particle
```

#### Animation Sequence
1. Center point flashes white (50ms)
2. Particles explode outward (expansion phase)
3. Particles fade and fall (gravity phase)
4. Secondary burst at 50% intensity
5. Fade to background
6. Return to previous pattern

---

## 4. Animation Principles

### 4.1 Transition Effects

#### Crossfade Transition
```
Type: Linear interpolation between patterns
Duration: 500ms (30 steps)
Algorithm:
  For each step i from 0 to 29:
    alpha = i / 30
    led[x][y] = old_pattern[x][y] * (1 - alpha) + new_pattern[x][y] * alpha
```

#### Instant Cut
```
Type: Immediate pattern switch
Duration: 0ms
Use Case: Promo flash interruption
```

#### Wipe Transition
```
Type: Horizontal wipe from left to right
Duration: 300ms
Algorithm:
  For x from 0 to 63:
    Column x = new_pattern[x] after delay(300/64)
```

### 4.2 Energy Level Guidelines

| Level | Brightness | Frame Rate | Motion Type | Use Case |
|-------|------------|------------|-------------|----------|
| Low | 20-30% | 15 FPS | Pulse, glow | Idle, closed |
| Medium | 35-50% | 30 FPS | Scroll, wave | Normal hours |
| High | 55-65% | 40 FPS | Flash, burst | Promotions |

### 4.3 Visual Hierarchy Rules

1. **Brightness Hierarchy**: Important elements 20% brighter than background
2. **Color Hierarchy**: Primary brand color > Secondary > Accent
3. **Motion Hierarchy**: Moving elements draw more attention than static
4. **Size Hierarchy**: Larger text = more important message

### 4.4 Timing Rhythm

```
Standard Cycle (Business Hours):
- Logo Pulse:     15 seconds (branding moment)
- Service Scroll: 45 seconds (information)
- TechWave:       30 seconds (ambiance)
- Service Scroll: 45 seconds (information)
[Loop]

Promotional Cycle (Sale Events):
- Promo Flash:    20 seconds (attention)
- Service Scroll: 15 seconds (context)
- Promo Flash:    20 seconds (reinforce)
- TechWave:       10 seconds (break)
[Loop]
```

---

## 5. Technical Constraints

### 5.1 Hardware Specifications

```
Display Panel: 64x16 RGB LED Matrix
Total LEDs: 1024 (64 columns x 16 rows)
LED Type: WS2812B (addressable RGB)
Controller: ESP32 DevKit V1
Power Supply: 10A @ 5V (50W max)
```

### 5.2 Power Budget

| Brightness | Current Draw | Power | Safety Margin |
|------------|--------------|-------|---------------|
| 25% | ~2.5A | 12.5W | 75% remaining |
| 30% | ~3.0A | 15W | 70% remaining |
| 45% | ~4.5A | 22.5W | 55% remaining |
| 50% | ~5.0A | 25W | 50% remaining |
| 65% | ~6.5A | 32.5W | 35% remaining |

**Maximum Safe Brightness**: 65% (166/255) to stay under 8A continuous draw

### 5.3 Memory Constraints

```
ESP32 RAM: 520KB total
LED Buffer: 1024 LEDs x 3 bytes = 3KB (CRGB array)
Pattern State: ~1KB per pattern
Frame Buffer: 3KB (double buffering)
Available for patterns: ~500KB (plenty of headroom)
```

### 5.4 Performance Targets

```
Frame Rate Target: 30 FPS minimum (33ms per frame)
Update Frequency: FastLED.show() called once per frame
Calculation Budget: <25ms per frame for pattern math
Communication: No network delays in animation loop
```

### 5.5 Color Value Constraints

```
RGB Range: 0-255 per channel
Gamma Correction: Applied by FastLED library
Color Temperature: ~6500K (standard daylight)
Brightness Scaling: Applied globally before show()
```

---

## 6. Implementation Guidelines

### 6.1 Code Structure

```cpp
// Pattern base class interface
class Pattern {
public:
    const char* name;
    uint8_t targetBrightness;
    uint16_t frameInterval;

    virtual void init() = 0;    // Called on pattern start
    virtual void update() = 0;  // Called each frame
};

// Pattern lifecycle
void runPattern(Pattern* pattern) {
    pattern->init();
    FastLED.setBrightness(pattern->targetBrightness);

    while (active) {
        if (millis() - lastFrame >= pattern->frameInterval) {
            pattern->update();
            FastLED.show();
            lastFrame = millis();
        }
    }
}
```

### 6.2 Color Application Example

```cpp
// Apply brand colors with brightness scaling
CRGB textColor = CRGB(0, 100, 255);  // Tech Blue
uint8_t brightness = percentToBrightness(45);  // 45% = 115/255

// Method 1: Global brightness (preferred)
FastLED.setBrightness(brightness);
leds[XY(x, y)] = textColor;

// Method 2: Per-color scaling (for mixed brightness)
leds[XY(x, y)] = textColor % brightness;  // nscale8
```

### 6.3 Simulator Synchronization

The Python simulator must produce identical visual output to the ESP32 firmware:

```python
# Python simulator color application
def apply_color(x, y, r, g, b, brightness_percent):
    # Scale by brightness (must match firmware)
    scale = brightness_percent / 100.0
    r_scaled = int(r * scale)
    g_scaled = int(g * scale)
    b_scaled = int(b * scale)

    # Apply to display
    pixel_matrix[y][x] = (r_scaled, g_scaled, b_scaled)
```

---

## 7. Quality Assurance Checklist

### 7.1 Color Accuracy

- [ ] All RGB values match specification
- [ ] Brightness scaling applied correctly
- [ ] Colors visible at intended brightness levels
- [ ] No color banding in gradients

### 7.2 Animation Quality

- [ ] Smooth motion at target frame rate
- [ ] No visible flicker
- [ ] Transitions complete in specified duration
- [ ] Pattern loops seamlessly

### 7.3 Power Management

- [ ] Maximum brightness never exceeds 65%
- [ ] Peak current stays under 8A
- [ ] Power distribution even across display
- [ ] No voltage drop at full white

### 7.4 Brand Compliance

- [ ] Colors match brand palette
- [ ] Text is readable at intended distance
- [ ] Animation energy matches use case
- [ ] Professional appearance maintained

---

## 8. Summary

### Pattern Overview Table

| Pattern | Brightness | Frame Rate | Duration | Use Case |
|---------|------------|------------|----------|----------|
| Circuit Pulse | 30% | 15 FPS | Continuous | Idle/Ambient |
| Service Scroll | 45% | 30 FPS | 45s cycle | Information |
| Promo Flash | 65% | 40 FPS | 20s cycle | Promotions |
| TechWave | 50% | 30 FPS | 30s cycle | Ambiance |
| Logo Pulse | 25% | 15 FPS | 15s cycle | Branding |
| Confetti Burst | 55% | 40 FPS | 2s event | Celebration |

### Color Palette Quick Reference

| Name | RGB | HEX | Usage |
|------|-----|-----|-------|
| Tech Blue | (0, 100, 255) | #0064FF | Primary brand |
| Neon Cyan | (0, 220, 220) | #00DCDC | Secondary/accent |
| Electric Green | (0, 255, 100) | #00FF64 | Success/growth |
| Promo Orange | (255, 150, 0) | #FF9600 | Deals/urgency |
| Gold Accent | (255, 200, 50) | #FFC832 | Premium |
| Deep Space | (2, 5, 15) | #02050F | Background |

---

## Sources

### Brand Research
- [Baitech Website](https://baitech.co.ke) - Official business website analyzed for brand identity

### Color & Design Research
- [Wix Brand Colors Guide](https://www.wix.com/wixel/resources/brand-colors) - Brand color selection methodology
- [Tech Color Palettes (CSDN)](https://m.blog.csdn.net/qq_53721052/article/details/127780004) - Tech-focused color combinations
- [Tech Blue RGB Values](https://m.wenda.so.com/q/1680424701213509) - Standard tech blue specifications

### LED Display Research
- [Dynamic LED Displays (BIBILED)](https://www.bibiled.com/zh/why-are-more-and-more-people-choosing-to-use-dynamic-mechanical-led-displays/) - Modern LED display trends 2025
- [Shanghai LED Animation Innovation](https://baijiahao.baidu.com/s?id=1840115804585179736) - Creative LED animation applications
- [LED Display Technical Specs 2025](https://jz.docin.com/touch_new/preview_new.do?id=4846455097) - Technical specifications
- [LED Matrix Panels (Alibaba)](https://chinese.alibaba.com/product-detail/LED-Matrix-Pixel-Panel-USB-5V-1601153018037.html) - Product specifications for 64x16 displays

---

**Document Version**: 1.0
**Last Updated**: 2026-02-20
**Author**: UX Design Agent
**Status**: Ready for Implementation
