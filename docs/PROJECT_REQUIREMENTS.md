# Baitech LED Animation Redesign Project

## Project Overview

**Business**: Baitech - Premium Electronics & Tech Services
**Location**: Nairobi, Kenya
**Website**: https://baitech.co.ke
**Project Goal**: Redesign LED animation patterns to create modern, vibrant, professional displays that represent a tech brand

## Business Context

### Services Offered
- CCTV Systems
- TV Mounting
- Computer Repair
- Network Setup

### Products Sold
- Audio equipment
- Computer accessories
- Mobile accessories
- Gaming products

## Technical Specifications

### Display Hardware
- **Display Size**: 64x16 pixels
- **Total LEDs**: 1024
- **Platform**: ESP32 microcontroller
- **LED Type**: WS2812B (addressable RGB)
- **Max Brightness**: 65% (power safety constraint)

### Software Components
1. **Firmware**: C++ code running on ESP32
   - Files: `firmware/patterns.cpp`, `firmware/patterns.h`
   - Must handle real-time LED control
   - Power management required

2. **Simulator**: Python-based visualization
   - File: `simulator/baitech_simulator.py`
   - Must match firmware patterns exactly
   - Used for testing and preview

## Deliverables

### Phase 1: Research & Design (UX Designer Agent)
- [ ] Brand research document
- [ ] Color palette (HEX values)
- [ ] Animation mood board
- [ ] 5-6 unique pattern concepts

**Quality Gates**:
- Human approval of color scheme
- Requirements validated against brand

### Phase 2: Architecture & Planning (System Architect Agent)
- [ ] Pattern architecture specification
- [ ] Technical specifications for each pattern
- [ ] Timing and brightness guidelines
- [ ] Power management strategy

**Quality Gates**:
- Architecture approved
- Technical specs complete

### Phase 3: Implementation (Feature Implementation Agent)
- [ ] Updated firmware patterns (C++)
- [ ] Updated simulator patterns (Python)
- [ ] Code documentation

**Quality Gates**:
- All tests pass
- Code coverage 80%+
- Code review approved

### Phase 4: Quality Assurance (QA Agent)
- [ ] Pattern validation report
- [ ] Color accuracy verification
- [ ] Performance testing results
- [ ] Firmware-simulator match verification

**Quality Gates**:
- All tests pass
- Integration tests pass

## Design Requirements

### Color Philosophy
- Vibrant, modern, tech-focused
- High contrast for visibility
- Energy and professionalism balance
- Suitable for electronics retail environment

### Animation Principles
- Eye-catching but not distracting
- Smooth transitions
- Clear messaging capability
- Various energy levels (calm to dynamic)
- Professional appearance

### Pattern Categories
1. **Brand Showcase**: Baitech logo/name display
2. **Service Promotion**: Highlight individual services
3. **Product Showcase**: Feature product categories
4. **Ambient**: Background/atmospheric patterns
5. **Special Effects**: Attention-grabbing moments
6. **Transitions**: Smooth switches between patterns

## Technical Constraints

1. **Power Management**: Must respect 65% brightness limit
2. **Memory**: ESP32 RAM constraints considered
3. **Performance**: 60 FPS target for smooth animation
4. **Synchronization**: Firmware and simulator must produce identical output
5. **Maintainability**: Well-documented, modular code

## Project Structure

```
/media/munen/muneneENT/ADVERTISEMENT/baitech-led-branding/
├── docs/                          # Documentation
│   ├── PROJECT_REQUIREMENTS.md    # This file
│   ├── BRAND_RESEARCH.md          # UX research output
│   ├── PATTERN_SPECS.md           # Technical specifications
│   └── QA_REPORT.md               # QA validation report
├── firmware/                      # ESP32 firmware
│   ├── patterns.cpp
│   └── patterns.h
├── simulator/                     # Python simulator
│   └── baitech_simulator.py
└── .ai/                          # Workflow orchestration
    ├── state/
    ├── escalations/
    └── checkpoints/
```

## Success Criteria

1. All patterns execute correctly on hardware
2. Simulator accurately represents hardware output
3. Color palette reflects Baitech brand identity
4. Animations are visually appealing and professional
5. Power constraints are respected
6. Code is well-documented and maintainable

## Timeline

- **Phase 1**: Research & Design
- **Phase 2**: Architecture & Planning
- **Phase 3**: Implementation
- **Phase 4**: Quality Assurance

---

**Project Initialized**: 2026-02-20
**Workflow Orchestrator Version**: 3.0
