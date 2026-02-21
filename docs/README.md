# Baitech LED Branding System

Premium Electronics & Tech Services - Nairobi, Kenya

## Overview

This project creates an elaborate LED visual animation system for the Baitech physical shop. The system displays branded content, services, promotions, and eye-catching animations to attract customers and showcase the tech-focused nature of the business.

## Services Highlighted

- **CCTV Systems** - Security & Surveillance Installation
- **TV Mounting** - Professional Wall Mounting Service
- **Computer Repair** - Hardware & Software Solutions
- **Network Setup** - Home & Office Networking

## Hardware Requirements

| Component | Specification |
|-----------|--------------|
| Controller | ESP32 DevKit V1 |
| LED Panels | 4x WS2812B 8x32 Panels |
| Total LEDs | 1024 pixels |
| Display Size | 64x16 pixels |
| Power Supply | 5V 10A |
| Button | Momentary push button |

## Directory Structure

```
baitech-led-branding/
├── firmware/
│   ├── baitech_led.ino      # Main Arduino sketch
│   ├── config.h              # Hardware configuration
│   ├── patterns.h            # Pattern declarations
│   ├── patterns.cpp          # Pattern implementations
│   ├── animation_engine.h    # Animation engine header
│   └── animation_engine.cpp  # Animation engine implementation
├── simulator/
│   └── baitech_simulator.py  # Python Pygame simulator
├── docs/
│   ├── README.md             # This file
│   └── SETUP.md              # Setup instructions
└── assets/
    └── (logo files, designs)
```

## Animation Patterns

### 1. Circuit (Idle)
- **Brightness**: 30%
- **Effect**: Circuit board traces with pulsing nodes
- **Use Case**: Ambient display when shop is open but idle

### 2. Services (Scrolling)
- **Brightness**: 45%
- **Effect**: Horizontally scrolling services list
- **Use Case**: Inform customers about available services

### 3. Promo (Flash Deals)
- **Brightness**: 65% (maximum)
- **Effect**: Flash deals with sparkle/confetti bursts
- **Use Case**: Special promotions, hot deals announcements

### 4. TechWave (Data Stream)
- **Brightness**: 50%
- **Effect**: Multiple vertical data waves with particles
- **Use Case**: Tech ambiance, digital service visualization

### 5. Logo (Brand)
- **Brightness**: 25%
- **Effect**: Static "BAITECH" logo with subtle glow pulse
- **Use Case**: Brand recognition, shop closed indicator

## Baitech Brand Colors

| Color | RGB | Usage |
|-------|-----|-------|
| Tech Blue | (0, 100, 255) | Primary brand |
| Neon Cyan | (0, 220, 220) | Secondary accents |
| Electric Green | (0, 255, 100) | Highlights |
| Orange | (255, 150, 0) | Promotions |
| Deep Space | (2, 5, 15) | Background |

## Quick Start

### Run Simulator

```bash
cd simulator
pip install pygame numpy
python baitech_simulator.py
```

### Upload to ESP32

1. Open `firmware/baitech_led.ino` in Arduino IDE
2. Install FastLED library
3. Select ESP32 DevKit V1 board
4. Upload to device

## Controls

### Simulator
- **1-5**: Switch patterns
- **Space**: Next pattern
- **A**: Toggle auto-cycle
- **F**: Toggle FPS display
- **B**: Toggle brightness display
- **Q/ESC**: Quit

### Hardware
- **Button Press**: Cycle through patterns
- **Auto-cycle**: 30-second intervals (configurable)

## Power Management

The system implements intelligent power management:

- Maximum brightness capped at 65% (166/255)
- Per-pattern brightness limits
- Estimated power draw: 20-80W depending on pattern
- Safe operating limit: 80% of 10A supply (8A)

## Contact

**Baitech Solutions**
- Phone: +254 799 954 672
- Email: mnent2025@gmail.com
- Location: Nairobi, Kenya
- Website: https://baitech.co.ke

---

*Developed with reference to the rgb-branding launch test project*
