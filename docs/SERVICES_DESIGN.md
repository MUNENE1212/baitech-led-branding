# Baitech Services LED Display Design Specification

## Document Overview

**Project**: Baitech Services Display Patterns for LED Matrix
**Display**: 64x16 RGB LED Matrix
**Created**: 2026-02-21
**Version**: 1.0
**Status**: Ready for Implementation

---

## Executive Summary

This document specifies two creative LED patterns for displaying Baitech's 11 services on a 64x16 LED matrix. The designs prioritize readability, visual appeal, and customer attraction while maintaining brand consistency.

### Services to Display (11 Total)

| # | Service | Display Name | Price | Category |
|---|---------|--------------|-------|----------|
| 1 | Security Systems / CCTV | CCTV SYSTEMS | Ksh 2,999 | Security |
| 2 | TV Mounting | TV MOUNTING | Ksh 700 | Entertainment |
| 3 | Computer Repair | PC REPAIR | Ksh 1,000 | Computer |
| 4 | Network Setup | NETWORK | Ksh 2,500 | Networking |
| 5 | Home Theater | HOME THEATER | Ksh 8,000 | Entertainment |
| 6 | Solar Installation | SOLAR | Ksh 150K | Energy |
| 7 | Mobile Repair | PHONE FIX | Ksh 500 | Mobile |
| 8 | Data Recovery | DATA RECOVERY | Ksh 5,000 | Computer |
| 9 | Smart Home | SMART HOME | Ksh 10,000 | Smart Home |
| 10 | IT Maintenance | IT SUPPORT | Ksh 5,000 | Computer |
| 11 | LED Design & Branding (NEW) | LED BRANDING | Contact Us | LED |

---

## 1. Color Coding System

### 1.1 Category Color Assignments

Each service category has a unique color for instant visual recognition:

```
+------------------------------------------------------------------+
|  CATEGORY          |  COLOR       |  RGB           |  HEX       |
+------------------------------------------------------------------+
|  Security          |  Alert Blue  |  (0, 80, 200)  |  #0050C8   |
|  Entertainment     |  Gold        |  (255, 200, 50)|  #FFC832   |
|  Computer          |  Tech Cyan   |  (0, 200, 220) |  #00C8DC   |
|  Networking        |  Network Cyan|  (0, 220, 200) |  #00DCC8   |
|  Energy/Solar      |  Solar Green |  (50, 255, 100)|  #32FF64   |
|  Mobile            |  Promo Orange|  (255, 150, 50)|  #FF9632   |
|  Smart Home        |  Smart Blue  |  (100, 150, 255)| #6496FF   |
|  LED & Branding    |  Neon Purple |  (180, 100, 255)| #B464FF   |
+------------------------------------------------------------------+
```

### 1.2 Brightness-Adjusted Values

```
Pattern 1 (30% brightness) - Services Grid:
  Colors scaled to 30% = RGB * 0.30

Pattern 2 (45% brightness) - Services Scroll:
  Colors scaled to 45% = RGB * 0.45
```

### 1.3 Color Legend for Services

| Service | Display Text | Color | RGB (45%) |
|---------|--------------|-------|-----------|
| CCTV SYSTEMS | CCTV SYSTEMS | Alert Blue | (0, 36, 90) |
| TV MOUNTING | TV MOUNTING | Gold | (115, 90, 23) |
| PC REPAIR | PC REPAIR | Tech Cyan | (0, 90, 99) |
| NETWORK | NETWORK | Network Cyan | (0, 99, 90) |
| HOME THEATER | HOME THEATER | Gold | (115, 90, 23) |
| SOLAR | SOLAR | Solar Green | (23, 115, 45) |
| PHONE FIX | PHONE FIX | Promo Orange | (115, 68, 23) |
| DATA RECOVERY | DATA RECOVERY | Tech Cyan | (0, 90, 99) |
| SMART HOME | SMART HOME | Smart Blue | (45, 68, 115) |
| IT SUPPORT | IT SUPPORT | Tech Cyan | (0, 90, 99) |
| LED BRANDING | LED BRANDING | Neon Purple | (81, 45, 115) |

---

## 2. Pattern 1: Services Grid (Creative Columns)

### 2.1 Overview

```
Name: SERVICES_GRID
Purpose: Display ALL services in creative organized columns
Display: 64x16 pixels
Brightness: 30%
Strategy: Show 3-4 services at a time, cycle through all
```

### 2.2 Layout Strategy

The 64x16 display is divided into a dynamic grid showing 3 services per frame with organized columns:

```
Frame Structure (64x16):
+------------------------------------------------------------------+
|  [COL 1: 20px]  |  [DIV: 2px]  |  [COL 2: 20px]  |  [DIV: 2px]  |  [COL 3: 18px]  |
+------------------------------------------------------------------+
```

### 2.3 Pixel-by-Pixel Layout - Frame 1 (Services 1-3)

```
+------------------------------------------------------------------+
|                                                                  | Row 0
|  CCTV SYSTEMS  |  TV MOUNTING   |  PC REPAIR                    | Row 1-5
|  Ksh 2,999     |  Ksh 700       |  Ksh 1,000                    | Row 7-11
|  [====]        |  [==]          |  [===]                        | Row 13
|                                                                  | Row 15
+------------------------------------------------------------------+
  0            20 22            42 44                           63

ASCII Art Layout:

Row 0:  +------------------------------------------------------------------+
Row 1:  |  C C T V   S Y S T E M S  ||  T V   M O U N T I N G  ||  P C   R E P A I R        |
Row 2:  |                            ||                        ||                            |
Row 3:  |                            ||                        ||                            |
Row 4:  |                            ||                        ||                            |
Row 5:  |                            ||                        ||                            |
Row 6:  |  ------------------------  ||  --------------------  ||  ----------------------    | (divider)
Row 7:  |  K s h   2 , 9 9 9        ||  K s h   7 0 0         ||  K s h   1 , 0 0 0         |
Row 8:  |                            ||                        ||                            |
Row 9:  |                            ||                        ||                            |
Row 10: |                            ||                        ||                            |
Row 11: |                            ||                        ||                            |
Row 12: |  [====] Price Bar          ||  [==]                  ||  [===]                     |
Row 13: |                            ||                        ||                            |
Row 14: |                            ||                        ||                            |
Row 15: +------------------------------------------------------------------+
```

### 2.4 Column Specifications

```
Column Layout (64 pixels total):

Column 1: X = 0-19  (20 pixels) - Service 1
Divider:  X = 20-21 (2 pixels)  - Visual separator (dim white)
Column 2: X = 22-41 (20 pixels) - Service 2
Divider:  X = 42-43 (2 pixels)  - Visual separator (dim white)
Column 3: X = 44-63 (20 pixels) - Service 3

Vertical Layout (16 rows):
Rows 0-5:   Service Name (6px font height, 1px line spacing)
Row 6:      Horizontal divider (1px)
Rows 7-11:  Price text (5px font height)
Rows 12-14: Price indicator bar (visual price level)
Row 15:     Bottom padding
```

### 2.5 All 4 Frames (Cycling Through 11 Services)

```
FRAME 1 (5 seconds):
+------------------------------------------------------------------+
|  CCTV SYSTEMS  |  TV MOUNTING   |  PC REPAIR                    |
|  Ksh 2,999     |  Ksh 700       |  Ksh 1,000                    |
+------------------------------------------------------------------+

FRAME 2 (5 seconds):
+------------------------------------------------------------------+
|  NETWORK       |  HOME THEATER  |  SOLAR                        |
|  Ksh 2,500     |  Ksh 8,000     |  Ksh 150K                     |
+------------------------------------------------------------------+

FRAME 3 (5 seconds):
+------------------------------------------------------------------+
|  PHONE FIX     |  DATA RECOVERY |  SMART HOME                   |
|  Ksh 500       |  Ksh 5,000     |  Ksh 10,000                   |
+------------------------------------------------------------------+

FRAME 4 (5 seconds):
+------------------------------------------------------------------+
|  IT SUPPORT    |  LED BRANDING  |  [BAITECH LOGO]               |
|  Ksh 5,000     |  Contact Us    |  "Tech You Need"              |
+------------------------------------------------------------------+
```

### 2.6 Visual Divider Design

```
Divider Pattern (2 pixels wide, 16 pixels tall):

Column 20: [|] - Vertical line (dim white: RGB 40,40,50)
Column 21: [ ] - Spacing pixel (off)

Pattern repeats for Column 42-43
```

### 2.7 Price Bar Visualization

```
Price Level Indicator (8px wide, 2px tall):

Price Range Mapping:
  Ksh 500-1,000:   [==      ]  2/8 bars (Green)
  Ksh 2,500-3,000: [====    ]  4/8 bars (Cyan)
  Ksh 5,000-8,000: [======  ]  6/8 bars (Gold)
  Ksh 10,000+:     [========]  8/8 bars (Orange)
  Contact Us:      [????????]  8/8 bars (Purple, animated)
```

### 2.8 Animation Timing

```
Pattern 1 Animation Cycle:

Phase 1: Display Frame 1 (Services 1-3)
  - Duration: 5000ms
  - Brightness: 30%
  - Transition: None (static display)

Phase 2: Crossfade Transition
  - Duration: 500ms
  - Effect: Alpha blend from Frame 1 to Frame 2

Phase 3: Display Frame 2 (Services 4-6)
  - Duration: 5000ms
  - Brightness: 30%

Phase 4: Crossfade Transition
  - Duration: 500ms
  - Effect: Alpha blend from Frame 2 to Frame 3

Phase 5: Display Frame 3 (Services 7-9)
  - Duration: 5000ms
  - Brightness: 30%

Phase 6: Crossfade Transition
  - Duration: 500ms
  - Effect: Alpha blend from Frame 3 to Frame 4

Phase 7: Display Frame 4 (Services 10-11 + Branding)
  - Duration: 5000ms
  - Brightness: 30%

Phase 8: Crossfade Transition
  - Duration: 500ms
  - Effect: Alpha blend from Frame 4 to Frame 1

TOTAL CYCLE: 24 seconds (4 frames x 5s + 4 transitions x 0.5s)
```

---

## 3. Pattern 2: Services Scroll (Improved)

### 3.1 Overview

```
Name: SERVICES_SCROLL
Purpose: Scroll through services one by one with name + price
Display: 64x16 pixels
Brightness: 45%
Direction: Right to Left (standard LED scroll)
```

### 3.2 Single Service Layout (When Fully Visible)

```
Service Entry Format (64 pixels wide when centered):

+------------------------------------------------------------------+
|                                                                  | Row 0
|                 C C T V   S Y S T E M S                          | Rows 2-8
|                                                                  |
|                     K s h   2 , 9 9 9                            | Rows 10-14
|                                                                  | Row 15
+------------------------------------------------------------------+

Vertical Centering:
  - Service Name: Rows 2-8 (7 pixels tall, centered)
  - Price: Rows 10-14 (5 pixels tall, centered)
```

### 3.3 Scroll Sequence (All 11 Services)

```
Scroll Message Format:

[CCTV SYSTEMS] [Ksh 2,999] [GAP] [TV MOUNTING] [Ksh 700] [GAP] [PC REPAIR] [Ksh 1,000] [GAP] [NETWORK] [Ksh 2,500] [GAP] [HOME THEATER] [Ksh 8,000] [GAP] [SOLAR] [Ksh 150K] [GAP] [PHONE FIX] [Ksh 500] [GAP] [DATA RECOVERY] [Ksh 5,000] [GAP] [SMART HOME] [Ksh 10,000] [GAP] [IT SUPPORT] [Ksh 5,000] [GAP] [LED BRANDING] [Contact Us] [GAP] [BAITECH - Tech You Need] [LARGE GAP] [LOOP]
```

### 3.4 Pixel-by-Pixel Scroll Layout

```
Example: CCTV SYSTEMS - Ksh 2,999

Service Name (11 characters + 1 space = 12 units):
  C C T V   S Y S T E M S
  Width: 11 chars x 5px + 5 spaces x 2px = 65 pixels

Price (11 characters):
  K s h   2 , 9 9 9
  Width: 11 chars x 4px + 3 spaces x 2px = 50 pixels

Gap Between Services: 15 pixels (clear separation)
```

### 3.5 Detailed Service Scroll Layouts

```
Service 1: CCTV SYSTEMS - Ksh 2,999
+------------------------------------------------------------------+
|                                                                  |
|               * * * *   * * * * * * *                            |
|               *     *   *         *                              |
|               *     *   *   * * * *                              |
|               *     *   *   *     *                              |
|               *     *   *   *     *                              |
|               * * * *   *   * * * *                              |
|                                                                  |
|                     *   * *   * * * * *                          |
|                     * * *   *   *     *                          |
|                     *   *   *   * * * *                          |
|                     *   *   *   *                                |
|                     *   *   *   *                                |
+------------------------------------------------------------------+
Color: Alert Blue (0, 80, 200)

Service 2: TV MOUNTING - Ksh 700
+------------------------------------------------------------------+
|                                                                  |
|               * * * * * * *                                      |
|                   *     * * *   * * * * *                        |
|                   *     *   *   *     *                          |
|                   *     *   *   * * * *                          |
|                   *     *   *   *                                |
|                   *     * * *   *                                |
|                                                                  |
|                         * * *   * * *                            |
|                         *       *   *                            |
|                         * * *   * * *                            |
|                         *       *                                |
|                         *       * * *                            |
+------------------------------------------------------------------+
Color: Gold (255, 200, 50)

Service 3: PC REPAIR - Ksh 1,000
+------------------------------------------------------------------+
|                                                                  |
|               * * *   * * * * *                                  |
|               *       *     *                                    |
|               *       * * * *                                    |
|               * * *   *     *                                    |
|               *       *     *                                    |
|               *       *     *                                    |
|                                                                  |
|                     *   * * * *   * * * *                        |
|                     *   *        *                              |
|                     *   * * *    * * *                          |
|                     *   *        *   *                          |
|                     *   * * * *  * * *                          |
+------------------------------------------------------------------+
Color: Tech Cyan (0, 200, 220)
```

### 3.6 Animation Timing

```
Scroll Animation Parameters:

Scroll Speed: 1.5 pixels per frame (at 30 FPS = 45 pixels/second)
Pause Duration: 1500ms when service name fully visible
Entry Speed: 2 pixels per frame (faster entry)
Exit Speed: 2 pixels per frame (faster exit)

Per-Service Timing:
  Entry: ~32 frames (64px / 2) = 1.07 seconds
  Pause: 45 frames = 1.5 seconds
  Exit: ~32 frames = 1.07 seconds
  Gap: ~8 frames (15px / 2) = 0.27 seconds
  Total per service: ~3.9 seconds

Full Cycle (11 services):
  ~43 seconds + final branding pause
  Total: ~50 seconds
```

### 3.7 Special Handling for LED BRANDING

```
LED BRANDING Service - Special Animation:

When "LED BRANDING - Contact Us" scrolls into view:

1. Color: Neon Purple (180, 100, 255) with shimmer effect
2. "Contact Us" pulses brighter (110% of base brightness)
3. Small sparkle particles appear around text (8-12 particles)
4. After scroll completes, pause 2500ms (longer than others)
5. Transition to BAITECH branding separator
```

---

## 4. Compact Font Specification (5x7)

### 4.1 Font Overview

```
Font Name: BAITECH_COMPACT_5x7
Character Width: 5 pixels
Character Height: 7 pixels
Spacing: 1 pixel between characters
Usage: Service names in both patterns
```

### 4.2 Character Definitions (Code-Ready)

```python
# 5x7 Compact Font for LED Display
# Each character is 5 pixels wide, 7 pixels tall
# Format: 7 bytes per character (one byte per row, 5 LSB used)

FONT_5x7 = {
    # Letters A-Z
    'A': [0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],  # A
    'B': [0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E],  # B
    'C': [0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E],  # C
    'D': [0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E],  # D
    'E': [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F],  # E
    'F': [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10],  # F
    'G': [0x0E, 0x11, 0x10, 0x13, 0x11, 0x11, 0x0F],  # G
    'H': [0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],  # H
    'I': [0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x1F],  # I
    'J': [0x1F, 0x02, 0x02, 0x02, 0x12, 0x12, 0x0C],  # J
    'K': [0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11],  # K
    'L': [0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F],  # L
    'M': [0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11],  # M
    'N': [0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11],  # N
    'O': [0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],  # O
    'P': [0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10],  # P
    'Q': [0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D],  # Q
    'R': [0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11],  # R
    'S': [0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E],  # S
    'T': [0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04],  # T
    'U': [0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],  # U
    'V': [0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04],  # V
    'W': [0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11],  # W
    'X': [0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11],  # X
    'Y': [0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04],  # Y
    'Z': [0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F],  # Z

    # Numbers 0-9
    '0': [0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E],  # 0
    '1': [0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E],  # 1
    '2': [0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F],  # 2
    '3': [0x0E, 0x11, 0x01, 0x0E, 0x01, 0x11, 0x0E],  # 3
    '4': [0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02],  # 4
    '5': [0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E],  # 5
    '6': [0x0E, 0x10, 0x1E, 0x11, 0x11, 0x11, 0x0E],  # 6
    '7': [0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08],  # 7
    '8': [0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E],  # 8
    '9': [0x0E, 0x11, 0x11, 0x0F, 0x01, 0x01, 0x0E],  # 9

    # Special Characters
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],  # Space
    ',': [0x00, 0x00, 0x00, 0x00, 0x00, 0x04, 0x08],  # Comma
    '.': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x04],  # Period
    '-': [0x00, 0x00, 0x00, 0x0E, 0x00, 0x00, 0x00],  # Hyphen
    'K': [0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11],  # K (for Ksh)
    's': [0x00, 0x00, 0x0F, 0x10, 0x0E, 0x01, 0x1E],  # s (lowercase)
    'h': [0x10, 0x10, 0x1E, 0x11, 0x11, 0x11, 0x11],  # h (lowercase)
}
```

### 4.3 Font Grid Visualization

```
Character Grid (5x7):

A =                    B =                    C =
  . . # . .              # # # . .              . # # . .
  . # . # .              # . . # .              # . . # .
  # . . . #              # . . # .              # . . . .
  # # # # #              # # # # .              # . . . .
  # . . . #              # . . # .              # . . . .
  # . . . #              # . . # .              # . . # .
  # . . . #              # # # . .              . # # . .

S =                    O =                    L =
  . # # # .              . # # . .              # . . . .
  # . . . .              # . . # .              # . . . .
  . # # . .              # . . # .              # . . . .
  . . . # .              # . . # .              # . . . .
  # . . . .              # . . # .              # . . . .
  # . . . .              # . . # .              # . . . .
  . # # # .              . # # . .              # # # # #
```

---

## 5. Service Icons (8x8 Pixels)

### 5.1 Icon Set for Services Grid

```
Icon: CCTV Camera (8x8)
+----------+
| . # # # .|  Row 0
| # . O . #|  Row 1
| # . O . #|  Row 2
| # . . . #|  Row 3
| # # # # #|  Row 4
| . # # # .|  Row 5
| . . . . .|  Row 6
| . . . . .|  Row 7
+----------+
Binary: [0x1C, 0x55, 0x55, 0x51, 0x7F, 0x1C, 0x00, 0x00]

Icon: TV/Monitor (8x8)
+----------+
| # # # # #|  Row 0
| # . . . #|  Row 1
| # . . . #|  Row 2
| # . . . #|  Row 3
| # # # # #|  Row 4
| . . # . .|  Row 5
| . # # # .|  Row 6
| . . . . .|  Row 7
+----------+
Binary: [0x7F, 0x41, 0x41, 0x41, 0x7F, 0x08, 0x1C, 0x00]

Icon: Computer/PC (8x8)
+----------+
| . # # # .|  Row 0
| # . . . #|  Row 1
| # . . . #|  Row 2
| # . . . #|  Row 3
| # # # # #|  Row 4
| . . # . .|  Row 5
| . # # # .|  Row 6
| . # . # .|  Row 7
+----------+
Binary: [0x38, 0x44, 0x44, 0x44, 0x7C, 0x10, 0x38, 0x28]

Icon: Network/WiFi (8x8)
+----------+
| . . # . .|  Row 0
| . # . # .|  Row 1
| # . . . #|  Row 2
| . # . # .|  Row 3
| . . # . .|  Row 4
| . # # # .|  Row 5
| . . # . .|  Row 6
| . # # # .|  Row 7
+----------+
Binary: [0x08, 0x14, 0x22, 0x14, 0x08, 0x1C, 0x08, 0x1C]

Icon: Solar Panel/Sun (8x8)
+----------+
| . . # . .|  Row 0
| # # # # #|  Row 1
| # # # # #|  Row 2
| . # # # .|  Row 3
| . . # . .|  Row 4
| . # . # .|  Row 5
| # . . . #|  Row 6
| . # . # .|  Row 7
+----------+
Binary: [0x08, 0x3E, 0x3E, 0x1C, 0x08, 0x14, 0x22, 0x14]

Icon: Phone (8x8)
+----------+
| . # # # .|  Row 0
| . # . # .|  Row 1
| . # . # .|  Row 2
| . # . # .|  Row 3
| . # . # .|  Row 4
| . # . # .|  Row 5
| . # # # .|  Row 6
| . . . . .|  Row 7
+----------+
Binary: [0x38, 0x28, 0x28, 0x28, 0x28, 0x28, 0x38, 0x00]

Icon: Database/Data (8x8)
+----------+
| . # # # .|  Row 0
| # . . . #|  Row 1
| . # # # .|  Row 2
| # . . . #|  Row 3
| . # # # .|  Row 4
| # . . . #|  Row 5
| . # # # .|  Row 6
| . . . . .|  Row 7
+----------+
Binary: [0x38, 0x44, 0x38, 0x44, 0x38, 0x44, 0x38, 0x00]

Icon: Smart Home (8x8)
+----------+
| . . # . .|  Row 0
| . # # # .|  Row 1
| # # # # #|  Row 2
| # . # . #|  Row 3
| # # # # #|  Row 4
| . # . # .|  Row 5
| . # . # .|  Row 6
| . # # # .|  Row 7
+----------+
Binary: [0x08, 0x1C, 0x3E, 0x2A, 0x3E, 0x14, 0x14, 0x1C]

Icon: LED/Branding (8x8)
+----------+
| . # . # .|  Row 0
| # # # # #|  Row 1
| # # # # #|  Row 2
| . # # # .|  Row 3
| . . # . .|  Row 4
| . # # # .|  Row 5
| # . . . #|  Row 6
| . # # # .|  Row 7
+----------+
Binary: [0x14, 0x3E, 0x3E, 0x1C, 0x08, 0x1C, 0x22, 0x1C]
```

---

## 6. Complete Pattern 1 Pixel Layout

### 6.1 Frame 1 Detailed Pixel Map (64x16)

```
Services: CCTV SYSTEMS | TV MOUNTING | PC REPAIR

Column 0-19 (CCTV SYSTEMS):
+---------------------+
| C C T V   S Y S T E |  Rows 1-5  (Service Name)
| M S                 |  Rows 1-5  (continued)
| ------------------- |  Row 6     (divider)
| K s h   2 , 9 9 9   |  Rows 8-12 (Price)
| [====      ]        |  Row 14    (Price bar)
+---------------------+

Column 22-41 (TV MOUNTING):
+---------------------+
| T V   M O U N T I   |  Rows 1-5
| N G                 |  Rows 1-5
| ------------------- |  Row 6
| K s h   7 0 0       |  Rows 8-12
| [==        ]        |  Row 14
+---------------------+

Column 44-63 (PC REPAIR):
+---------------------+
| P C   R E P A I R   |  Rows 1-5
|                     |
| ------------------- |  Row 6
| K s h   1 , 0 0 0   |  Rows 8-12
| [===       ]        |  Row 14
+---------------------+

Full Frame ASCII:
+------------------------------------------------------------------+
|                                                                  | 0
|  CCTV SYSTEMS  ||  TV MOUNTING   ||  PC REPAIR                  | 1-5
|  ------------- ||  ------------- ||  -----------                 | 6
|  Ksh 2,999     ||  Ksh 700       ||  Ksh 1,000                  | 8-12
|  [====      ]  ||  [==        ]  ||  [===       ]                | 14
|                                                                  | 15
+------------------------------------------------------------------+
 0              19 21             40 43                           63
```

### 6.2 Frame 2 Detailed Pixel Map

```
Services: NETWORK | HOME THEATER | SOLAR

+------------------------------------------------------------------+
|                                                                  | 0
|  NETWORK        ||  HOME THEATER   ||  SOLAR                     | 1-5
|  -------------  ||  -------------- ||  --------                  | 6
|  Ksh 2,500      ||  Ksh 8,000      ||  Ksh 150K                  | 8-12
|  [====      ]   ||  [======    ]   ||  [========]                | 14
|                                                                  | 15
+------------------------------------------------------------------+
```

### 6.3 Frame 3 Detailed Pixel Map

```
Services: PHONE FIX | DATA RECOVERY | SMART HOME

+------------------------------------------------------------------+
|                                                                  | 0
|  PHONE FIX      ||  DATA RECOVERY  ||  SMART HOME                | 1-5
|  -------------  ||  -------------- ||  ----------                | 6
|  Ksh 500        ||  Ksh 5,000      ||  Ksh 10,000                | 8-12
|  [=          ]  ||  [======    ]   ||  [=======   ]              | 14
|                                                                  | 15
+------------------------------------------------------------------+
```

### 6.4 Frame 4 Detailed Pixel Map

```
Services: IT SUPPORT | LED BRANDING | BAITECH Logo

+------------------------------------------------------------------+
|                                                                  | 0
|  IT SUPPORT     ||  LED BRANDING   ||  [BAITECH]                 | 1-5
|  -------------  ||  -------------- ||  Tech You Need             |
|  Ksh 5,000      ||  Contact Us     ||  [LOGO]                    | 8-12
|  [======    ]   ||  [????????]     ||  [pulse]                   | 14
|                                                                  | 15
+------------------------------------------------------------------+
```

---

## 7. Animation State Machine

### 7.1 Pattern 1 State Machine

```
States:
  S1 = Display Frame 1
  S2 = Transition to Frame 2
  S3 = Display Frame 2
  S4 = Transition to Frame 3
  S5 = Display Frame 3
  S6 = Transition to Frame 4
  S7 = Display Frame 4
  S8 = Transition to Frame 1

State Transitions:
  S1 --[5000ms]--> S2
  S2 --[500ms]-->  S3
  S3 --[5000ms]--> S4
  S4 --[500ms]-->  S5
  S5 --[5000ms]--> S6
  S6 --[500ms]-->  S7
  S7 --[5000ms]--> S8
  S8 --[500ms]-->  S1 [LOOP]
```

### 7.2 Pattern 2 State Machine

```
States:
  S_SCROLL = Scrolling text
  S_PAUSE  = Paused on full service display
  S_BRAND  = Displaying BAITECH separator

Scroll States per Service:
  For each service (1-11):
    ENTRY: Scroll service into view (1.5s)
    PAUSE: Hold at center (1.5s)
    EXIT: Scroll service out (1.5s)
    GAP: Blank space (0.3s)

  After Service 11:
    BRAND: Display "BAITECH - Tech You Need" (3s)
    [LOOP back to Service 1]
```

---

## 8. Implementation Code Templates

### 8.1 Service Data Structure

```python
# Service data structure for both patterns

SERVICES = [
    {
        'id': 1,
        'name': 'CCTV SYSTEMS',
        'short_name': 'CCTV',
        'price': 'Ksh 2,999',
        'price_value': 2999,
        'category': 'Security',
        'color_rgb': (0, 80, 200),      # Alert Blue
        'color_hex': '#0050C8',
        'icon': ICON_CCTV,
    },
    {
        'id': 2,
        'name': 'TV MOUNTING',
        'short_name': 'TV',
        'price': 'Ksh 700',
        'price_value': 700,
        'category': 'Entertainment',
        'color_rgb': (255, 200, 50),    # Gold
        'color_hex': '#FFC832',
        'icon': ICON_TV,
    },
    {
        'id': 3,
        'name': 'PC REPAIR',
        'short_name': 'PC',
        'price': 'Ksh 1,000',
        'price_value': 1000,
        'category': 'Computer',
        'color_rgb': (0, 200, 220),     # Tech Cyan
        'color_hex': '#00C8DC',
        'icon': ICON_PC,
    },
    {
        'id': 4,
        'name': 'NETWORK',
        'short_name': 'NET',
        'price': 'Ksh 2,500',
        'price_value': 2500,
        'category': 'Networking',
        'color_rgb': (0, 220, 200),     # Network Cyan
        'color_hex': '#00DCC8',
        'icon': ICON_NETWORK,
    },
    {
        'id': 5,
        'name': 'HOME THEATER',
        'short_name': 'THEATER',
        'price': 'Ksh 8,000',
        'price_value': 8000,
        'category': 'Entertainment',
        'color_rgb': (255, 200, 50),    # Gold
        'color_hex': '#FFC832',
        'icon': ICON_TV,
    },
    {
        'id': 6,
        'name': 'SOLAR',
        'short_name': 'SOLAR',
        'price': 'Ksh 150K',
        'price_value': 150000,
        'category': 'Energy',
        'color_rgb': (50, 255, 100),    # Solar Green
        'color_hex': '#32FF64',
        'icon': ICON_SOLAR,
    },
    {
        'id': 7,
        'name': 'PHONE FIX',
        'short_name': 'PHONE',
        'price': 'Ksh 500',
        'price_value': 500,
        'category': 'Mobile',
        'color_rgb': (255, 150, 50),    # Promo Orange
        'color_hex': '#FF9632',
        'icon': ICON_PHONE,
    },
    {
        'id': 8,
        'name': 'DATA RECOVERY',
        'short_name': 'DATA',
        'price': 'Ksh 5,000',
        'price_value': 5000,
        'category': 'Computer',
        'color_rgb': (0, 200, 220),     # Tech Cyan
        'color_hex': '#00C8DC',
        'icon': ICON_DATA,
    },
    {
        'id': 9,
        'name': 'SMART HOME',
        'short_name': 'SMART',
        'price': 'Ksh 10,000',
        'price_value': 10000,
        'category': 'Smart Home',
        'color_rgb': (100, 150, 255),   # Smart Blue
        'color_hex': '#6496FF',
        'icon': ICON_SMART_HOME,
    },
    {
        'id': 10,
        'name': 'IT SUPPORT',
        'short_name': 'IT',
        'price': 'Ksh 5,000',
        'price_value': 5000,
        'category': 'Computer',
        'color_rgb': (0, 200, 220),     # Tech Cyan
        'color_hex': '#00C8DC',
        'icon': ICON_PC,
    },
    {
        'id': 11,
        'name': 'LED BRANDING',
        'short_name': 'LED',
        'price': 'Contact Us',
        'price_value': None,           # Special: no numeric price
        'category': 'LED',
        'color_rgb': (180, 100, 255),  # Neon Purple
        'color_hex': '#B464FF',
        'icon': ICON_LED,
        'special': True,               # Flag for special animation
    },
]
```

### 8.2 Pattern 1 Frame Builder

```python
def build_services_grid_frame(services_list, width=64, height=16):
    """
    Build a 64x16 frame with 3 services in columns.

    Args:
        services_list: List of 3 service dicts
        width: Display width (default 64)
        height: Display height (default 16)

    Returns:
        16x64 numpy array with RGB values
    """
    import numpy as np

    frame = np.zeros((height, width, 3), dtype=np.uint8)

    column_width = 20
    divider_width = 2

    for idx, service in enumerate(services_list[:3]):
        # Calculate column position
        col_start = idx * (column_width + divider_width)
        col_end = col_start + column_width

        # Apply brightness (30%)
        color = tuple(int(c * 0.30) for c in service['color_rgb'])

        # Draw service name (rows 1-5)
        draw_text(frame, service['name'],
                  x=col_start + 1, y=1,
                  color=color, font=FONT_5x7,
                  max_width=column_width - 2)

        # Draw divider line (row 6)
        frame[6, col_start:col_end] = (20, 20, 25)  # Dim white

        # Draw price (rows 8-12)
        draw_text(frame, service['price'],
                  x=col_start + 1, y=8,
                  color=color, font=FONT_5x7,
                  max_width=column_width - 2)

        # Draw price bar (row 14)
        bar_width = calculate_price_bar(service['price_value'])
        frame[14, col_start+2:col_start+2+bar_width] = color

    # Draw column dividers
    for i in range(1, 3):
        div_x = i * (column_width + divider_width) - divider_width
        frame[:, div_x:div_x+1] = (30, 30, 40)  # Divider color

    return frame


def calculate_price_bar(price_value):
    """Calculate price bar width (0-16 pixels)."""
    if price_value is None:  # Contact Us
        return 16  # Full bar
    elif price_value <= 1000:
        return 4
    elif price_value <= 3000:
        return 8
    elif price_value <= 8000:
        return 12
    else:
        return 16
```

### 8.3 Pattern 2 Scroll Buffer Builder

```python
def build_scroll_buffer(services, font, gap=15):
    """
    Build complete scroll buffer for all services.

    Args:
        services: List of service dicts
        font: Font dictionary
        gap: Gap between services in pixels

    Returns:
        List of (character, color) tuples for scrolling
    """
    scroll_buffer = []

    for service in services:
        # Add service name
        for char in service['name']:
            scroll_buffer.append((char, service['color_rgb']))

        # Add space
        scroll_buffer.append((' ', (0, 0, 0)))

        # Add separator
        scroll_buffer.append(('-', service['color_rgb']))
        scroll_buffer.append((' ', (0, 0, 0)))

        # Add price
        for char in service['price']:
            scroll_buffer.append((char, service['color_rgb']))

        # Add gap
        for _ in range(gap):
            scroll_buffer.append((' ', (0, 0, 0)))

    # Add BAITECH branding at end
    branding_text = "BAITECH - Tech You Need"
    brand_color = (0, 100, 255)  # Tech Blue
    for char in branding_text:
        scroll_buffer.append((char, brand_color))

    # Add large gap before loop
    for _ in range(gap * 3):
        scroll_buffer.append((' ', (0, 0, 0)))

    return scroll_buffer
```

---

## 9. Quality Assurance Checklist

### 9.1 Visual Quality

- [ ] All text readable at 5+ meters distance
- [ ] Color contrast sufficient for outdoor visibility
- [ ] Column dividers visible but not distracting
- [ ] Price bars accurately represent price ranges
- [ ] Icons recognizable at small size

### 9.2 Animation Quality

- [ ] Scroll speed consistent and readable
- [ ] Crossfade transitions smooth (30 steps)
- [ ] No flicker during transitions
- [ ] Frame timing accurate (within 5ms tolerance)
- [ ] Loop seamless (no visible jump)

### 9.3 Brand Compliance

- [ ] All colors match brand palette
- [ ] Service names abbreviated consistently
- [ ] NEW service (LED BRANDING) highlighted appropriately
- [ ] BAITECH branding visible in cycle
- [ ] Professional appearance maintained

### 9.4 Technical Compliance

- [ ] Pattern 1 brightness: 30% (within spec)
- [ ] Pattern 2 brightness: 45% (within spec)
- [ ] Frame rate: 30 FPS minimum
- [ ] Power consumption within budget
- [ ] Memory usage within ESP32 limits

---

## 10. Summary

### Pattern Comparison

| Attribute | Pattern 1: Grid | Pattern 2: Scroll |
|-----------|-----------------|-------------------|
| Brightness | 30% | 45% |
| Services per view | 3 | 1 |
| Cycle time | 24 seconds | 50 seconds |
| Best for | Quick scanning | Detailed reading |
| Complexity | Medium | Low |
| Information density | High | Medium |

### Recommended Usage

```
Business Hours Pattern Rotation:

08:00-12:00: Pattern 1 (Grid) - Morning rush, quick info
12:00-14:00: Pattern 2 (Scroll) - Lunch, detailed reading
14:00-18:00: Pattern 1 (Grid) - Afternoon, quick info
18:00-20:00: Pattern 2 (Scroll) - Evening, detailed reading

Or: Alternate every 5 minutes for variety
```

---

## Sources

### Design Research
- [Baitech Services Page](https://baitech.co.ke/services) - Official service listings
- [LED Matrix Display Best Practices](https://www.bibiled.com/zh/why-are-more-and-more-people-choosing-to-use-dynamic-mechanical-led-displays/) - Modern LED trends

### Project Documentation
- [Brand Design Spec](/docs/BRAND_DESIGN_SPEC.md) - Color palette and brand guidelines
- [Typography Design](/docs/TYPOGRAPHY_DESIGN.md) - Font specifications
- [Services Research](/docs/SERVICES_RESEARCH.md) - Service data and layout research

---

**Document Version**: 1.0
**Created**: 2026-02-21
**Author**: UX Design Agent
**Status**: Ready for Implementation
