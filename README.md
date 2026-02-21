# BAITECH LED Branding System

<div align="center">

![BAITECH Logo](assets/baitech_logo.png)

**A 64x16 LED Matrix Display System for Retail Branding**

[![ESP32](https://img.shields.io/badge/ESP32-DevKit_V1-blue)](https://www.espressif.com/en/products/devkits)
[![FastLED](https://img.shields.io/badge/FastLED-3.x-green)](https://fastled.io/)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-orange)](LICENSE)

[Features](#features) • [Hardware](#hardware) • [Software](#software) • [Installation](#installation) • [Patterns](#patterns)

</div>

---

## Overview

Custom LED branding system built for **Baitech Electronics & Tech Services** in Nairobi, Kenya. This project showcases 11 business services on a 64x16 LED matrix display (1,024 addressable LEDs) with animated patterns.

### Why This Project?

- **Visibility**: Stand out in a competitive market with dynamic digital signage
- **Cost-effective**: Built with off-the-shelf components (~$150 total)
- **Customizable**: Easy to modify services, colors, and animations
- **Simulation-first**: Test all patterns in software before hardware deployment

---

## Features

- **6 Animation Patterns** - Services scroll, promo flash, logo reveal, and more
- **11 Services Displayed** - Color-coded by category
- **Power Managed** - Smart brightness control (65% max = 10A limit)
- **Python Simulator** - Test patterns without hardware
- **Modular Architecture** - Easy to add new patterns
- **Variable-Width Typography** - Custom fonts optimized for LED

---

## Hardware

### Components

| Component | Quantity | Est. Cost |
|-----------|----------|-----------|
| ESP32 DevKit V1 | 1 | $8 |
| WS2812B 8x32 LED Panel | 4 | $60 |
| 5V 10A Power Supply | 1 | $15 |
| 74AHCT125 Level Shifter | 1 | $2 |
| 470Ω Resistor | 1 | $0.10 |
| 1000µF Capacitor | 1 | $0.50 |
| Jumper Wires | Various | $5 |
| **Total** | | **~$90** |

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
                    └─────────────────┘                │
                                                       │
                            GND ◄──────────────────────┘
```

### LED Panel Layout

```
┌─────────────────────────────────────────────────────────────────┐
│  Panel 0       Panel 1       Panel 2       Panel 3              │
│  8x32          8x32          8x32          8x32                 │
│  ─────────────►─────────────►─────────────►                    │
│                                                                 │
│  Total: 64 pixels wide × 16 pixels tall = 1,024 LEDs           │
└─────────────────────────────────────────────────────────────────┘
```

---

## Software

### Tech Stack

- **Firmware**: C++ with [FastLED](https://fastled.io/) library
- **Simulator**: Python 3 with [Pygame](https://pygame.org/) + [NumPy](https://numpy.org/)
- **Platform**: ESP32 Arduino Framework

### Project Structure

```
baitech-led-branding/
├── firmware/
│   ├── baitech_led.ino      # Main Arduino sketch
│   ├── config.h             # Hardware configuration
│   ├── patterns.h           # Pattern declarations
│   ├── patterns.cpp         # Pattern implementations
│   ├── animation_engine.h   # Animation controller
│   └── animation_engine.cpp # Transition logic
├── simulator/
│   ├── baitech_simulator.py # Main simulator
│   ├── font_data.py         # Custom LED fonts
│   ├── animations.py        # Animation helpers
│   └── renderer.py          # LED rendering
├── docs/
│   ├── SETUP.md             # Installation guide
│   ├── BRAND_DESIGN_SPEC.md # Design specifications
│   └── SERVICES_DESIGN.md   # Service categorization
├── assets/
│   └── diagrams/            # Wiring diagrams
└── README.md
```

---

## Installation

### Simulator (Quick Start)

```bash
# Clone the repository
git clone https://github.com/yourusername/baitech-led-branding.git
cd baitech-led-branding/simulator

# Install dependencies
pip install pygame numpy

# Run simulator
python baitech_simulator.py
```

### Hardware Deployment

1. **Install Arduino IDE** with ESP32 board support
2. **Install FastLED** library (Sketch → Include Library → Manage Libraries)
3. **Open** `firmware/baitech_led.ino`
4. **Configure** `config.h` for your setup
5. **Upload** to ESP32

See [docs/SETUP.md](docs/SETUP.md) for detailed instructions.

---

## Patterns

| # | Pattern | Description | Brightness |
|---|---------|-------------|------------|
| 1 | ServicesGrid | Vertical scroll, one service at a time | 50% |
| 2 | Services | Continuous slow scroll, all services | 70% |
| 3 | Promo | Flash deals with large typography | 85% |
| 4 | Showcase | Service highlights with features | 70% |
| 5 | Logo | BAITECH letter-by-letter reveal | 50% |
| 6 | ThankYou | Slow celebration animation | 70% |

### Simulator Controls

| Key | Action |
|-----|--------|
| 1-6 | Switch patterns directly |
| Space | Next pattern |
| A | Toggle auto-cycle |
| F | Toggle FPS display |
| B | Toggle brightness display |
| Q/ESC | Quit |

---

## Services Displayed

| Service | Category | Color |
|---------|----------|-------|
| CCTV Systems | Security | Blue |
| TV Mounting | Entertainment | Gold |
| PC Repair | Computer | Cyan |
| Network Setup | Networking | Teal |
| Home Theater | Entertainment | Gold |
| Solar Power | Energy | Green |
| Phone Repair | Mobile | Orange |
| Data Recovery | Computer | Cyan |
| Smart Home | Automation | Light Blue |
| IT Support | Computer | Cyan |
| LED Branding | Special | Purple |

---

## Power Management

The system is designed for a **10A (5V) power supply**:

- **Max LEDs**: 1,024 × 60mA = 61.4A at full white
- **Limited to**: 65% brightness = ~40A theoretical
- **Actual usage**: 20-30% average due to animations
- **Safety margin**: Fuse at 8A

### Power Injection

Connect 5V/GND at:
- Start of LED chain
- Every 256 LEDs (panel junctions)

---

## Development

### Adding a New Pattern

1. Create pattern class in `patterns.cpp`:
```cpp
class MyPattern : public Pattern {
public:
    MyPattern() : Pattern("MyPattern", BRIGHTNESS_CUSTOM, FRAME_INTERVAL_DEFAULT) {}
    void init() override { /* ... */ }
    void update() override { /* ... */ }
};
```

2. Register in `animation_engine.cpp`
3. Add to simulator `baitech_simulator.py`

### Code Style

- **C++**: Arduino conventions, camelCase methods
- **Python**: PEP 8, type hints
- **Comments**: Document timing-critical code

---

## Roadmap

- [ ] Hardware deployment at shop
- [ ] Mobile app for remote control
- [ ] IoT integration (weather, social feeds)
- [ ] Audio-reactive patterns
- [ ] Multi-location sync
- [ ] Commercial product offering

---

## Contributing

Contributions welcome! Areas of interest:

- New animation patterns
- Mobile app development
- PCB design for cleaner assembly
- Documentation improvements
- Bug fixes

---

## License

MIT License - See [LICENSE](LICENSE) for details.

---

## Contact

**Baitech Electronics & Tech Services**
- 📧 Email: mnent2025@gmail.com
- 📱 Phone: +254 799 954 672
- 🌐 Website: [baitech.co.ke](https://baitech.co.ke)
- 📍 Location: Nairobi, Kenya

---

## Acknowledgments

- [FastLED](https://fastled.io/) community for excellent documentation
- [ESP32](https://www.espressif.com/) for powerful, affordable microcontrollers
- [Pygame](https://pygame.org/) for making LED simulation accessible

---

<div align="center">

**Built with ❤️ in Nairobi, Kenya**

</div>
