# Baitech LED Branding System - Setup Guide

## Table of Contents

1. [Hardware Setup](#hardware-setup)
2. [Software Setup](#software-setup)
3. [Simulator Setup](#simulator-setup)
4. [Configuration](#configuration)
5. [Troubleshooting](#troubleshooting)

---

## Hardware Setup

### Components List

| Component | Quantity | Notes |
|-----------|----------|-------|
| ESP32 DevKit V1 | 1 | Any ESP32 variant works |
| WS2812B 8x32 LED Panel | 4 | Flexible or rigid PCB |
| 5V 10A Power Supply | 1 | Mean Well LRS-100-5 recommended |
| 74AHCT125 Level Shifter | 1 | Optional but recommended |
| 470Ω Resistor | 1 | Data line protection |
| 1000µF Capacitor | 1 | Power smoothing |
| Push Button | 1 | Normally open momentary |
| JST Connectors | Various | For LED panel connections |
| Wire (18AWG) | 2m | Power distribution |

### Wiring Diagram

```
                    ┌─────────────────┐
                    │    ESP32        │
                    │                 │
    5V PSU ─────────┤ VIN         18 ├─────[470Ω]────► LED DATA IN
                    │                 │
    GND ────────────┤ GND        GND ├────────────────► LED GND
                    │                 │
                    │             21 ├─────[BUTTON]────┤
                    │                 │                │
                    │             22 ├─────[LED]──────┤
                    │                 │                │
                    └─────────────────┘                │
                                                       │
                            GND ◄──────────────────────┘
```

### LED Panel Arrangement

```
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │   Panel 0          Panel 1          Panel 2          Panel 3│
    │   (0,0)→          (0,0)→           (0,0)→           (0,0)→  │
    │   ┌─────┐         ┌─────┐          ┌─────┐          ┌─────┐│
    │   │     │         │     │          │     │          │     ││
    │   │8x32 │────────►│8x32 │─────────►│8x32 │─────────►│8x32 ││
    │   │     │         │     │          │     │          │     ││
    │   └─────┘         └─────┘          └─────┘          └─────┘│
    │                                                             │
    │   Total: 64 pixels wide x 16 pixels tall = 1024 LEDs       │
    └─────────────────────────────────────────────────────────────┘
```

### Power Distribution

**Critical**: Use proper power injection!

1. Connect 5V/GND at the **start** of the LED chain
2. Add power injection every **256 LEDs** (each panel junction)
3. Use **18AWG or thicker** wire for power runs

```
    PSU 5V ─────┬───── Panel 0 ───── Panel 1 ───── Panel 2 ───── Panel 3
                │         │              │              │              │
                └─────────┴──────────────┴──────────────┴──────────────┘
                         Power injection points
```

---

## Software Setup

### Arduino IDE Configuration

1. **Install Arduino IDE** (2.0+ recommended)
   - Download from: https://www.arduino.cc/en/software

2. **Add ESP32 Board Support**
   ```
   File → Preferences → Additional Boards Manager URLs
   Add: https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

3. **Install ESP32 Boards**
   ```
   Tools → Board → Boards Manager
   Search: ESP32
   Install: ESP32 by Espressif Systems
   ```

4. **Install FastLED Library**
   ```
   Sketch → Include Library → Manage Libraries
   Search: FastLED
   Install: FastLED by Daniel Garcia
   ```

### Board Settings

```
Board:              ESP32 Dev Module
Upload Speed:       921600
CPU Frequency:      240MHz (WiFi/BT)
Flash Frequency:    80MHz
Flash Mode:         QIO
Flash Size:         4MB (32Mb)
Partition Scheme:   Default 4MB with spiffs
Debug Level:        None
PSRAM:              Disabled
```

### Upload Process

1. Connect ESP32 via USB
2. Select correct COM port: `Tools → Port → COMxx`
3. Open `firmware/baitech_led.ino`
4. Click **Upload** (→ button)
5. Monitor serial output at **115200 baud**

---

## Simulator Setup

### Requirements

- Python 3.8+
- pygame
- numpy

### Installation

```bash
# Navigate to simulator directory
cd baitech-led-branding/simulator

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
.\venv\Scripts\activate   # Windows

# Install dependencies
pip install pygame numpy

# Run simulator
python baitech_simulator.py
```

### Simulator Controls

| Key | Action |
|-----|--------|
| 1 | Circuit pattern (ambient) |
| 2 | Services pattern (scrolling) |
| 3 | Promo pattern (flash deals) |
| 4 | TechWave pattern (data stream) |
| 5 | Logo pattern (brand display) |
| Space | Next pattern |
| A | Toggle auto-cycle |
| F | Toggle FPS display |
| B | Toggle brightness display |
| Q/ESC | Quit |

---

## Configuration

### Adjusting Brightness

Edit `firmware/config.h`:

```cpp
// Brightness percentages (0-100)
#define BRIGHTNESS_IDLE_PERCENT 30
#define BRIGHTNESS_SERVICES_PERCENT 45
#define BRIGHTNESS_PROMO_PERCENT 65      // Maximum
#define BRIGHTNESS_TECHWAVE_PERCENT 50
#define BRIGHTNESS_LOGO_PERCENT 25
```

### Changing Colors

Edit `firmware/config.h`:

```cpp
// Brand colors
#define BRAND_COLOR_PRIMARY CRGB(0, 100, 255)    // Tech Blue
#define BRAND_COLOR_SECONDARY CRGB(0, 220, 220)  // Neon Cyan
#define BRAND_COLOR_ACCENT CRGB(0, 255, 100)     // Electric Green
```

### Customizing Services Text

Edit `firmware/config.h`:

```cpp
#define SERVICE_COUNT 4
static const char* SERVICES[] = {
    "CCTV SYSTEMS",
    "TV MOUNTING",
    "COMPUTER REPAIR",
    "NETWORK SETUP"
};
```

### Auto-Cycle Interval

Edit `firmware/baitech_led.ino`:

```cpp
// Change 30000 to desired milliseconds
animationEngine.setAutoCycle(true, 30000);  // 30 seconds
```

---

## Troubleshooting

### LEDs Not Lighting

1. **Check power supply**: Measure 5V at LED input
2. **Check data connection**: Verify GPIO 18 connection
3. **Check LED type**: Ensure WS2812B (not WS2811)
4. **Verify ground**: Common ground between ESP32 and LEDs

### Flickering Display

1. **Add level shifter**: ESP32 is 3.3V, LEDs expect 5V data
2. **Add capacitor**: 1000µF across power supply
3. **Reduce brightness**: Lower brightness percentages
4. **Check power injection**: Ensure power at each panel

### Pattern Not Changing

1. **Check button wiring**: Pull-up to 3.3V, button to GND
2. **Verify pin**: Default is GPIO 21
3. **Serial debug**: Check serial monitor for messages

### Compilation Errors

```
Error: 'CRGB' does not name a type
```
**Solution**: Install FastLED library

```
Error: Board not found
```
**Solution**: Install ESP32 board support

### Simulator Issues

```
ModuleNotFoundError: No module named 'pygame'
```
**Solution**: `pip install pygame numpy`

---

## Performance Notes

| Pattern | Brightness | Est. Power | FPS |
|---------|------------|------------|-----|
| Circuit | 30% | ~30W | 15 |
| Services | 45% | ~45W | 30 |
| Promo | 65% | ~80W | 40 |
| TechWave | 50% | ~50W | 30 |
| Logo | 25% | ~25W | 10 |

---

## Safety Warnings

⚠️ **Electrical Safety**
- Always disconnect power before wiring
- Use properly rated power supply
- Ensure adequate ventilation
- Do not exceed 10A current draw

⚠️ **LED Safety**
- Do not look directly at LEDs at high brightness
- LEDs can get warm during operation
- Use proper strain relief on connections

---

## Support

For technical support:
- **Email**: mnent2025@gmail.com
- **Phone**: +254 799 954 672
- **Website**: https://baitech.co.ke

---

*Document Version: 1.0*
*Last Updated: February 2026*
