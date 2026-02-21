# Baitech Services Research Report

**Date:** 2026-02-21
**Researcher:** Tech Research Agent
**Project:** Baitech LED Branding Redesign

---

## Executive Summary

This research report compiles all services offered by Baitech (fetched from https://baitech.co.ke/services), adds a new LED Design & Animation service, and provides creative column layout recommendations for displaying services on a 64x16 LED matrix display. The research identified 10 existing services with pricing, and proposes multiple layout strategies for effective service display on small LED matrices.

---

## 1. Complete Service List

### 1.1 Services from Website (baitech.co.ke/services)

| # | Category | Service Name | Description | Starting Price |
|---|----------|--------------|-------------|----------------|
| 1 | Security Systems | Surveillance & Security System Installation | Professional setup of CCTV cameras, alarm systems, and remote monitoring solutions for residential and commercial properties. Includes system configuration, testing, and user training. | Ksh 2,999.98 |
| 2 | Entertainment Systems | TV Wall Mounting Service | Professional TV wall mounting service for all TV sizes up to 85 inches. Includes bracket installation, cable management, and alignment. | Ksh 699.96 |
| 3 | Computer Services | Computer & Laptop Repair | Comprehensive diagnostic and repair service for desktop computers and laptops. Covers hardware issues, software problems, virus removal, and performance optimization. | Ksh 1,000 |
| 4 | Networking | Home & Office Network Setup | Professional network installation and configuration for homes and offices. Includes router setup, WiFi optimization, network security, and multi-device connectivity. | Ksh 2,500 |
| 5 | Entertainment Systems | Home Theater System Installation | Complete home theater setup including TV, sound system, streaming devices, and smart home integration. Professional calibration for optimal audio-visual experience. | Ksh 8,000 |
| 6 | Solar & Energy | Solar Power System Installation | Complete solar power system design and installation for homes and businesses. Includes solar panels, inverters, battery backup, and grid connection. | Ksh 150,000 |
| 7 | Mobile Services | Mobile Phone Repair | Professional phone repair service for all major mobile brands. Quick turnaround with genuine or high-quality replacement parts. | Ksh 500 |
| 8 | Computer Services | Data Recovery Service | Professional data recovery from failed hard drives, SSDs, memory cards, and other storage devices. No data, no charge policy. | Ksh 5,000 |
| 9 | Smart Home | Smart Home Automation Setup | Transform your home with smart automation. Includes smart lighting, climate control, security integration, and voice assistant setup. | Ksh 10,000 |
| 10 | Computer Services | IT Equipment Maintenance Package | Comprehensive maintenance package for computers, networks, and office equipment. Includes regular checkups, software updates, and priority support. | Ksh 5,000 |

### 1.2 NEW SERVICE to Add

| # | Category | Service Name | Description | Starting Price |
|---|----------|--------------|-------------|----------------|
| 11 | LED & Branding | LED Design & Animation / Branding | LED display design, animation creation, and branding services for businesses. Includes custom animations, scrolling text, promotional content, and digital signage solutions. | Contact for Quote |

### 1.3 Service Categories Summary

| Category | Service Count | Price Range |
|----------|---------------|-------------|
| Security Systems | 1 | Ksh 2,999.98 |
| Entertainment Systems | 2 | Ksh 699.96 - Ksh 8,000 |
| Computer Services | 3 | Ksh 1,000 - Ksh 5,000 |
| Networking | 1 | Ksh 2,500 |
| Solar & Energy | 1 | Ksh 150,000 |
| Mobile Services | 1 | Ksh 500 |
| Smart Home | 1 | Ksh 10,000 |
| LED & Branding (NEW) | 1 | Contact for Quote |

---

## 2. Column Layout Research for 64x16 LED Matrix

### 2.1 Display Constraints

| Parameter | Value | Impact |
|-----------|-------|--------|
| Width | 64 pixels | Limits characters per line (8-10 chars with 6px font) |
| Height | 16 pixels | Can display 2 lines of 6-8px text or 1 line of 12px text |
| Total LEDs | 1024 | ~350-400 active for text |
| Aspect Ratio | 4:1 | Very wide, horizontal emphasis |

### 2.2 Font Size Recommendations for Readability

Based on research into small LED displays:

| Font Size | Use Case | Max Characters | Readability Distance |
|-----------|----------|----------------|---------------------|
| 5x7 pixels | Compact text, scrolling | ~10 chars visible | 3-5 meters |
| 6x8 pixels | Standard services | ~8 chars visible | 5-8 meters |
| 8x12 pixels | Headlines, brand | ~6 chars visible | 8-12 meters |
| 3x5 pixels | Tickers, prices | ~15 chars visible | 2-3 meters |

**Recommendation:** Use 5x7 or 6x8 font for service names to balance readability and space.

**Sources:**
- [TFT_eSPI Font Configuration](https://blog.csdn.net/u014421313/article/details/125989227) - Font sizing for small displays
- [TFT_eSPI Wearable Display Optimization](https://m.blog.csdn.net/gitblog_00082/article/details/154719026) - Small display optimization tips
- [ESPHome Fonts Component](https://m.blog.csdn.net/qq_41830158/article/details/131669848) - Font configuration best practices

---

## 3. Column Layout Strategies

### 3.1 Strategy A: Single-Line Horizontal Scroll

**Description:** Services scroll horizontally one at a time, right to left.

```
+------------------------------------------------------------------+
|                                                                  |
|     C C T V   S Y S T E M S   |   K s h   2 , 9 9 9 +           |
|                                                                  |
+------------------------------------------------------------------+
```

**Advantages:**
- Maximum text size (can use 8-12px fonts)
- Clear, uncluttered display
- Each service gets full attention

**Disadvantages:**
- Only one service visible at a time
- Longer wait time to see all services

**Animation Timing:**
```
Scroll Speed: 1-2 pixels per frame (30 FPS)
Display Pause: 2000ms when service fully visible
Gap Between Services: 15 pixels
Full Cycle Time: ~45 seconds (10 services)
```

### 3.2 Strategy B: Two-Column Static Display

**Description:** Two services displayed simultaneously, alternating on timer.

```
+------------------------------------------------------------------+
|  [1] CCTV INSTALL.....Ksh 2,999  |  [2] TV MOUNTING...Ksh 700   |
|                                                                  |
+------------------------------------------------------------------+
```

**Layout Specifications:**
```
Column 1: X=0 to X=31 (32 pixels)
Column 2: X=33 to X=63 (31 pixels)
Divider: X=32 (1 pixel gap)
Row Position: Y=4 to Y=11 (8px height)
```

**Advantages:**
- Two services visible at once
- Easier to scan for customers
- Less animation complexity

**Disadvantages:**
- Smaller font required (5x7 max)
- Limited text per service

### 3.3 Strategy C: Three-Column Rotating Grid

**Description:** Services organized in categories, rotating through columns.

```
+------------------------------------------------------------------+
|  SECURITY     |    COMPUTER     |    MOBILE                     |
|  CCTV         |    REPAIR       |    PHONE FIX                  |
|  Ksh 2,999    |    Ksh 1,000    |    Ksh 500                    |
+------------------------------------------------------------------+
```

**Layout Specifications:**
```
Column 1: X=0-20 (21 pixels)
Column 2: X=22-42 (21 pixels)
Column 3: X=44-63 (20 pixels)
Text per column: Category + Service + Price
Rotation: Every 5 seconds
```

**Advantages:**
- Organized by category
- Multiple services visible
- Professional appearance

**Disadvantages:**
- Very small font required (4x6)
- May be hard to read from distance

### 3.4 Strategy D: Vertical Stack with Price Ticker

**Description:** Service name on top line, price ticker on bottom.

```
+------------------------------------------------------------------+
|        S E C U R I T Y   S Y S T E M S                           |
|        > CCTV | ALARMS | MONITORING                              |
+------------------------------------------------------------------+
|  Ksh 500 | Ksh 700 | Ksh 1,000 | Ksh 2,500 | Ksh 3,000+         |
+------------------------------------------------------------------+
```

**Layout Specifications:**
```
Top Line (Y=0-7): Service category/name (8-10px font)
Bottom Line (Y=9-15): Price ticker scrolling (5x7 font)
Ticker Speed: Continuous scroll
```

**Advantages:**
- Separates service from price visually
- Price ticker always moving (attracts attention)
- Category focus

**Disadvantages:**
- Price disconnected from specific service
- More complex implementation

### 3.5 Strategy E: Icon + Text Pairs (Recommended)

**Description:** Simple icons paired with short service names, cycling through.

```
+------------------------------------------------------------------+
|  [CAM] CCTV    [TV] TV MOUNT    [PC] REPAIR                     |
+------------------------------------------------------------------+
```

**Icon Design (8x8 pixels each):**

```
Camera Icon:          TV Icon:            Computer Icon:
  [][][][]             ████████           ████ ████
  []    []             █      █           █  █ █  █
  [] OO []             █      █           ████████
  []    []             ████████           █  █ █  █
  [][][][]                                 ████ ████
```

**Layout Specifications:**
```
Icon Size: 8x8 pixels
Icon Position: Y=4-11
Text Width: 10-12 pixels per service
Spacing: 4 pixels between pairs
Services per frame: 3
Rotation: Every 4 seconds
```

**Advantages:**
- Visual recognition faster than text
- Compact representation
- Professional, modern look

**Disadvantages:**
- Requires icon design work
- Limited detail

---

## 4. Animation Techniques for Service Lists

### 4.1 Scrolling Animation Patterns

Based on research into LED display animation:

| Animation Type | Description | Use Case |
|---------------|-------------|----------|
| Scroll Left | Text moves right to left | Default for services |
| Scroll Up | Text moves bottom to top | Multi-line lists |
| Character-by-Character | Letters appear one by one | Attention-grabbing |
| Fade In/Out | Smooth opacity transition | Elegant, professional |
| Wipe | New text overwrites old | Quick transitions |

**Sources:**
- [LED Multi-line Display Settings](https://wap.zol.com.cn/ask/details_3151582_5662256_3.html) - Multi-line configuration
- [LED Animation Effects Tutorial](https://jingyan.baidu.com/article/fb48e8bef209b66e632e1467.html) - Animation window design
- [LED Scrolling and Static Text](https://tsgg.siglff.com/xinwenzixun/ggyx/49773.html) - Text window types

### 4.2 Recommended Animation Sequence

```
SERVICE DISPLAY CYCLE (60 seconds total):

00s-05s: Logo Pulse (BAITECH branding)
05s-10s: Fade transition
10s-20s: Service 1-3 scroll (horizontal)
20s-25s: TechWave animation (visual break)
25s-35s: Service 4-6 scroll (horizontal)
35s-40s: Circuit Pulse (ambient)
40s-50s: Service 7-10 scroll (horizontal)
50s-55s: TechWave animation
55s-60s: Logo Pulse
[LOOP]
```

### 4.3 Column-by-Column Scrolling Implementation

```cpp
// Pseudocode for column scrolling
void scrollServices() {
    for (int x = 63; x >= 0; x--) {
        // Shift all columns left by 1
        for (int col = 0; col < 63; col++) {
            display[col] = display[col + 1];
        }
        // Load new column from service buffer
        display[63] = serviceBuffer[scrollPosition];
        scrollPosition++;

        // Update display
        FastLED.show();
        delay(33); // 30 FPS
    }
}
```

**Sources:**
- [Arduino LED Matrix Scrolling](https://m.elecfans.com/article/1881809.html) - Scrolling text implementation
- [DMD-P10 Display Library](https://wenku.csdn.net/doc/5w33ud16yc) - P10 LED driver library

---

## 5. Creative Display Ideas for 64x16 Matrix

### 5.1 Idea 1: Service Carousel

**Concept:** Services rotate like a carousel, with center service highlighted.

```
+------------------------------------------------------------------+
|        <<  CCTV SYSTEMS  >>                                      |
|        Starting from Ksh 2,999                                   |
+------------------------------------------------------------------+
```

**Implementation:**
- Left/right arrows indicate direction
- Center service has brighter color
- Peripheral services visible at edges (faded)

### 5.2 Idea 2: Category Tabs

**Concept:** Tab-style navigation with category icons.

```
+------------------------------------------------------------------+
| [SECURITY] [COMPUTER] [MOBILE] [SOLAR] [HOME]                    |
+------------------------------------------------------------------+
|  CCTV Installation                                               |
|  Professional setup - Ksh 2,999+                                 |
+------------------------------------------------------------------+
```

**Implementation:**
- Top row: Category tabs (5 categories fit)
- Active tab highlighted in Cyan
- Bottom area: Selected category's first service

### 5.3 Idea 3: Price Range Indicator

**Concept:** Visual price bar showing service affordability.

```
+------------------------------------------------------------------+
|  COMPUTER REPAIR                                                 |
|  Ksh 1,000                                                       |
|  |----[--]---------------------------------------------------|   |
|  Ksh 500                                              Ksh 150,000|
+------------------------------------------------------------------+
```

**Implementation:**
- Service name on line 1
- Price on line 2
- Price bar on line 3-4 showing position in range
- Min/max prices on ends

### 5.4 Idea 4: Animated Service Icons

**Concept:** Animated icons that pulse/glow when their service is displayed.

```
+------------------------------------------------------------------+
|                                                                  |
|     [#####]  CCTV SYSTEMS  -  Ksh 2,999+                        |
|     [#   #]                                                      |
|     [# O #]  <icon pulses>                                       |
|     [#####]                                                      |
+------------------------------------------------------------------+
```

**Implementation:**
- Icon on left side (8x12 pixels)
- Text on right side
- Icon brightness pulses during display
- Glow effect extends 2-3 pixels

### 5.5 Idea 5: Dual-Language Support

**Concept:** English and Swahili alternating or stacked.

```
+------------------------------------------------------------------+
|  CCTV SYSTEMS  /  MIFUMO YA CCTV                                 |
|  From Ksh 2,999  /  Kuanzia Ksh 2,999                            |
+------------------------------------------------------------------+
```

**Implementation:**
- Top line: English
- Bottom line: Swahili
- Alternating highlight colors

---

## 6. Service Abbreviations for Small Display

To fit service names on the 64-pixel width, use these abbreviations:

| Full Service Name | Abbreviation (Fits) | Character Count |
|-------------------|---------------------|-----------------|
| Surveillance & Security System Installation | CCTV SYSTEMS | 12 |
| TV Wall Mounting Service | TV MOUNTING | 11 |
| Computer & Laptop Repair | PC REPAIR | 9 |
| Home & Office Network Setup | NETWORK SETUP | 13 |
| Home Theater System Installation | HOME THEATER | 12 |
| Solar Power System Installation | SOLAR POWER | 11 |
| Mobile Phone Repair | PHONE REPAIR | 12 |
| Data Recovery Service | DATA RECOVERY | 13 |
| Smart Home Automation Setup | SMART HOME | 10 |
| IT Equipment Maintenance Package | IT SUPPORT | 10 |
| LED Design & Animation / Branding | LED BRANDING | 12 |

---

## 7. Recommended Layout for Implementation

### Primary Recommendation: Strategy E (Icon + Text Pairs) with Horizontal Scroll

**Rationale:**
1. Icons provide instant visual recognition
2. Text pairs provide detail
3. 3 services per frame is optimal for memory
4. Horizontal scroll is expected behavior
5. Fits within 64x16 constraints

**Layout Specification:**

```
+------------------------------------------------------------------+
|                                                                  |
|  [icon] SERVICE_1    [icon] SERVICE_2    [icon] SERVICE_3       |
|         Ksh XXXX           Ksh XXXX           Ksh XXXX          |
|                                                                  |
+------------------------------------------------------------------+

Icon: 8x8 pixels, position Y=2-9
Service Name: 6x8 font, position Y=2-9, right of icon
Price: 4x6 font, position Y=10-15, below service name
Spacing between pairs: 4 pixels
```

**Animation Flow:**
```
Frame 1: [CAM] CCTV  [TV] TV MOUNT  [PC] REPAIR
         Ksh 3,000   Ksh 700        Ksh 1,000

Pause 4 seconds

Scroll transition (1 second)

Frame 2: [NET] NETWORK  [THEATER] HOME  [SOLAR] SOLAR
         Ksh 2,500       Ksh 8,000        Ksh 150K

Pause 4 seconds

...continue through all services...

Loop back to Frame 1
```

---

## 8. Technical Implementation Notes

### 8.1 Memory Requirements

```
Per Service Data:
- Icon bitmap: 8x8 = 64 bits = 8 bytes
- Service name: ~12 chars = 12 bytes
- Price string: ~10 chars = 10 bytes
- Total per service: ~30 bytes

All 11 services: ~330 bytes (very manageable)
Animation buffers: ~2KB
Total memory: ~3KB (well under ESP32 520KB limit)
```

### 8.2 Color Coding by Category

| Category | Color | RGB Value |
|----------|-------|-----------|
| Security Systems | Alert Red | (255, 50, 50) |
| Entertainment | Gold Accent | (255, 200, 50) |
| Computer Services | Tech Blue | (0, 100, 255) |
| Networking | Neon Cyan | (0, 220, 220) |
| Solar & Energy | Electric Green | (0, 255, 100) |
| Mobile Services | Promo Orange | (255, 150, 0) |
| Smart Home | Tech Blue | (0, 100, 255) |
| LED & Branding (NEW) | Neon Cyan | (0, 220, 220) |

---

## 9. Comparison Matrix: Layout Strategies

| Criterion | Weight | Strategy A | Strategy B | Strategy C | Strategy D | Strategy E |
|-----------|--------|------------|------------|------------|------------|------------|
| Readability | 30% | 9/10 | 7/10 | 5/10 | 6/10 | 8/10 |
| Information Density | 25% | 4/10 | 7/10 | 9/10 | 8/10 | 7/10 |
| Visual Appeal | 20% | 7/10 | 6/10 | 7/10 | 6/10 | 9/10 |
| Implementation Complexity | 15% | 9/10 | 7/10 | 5/10 | 6/10 | 7/10 |
| Brand Alignment | 10% | 8/10 | 7/10 | 6/10 | 7/10 | 9/10 |
| **TOTAL** | | **7.2** | **6.8** | **6.4** | **6.6** | **7.9** |

**Winner:** Strategy E (Icon + Text Pairs)

---

## 10. RECOMMENDATION

**Primary Choice:** Strategy E - Icon + Text Pairs with Horizontal Scroll

**Confidence Level:** High (85%)

**Reasoning:**
1. Icons provide instant category recognition for passersby
2. Text + price provides necessary detail for interested customers
3. 3 services per frame balances information density with readability
4. Horizontal scroll is familiar pattern for LED displays
5. Fits within 64x16 constraints with appropriate font sizing
6. Color coding by category reinforces brand organization
7. Animation complexity is moderate - achievable within timeline

**Alternative:** Strategy A (Single-Line Horizontal Scroll) if icons cannot be designed in time. This provides maximum readability with simplest implementation.

---

## 11. References

### Website Source
- [Baitech Services Page](https://baitech.co.ke/services) - Official service listings and pricing

### LED Matrix Display Research
- [Arduino LED Matrix Scrolling](https://m.elecfans.com/article/1881809.html) - Scrolling text implementation
- [DMD-P10 Display Library](https://wenku.csdn.net/doc/5w33ud16yc) - P10 LED driver library with examples
- [P10 LED Full-Color Display](https://baike.baidu.com/item/P10LED%E5%85%A8%E5%BD%A9%E6%98%BE%E7%A4%BA%E5%B1%8F/1530088) - Technical specifications

### Multi-Column Layout Research
- [LED Multi-line Display Settings](https://wap.zol.com.cn/ask/details_3151582_5662256_3.html) - Multi-line text configuration
- [LED Animation Effects Tutorial](https://jingyan.baidu.com/article/fb48e8bef209b66e632e1467.html) - Animation window design
- [LED Scrolling vs Static Text](https://zhidao.baidu.com/question/560958180921475012.html) - Text configuration options
- [LED Display Text Window Types](https://tsgg.siglff.com/xinwenzixun/ggyx/49773.html) - Window configuration guide

### Font and Readability Research
- [TFT_eSPI Font Configuration](https://blog.csdn.net/u014421313/article/details/125989227) - Font sizing for small displays
- [TFT_eSPI Wearable Optimization](https://m.blog.csdn.net/gitblog_00082/article/details/154719026) - Small display optimization tips
- [ESPHome Fonts Component](https://m.blog.csdn.net/qq_41830158/article/details/131669848) - Font configuration best practices

### Project Documentation
- [Brand Design Spec](/docs/BRAND_DESIGN_SPEC.md) - Color palette and pattern specifications
- [Typography Design](/docs/TYPOGRAPHY_DESIGN.md) - Font definitions for BAITECH display

---

**Document Version:** 1.0
**Last Updated:** 2026-02-21
**Author:** Tech Research Agent
**Status:** Ready for Implementation

---

**HUMAN DECISION REQUIRED**

This research provides evidence and analysis for displaying services on the 64x16 LED matrix. The final layout strategy selection requires human approval. Key decisions needed:

1. Confirm which layout strategy to implement (E recommended)
2. Approve service abbreviations
3. Confirm color coding scheme by category
4. Decide on icon design approach (custom vs. simplified)
