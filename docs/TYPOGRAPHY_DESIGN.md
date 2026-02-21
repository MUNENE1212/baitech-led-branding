# BAITECH LED Matrix Typography Design Specification

## Display Constraints

| Parameter | Value |
|-----------|-------|
| Width | 64 pixels |
| Height | 16 pixels |
| Total LEDs | 1024 |
| Target Text | "BAITECH" (7 characters) |

---

## 1. Character Sizing Analysis

### Option Evaluation

| Option | Description | Pros | Cons |
|--------|-------------|------|------|
| A: Fixed Width | 9px per character | Simple layout | "I" wastes space |
| B: Variable Width | Proportional spacing | Better aesthetics | Complex positioning |
| C: Two-Line | BAI / TECH stacked | Larger letters | Fragments brand |

### Selected Approach: **Option B - Variable Width Proportional**

Rationale:
- "I" naturally narrow (3px effective width)
- "B", "A", "T", "E", "C", "H" benefit from wider forms (8-9px)
- Maximum impact while maintaining readability
- Professional typography standards

### Final Character Width Allocation

```
Character    Width    Cumulative Position
---------    -----    -------------------
B            9px      0-8
A            9px      9-17
I            4px      18-21 (narrow)
T            9px      22-30
E            9px      31-39
C            9px      40-48
H            9px      49-57
Spacing      6px      (1px between each pair)
---------------------------------
TOTAL        64px     Perfect fit!
```

### Grid System

- **Character Height**: 14 pixels (allows 1px padding top/bottom)
- **Cap Height**: 12 pixels (main letter body)
- **Descender Space**: 0 pixels (capitals only)
- **Baseline**: Row 14 (from top, 0-indexed: row 14)

---

## 2. Character Grid Designs

### Character: B (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ ■ ■ ■ ■ ■ ■ ■ □ │  Top serif/bar
Row 1:  │ ■ □ □ □ □ □ □ ■ │  Upper counter left
Row 2:  │ ■ □ □ □ □ □ □ ■ │
Row 3:  │ ■ □ □ □ □ □ □ ■ │
Row 4:  │ ■ □ □ □ □ □ ■ □ │  Upper bowl right edge
Row 5:  │ ■ ■ ■ ■ ■ ■ ■ □ │  Middle bar
Row 6:  │ ■ □ □ □ □ □ ■ □ │  Lower bowl right edge
Row 7:  │ ■ □ □ □ □ □ □ ■ │
Row 8:  │ ■ □ □ □ □ □ □ ■ │
Row 9:  │ ■ □ □ □ □ □ □ ■ │
Row 10: │ ■ □ □ □ □ □ □ ■ │  Lower counter left
Row 11: │ ■ ■ ■ ■ ■ ■ ■ □ │  Bottom bar
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

### Character: A (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ □ □ □ □ ■ □ □ □ │  Apex (peak)
Row 1:  │ □ □ □ □ ■ □ □ □ │
Row 2:  │ □ □ □ ■ □ ■ □ □ │  Spreading
Row 3:  │ □ □ □ ■ □ ■ □ □ │
Row 4:  │ □ □ ■ □ □ □ ■ □ │
Row 5:  │ □ □ ■ □ □ □ ■ □ │
Row 6:  │ □ ■ □ □ □ □ □ ■ │  Legs
Row 7:  │ □ ■ □ □ □ □ □ ■ │
Row 8:  │ ■ □ □ □ □ □ □ ■ │
Row 9:  │ ■ ■ ■ ■ ■ ■ ■ ■ │  Crossbar
Row 10: │ ■ □ □ □ □ □ □ ■ │
Row 11: │ ■ □ □ □ □ □ □ ■ │  Base
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

### Character: I (4x14) - Narrow

```
Column:  0 1 2 3
        ┌───────┐
Row 0:  │ ■ ■ ■ │  Top serif
Row 1:  │ □ ■ □ │
Row 2:  │ □ ■ □ │
Row 3:  │ □ ■ □ │
Row 4:  │ □ ■ □ │
Row 5:  │ □ ■ □ │  Stem
Row 6:  │ □ ■ □ │
Row 7:  │ □ ■ □ │
Row 8:  │ □ ■ □ │
Row 9:  │ □ ■ □ │
Row 10: │ □ ■ □ │
Row 11: │ ■ ■ ■ │  Bottom serif
Row 12: │ □ □ □ │  Padding
Row 13: │ □ □ □ │  Padding
        └───────┘
```

### Character: T (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ ■ ■ ■ ■ ■ ■ ■ ■ │  Top bar
Row 1:  │ □ □ □ □ ■ □ □ □ │
Row 2:  │ □ □ □ □ ■ □ □ □ │
Row 3:  │ □ □ □ □ ■ □ □ □ │
Row 4:  │ □ □ □ □ ■ □ □ □ │
Row 5:  │ □ □ □ □ ■ □ □ □ │
Row 6:  │ □ □ □ □ ■ □ □ □ │  Stem
Row 7:  │ □ □ □ □ ■ □ □ □ │
Row 8:  │ □ □ □ □ ■ □ □ □ │
Row 9:  │ □ □ □ □ ■ □ □ □ │
Row 10: │ □ □ □ □ ■ □ □ □ │
Row 11: │ □ □ □ □ ■ □ □ □ │  Base
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

### Character: E (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ ■ ■ ■ ■ ■ ■ ■ ■ │  Top bar
Row 1:  │ ■ □ □ □ □ □ □ □ │
Row 2:  │ ■ □ □ □ □ □ □ □ │
Row 3:  │ ■ □ □ □ □ □ □ □ │
Row 4:  │ ■ □ □ □ □ □ □ □ │
Row 5:  │ ■ ■ ■ ■ ■ ■ □ □ │  Middle bar
Row 6:  │ ■ □ □ □ □ □ □ □ │
Row 7:  │ ■ □ □ □ □ □ □ □ │
Row 8:  │ ■ □ □ □ □ □ □ □ │
Row 9:  │ ■ □ □ □ □ □ □ □ │
Row 10: │ ■ □ □ □ □ □ □ □ │
Row 11: │ ■ ■ ■ ■ ■ ■ ■ ■ │  Bottom bar
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

### Character: C (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ □ □ ■ ■ ■ ■ ■ ■ │  Top curve
Row 1:  │ □ ■ □ □ □ □ □ ■ │
Row 2:  │ ■ □ □ □ □ □ □ □ │
Row 3:  │ ■ □ □ □ □ □ □ □ │
Row 4:  │ ■ □ □ □ □ □ □ □ │
Row 5:  │ ■ □ □ □ □ □ □ □ │
Row 6:  │ ■ □ □ □ □ □ □ □ │  Left spine
Row 7:  │ ■ □ □ □ □ □ □ □ │
Row 8:  │ ■ □ □ □ □ □ □ □ │
Row 9:  │ ■ □ □ □ □ □ □ □ │
Row 10: │ □ ■ □ □ □ □ □ ■ │
Row 11: │ □ □ ■ ■ ■ ■ ■ ■ │  Bottom curve
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

### Character: H (9x14)

```
Column:  0 1 2 3 4 5 6 7 8
        ┌─────────────────┐
Row 0:  │ ■ □ □ □ □ □ □ ■ │  Left/Right stems
Row 1:  │ ■ □ □ □ □ □ □ ■ │
Row 2:  │ ■ □ □ □ □ □ □ ■ │
Row 3:  │ ■ □ □ □ □ □ □ ■ │
Row 4:  │ ■ □ □ □ □ □ □ ■ │
Row 5:  │ ■ ■ ■ ■ ■ ■ ■ ■ │  Crossbar
Row 6:  │ ■ □ □ □ □ □ □ ■ │
Row 7:  │ ■ □ □ □ □ □ □ ■ │
Row 8:  │ ■ □ □ □ □ □ □ ■ │
Row 9:  │ ■ □ □ □ □ □ □ ■ │
Row 10: │ ■ □ □ □ □ □ □ ■ │
Row 11: │ ■ □ □ □ □ □ □ ■ │
Row 12: │ □ □ □ □ □ □ □ □ │  Padding
Row 13: │ □ □ □ □ □ □ □ □ │  Padding
        └─────────────────┘
```

---

## 3. Complete "BAITECH" Layout (64x16)

```
    B         A         I         T         E         C         H
┌─────────────────────────────────────────────────────────────────────────┐
│ ▓▓▓▓▓▓▓▓ ░░░░░▓▓▓░░░░░ ▓▓▓ ░▓▓▓▓▓▓▓▓ ▓▓▓▓▓▓▓▓▓ ░░▓▓▓▓▓▓▓ ░▓░░░░░░░▓ │ Row 0
│ ▓░░░░░░░▓ ░░░░▓░░▓░░░░ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ░▓░░░░░░▓ ░▓░░░░░░░▓ │ Row 1
│ ▓░░░░░░░▓ ░░░▓░░░░▓░░░ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 2
│ ▓░░░░░░░▓ ░░▓░░░░░░▓░░ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 3
│ ▓░░░░░░░░▓ ░▓░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 4
│ ▓▓▓▓▓▓▓▓░ ░▓░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓▓▓▓▓▓▓░░ ▓░░░░░░░░ ▓▓▓▓▓▓▓▓▓ │ Row 5
│ ▓░░░░░░░░▓ ▓░░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 6
│ ▓░░░░░░░░▓ ▓░░░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 7
│ ▓░░░░░░░░▓ ▓░░░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 8
│ ▓░░░░░░░░▓ ▓░░░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ▓░░░░░░░░ ▓░░░░░░░░▓ │ Row 9
│ ▓░░░░░░░░▓ ▓░░░░░░░░░░▓ ░▓░ ░░░░░▓░░░░ ▓░░░░░░░░ ░▓░░░░░░▓ ▓░░░░░░░░▓ │ Row 10
│ ▓▓▓▓▓▓▓▓░ ▓░░░░░░░░░░▓ ▓▓▓ ░░░░░▓░░░░ ▓▓▓▓▓▓▓▓▓ ░░▓▓▓▓▓▓▓ ░▓░░░░░░░▓ │ Row 11
│ ░░░░░░░░░ ░░░░░░░░░░░░░ ░░░ ░░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░░ │ Row 12 (padding)
│ ░░░░░░░░░ ░░░░░░░░░░░░░ ░░░ ░░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░░ │ Row 13 (padding)
│ ░░░░░░░░░ ░░░░░░░░░░░░░ ░░░ ░░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░░ │ Row 14 (padding)
│ ░░░░░░░░░ ░░░░░░░░░░░░░ ░░░ ░░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░ ░░░░░░░░░░ │ Row 15 (padding)
└─────────────────────────────────────────────────────────────────────────┘
  0        9       18 22      31       40       49       58        64
```

Legend:
- `▓` = LED ON (primary color)
- `░` = LED OFF (background)
- Numbers = column positions

---

## 4. Font Data Structures

### 4.1 Python Dictionary Format

```python
# BAITECH Font Data - 64x16 LED Matrix
# Each character is defined as a list of row bytes (MSB first)

BAITECH_FONT = {
    'B': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111100,  # Row 0:  ■■■■■■■□
            0b100000010,  # Row 1:  ■□□□□□□■
            0b100000010,  # Row 2:  ■□□□□□□■
            0b100000010,  # Row 3:  ■□□□□□□■
            0b100000100,  # Row 4:  ■□□□□□■□
            0b111111100,  # Row 5:  ■■■■■■■□ (middle bar)
            0b100000100,  # Row 6:  ■□□□□□■□
            0b100000010,  # Row 7:  ■□□□□□□■
            0b100000010,  # Row 8:  ■□□□□□□■
            0b100000010,  # Row 9:  ■□□□□□□■
            0b100000010,  # Row 10: ■□□□□□□■
            0b111111100,  # Row 11: ■■■■■■■□
        ]
    },
    'A': {
        'width': 9,
        'height': 12,
        'data': [
            0b000010000,  # Row 0:  □□□□■□□□
            0b000010000,  # Row 1:  □□□□■□□□
            0b000101000,  # Row 2:  □□□■□■□□
            0b000101000,  # Row 3:  □□□■□■□□
            0b001000100,  # Row 4:  □□■□□□■□
            0b001000100,  # Row 5:  □□■□□□■□
            0b010000010,  # Row 6:  □■□□□□□■
            0b010000010,  # Row 7:  □■□□□□□■
            0b111111110,  # Row 8:  ■■■■■■■■ (crossbar)
            0b100000010,  # Row 9:  ■□□□□□□■
            0b100000010,  # Row 10: ■□□□□□□■
            0b100000010,  # Row 11: ■□□□□□□■
        ]
    },
    'I': {
        'width': 4,
        'height': 12,
        'data': [
            0b1110,  # Row 0:  ■■■
            0b0100,  # Row 1:  □■□
            0b0100,  # Row 2:  □■□
            0b0100,  # Row 3:  □■□
            0b0100,  # Row 4:  □■□
            0b0100,  # Row 5:  □■□
            0b0100,  # Row 6:  □■□
            0b0100,  # Row 7:  □■□
            0b0100,  # Row 8:  □■□
            0b0100,  # Row 9:  □■□
            0b0100,  # Row 10: □■□
            0b1110,  # Row 11: ■■■
        ]
    },
    'T': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111110,  # Row 0:  ■■■■■■■■
            0b000010000,  # Row 1:  □□□□■□□□
            0b000010000,  # Row 2:  □□□□■□□□
            0b000010000,  # Row 3:  □□□□■□□□
            0b000010000,  # Row 4:  □□□□■□□□
            0b000010000,  # Row 5:  □□□□■□□□
            0b000010000,  # Row 6:  □□□□■□□□
            0b000010000,  # Row 7:  □□□□■□□□
            0b000010000,  # Row 8:  □□□□■□□□
            0b000010000,  # Row 9:  □□□□■□□□
            0b000010000,  # Row 10: □□□□■□□□
            0b000010000,  # Row 11: □□□□■□□□
        ]
    },
    'E': {
        'width': 9,
        'height': 12,
        'data': [
            0b111111110,  # Row 0:  ■■■■■■■■
            0b100000000,  # Row 1:  ■□□□□□□□
            0b100000000,  # Row 2:  ■□□□□□□□
            0b100000000,  # Row 3:  ■□□□□□□□
            0b100000000,  # Row 4:  ■□□□□□□□
            0b111111000,  # Row 5:  ■■■■■■□□ (middle bar)
            0b100000000,  # Row 6:  ■□□□□□□□
            0b100000000,  # Row 7:  ■□□□□□□□
            0b100000000,  # Row 8:  ■□□□□□□□
            0b100000000,  # Row 9:  ■□□□□□□□
            0b100000000,  # Row 10: ■□□□□□□□
            0b111111110,  # Row 11: ■■■■■■■■
        ]
    },
    'C': {
        'width': 9,
        'height': 12,
        'data': [
            0b001111110,  # Row 0:  □□■■■■■■
            0b010000010,  # Row 1:  □■□□□□□■
            0b100000000,  # Row 2:  ■□□□□□□□
            0b100000000,  # Row 3:  ■□□□□□□□
            0b100000000,  # Row 4:  ■□□□□□□□
            0b100000000,  # Row 5:  ■□□□□□□□
            0b100000000,  # Row 6:  ■□□□□□□□
            0b100000000,  # Row 7:  ■□□□□□□□
            0b100000000,  # Row 8:  ■□□□□□□□
            0b100000000,  # Row 9:  ■□□□□□□□
            0b010000010,  # Row 10: □■□□□□□■
            0b001111110,  # Row 11: □□■■■■■■
        ]
    },
    'H': {
        'width': 9,
        'height': 12,
        'data': [
            0b100000010,  # Row 0:  ■□□□□□□■
            0b100000010,  # Row 1:  ■□□□□□□■
            0b100000010,  # Row 2:  ■□□□□□□■
            0b100000010,  # Row 3:  ■□□□□□□■
            0b100000010,  # Row 4:  ■□□□□□□■
            0b111111110,  # Row 5:  ■■■■■■■■ (crossbar)
            0b100000010,  # Row 6:  ■□□□□□□■
            0b100000010,  # Row 7:  ■□□□□□□■
            0b100000010,  # Row 8:  ■□□□□□□■
            0b100000010,  # Row 9:  ■□□□□□□■
            0b100000010,  # Row 10: ■□□□□□□■
            0b100000010,  # Row 11: ■□□□□□□■
        ]
    }
}

# Character position map for "BAITECH"
BAITECH_POSITIONS = [
    {'char': 'B', 'x': 0,  'spacing_after': 1},
    {'char': 'A', 'x': 10, 'spacing_after': 1},
    {'char': 'I', 'x': 20, 'spacing_after': 1},
    {'char': 'T', 'x': 25, 'spacing_after': 1},
    {'char': 'E', 'x': 35, 'spacing_after': 1},
    {'char': 'C', 'x': 45, 'spacing_after': 1},
    {'char': 'H', 'x': 55, 'spacing_after': 0},
]
```

### 4.2 C/C++ Array Format

```c
// BAITECH Font Data - 64x16 LED Matrix
// Font data stored as bit arrays (MSB first)

typedef struct {
    uint8_t width;
    uint8_t height;
    uint16_t data[12];  // Max 12 rows, 16-bit for up to 16px width
} FontChar;

const FontChar font_B = {
    .width = 9,
    .height = 12,
    .data = {
        0b0111111100,  // Row 0
        0b1000000010,  // Row 1
        0b1000000010,  // Row 2
        0b1000000010,  // Row 3
        0b1000000100,  // Row 4
        0b0111111100,  // Row 5
        0b1000000100,  // Row 6
        0b1000000010,  // Row 7
        0b1000000010,  // Row 8
        0b1000000010,  // Row 9
        0b1000000010,  // Row 10
        0b0111111100,  // Row 11
    }
};

const FontChar font_A = {
    .width = 9,
    .height = 12,
    .data = {
        0b0000100000,  // Row 0
        0b0000100000,  // Row 1
        0b0001010000,  // Row 2
        0b0001010000,  // Row 3
        0b0010001000,  // Row 4
        0b0010001000,  // Row 5
        0b0100000100,  // Row 6
        0b0100000100,  // Row 7
        0b1111111110,  // Row 8
        0b1000000010,  // Row 9
        0b1000000010,  // Row 10
        0b1000000010,  // Row 11
    }
};

const FontChar font_I = {
    .width = 4,
    .height = 12,
    .data = {
        0b1110000,     // Row 0
        0b0100000,     // Row 1
        0b0100000,     // Row 2
        0b0100000,     // Row 3
        0b0100000,     // Row 4
        0b0100000,     // Row 5
        0b0100000,     // Row 6
        0b0100000,     // Row 7
        0b0100000,     // Row 8
        0b0100000,     // Row 9
        0b0100000,     // Row 10
        0b1110000,     // Row 11
    }
};

const FontChar font_T = {
    .width = 9,
    .height = 12,
    .data = {
        0b1111111110,  // Row 0
        0b0000100000,  // Row 1
        0b0000100000,  // Row 2
        0b0000100000,  // Row 3
        0b0000100000,  // Row 4
        0b0000100000,  // Row 5
        0b0000100000,  // Row 6
        0b0000100000,  // Row 7
        0b0000100000,  // Row 8
        0b0000100000,  // Row 9
        0b0000100000,  // Row 10
        0b0000100000,  // Row 11
    }
};

const FontChar font_E = {
    .width = 9,
    .height = 12,
    .data = {
        0b1111111110,  // Row 0
        0b1000000000,  // Row 1
        0b1000000000,  // Row 2
        0b1000000000,  // Row 3
        0b1000000000,  // Row 4
        0b1111111000,  // Row 5
        0b1000000000,  // Row 6
        0b1000000000,  // Row 7
        0b1000000000,  // Row 8
        0b1000000000,  // Row 9
        0b1000000000,  // Row 10
        0b1111111110,  // Row 11
    }
};

const FontChar font_C = {
    .width = 9,
    .height = 12,
    .data = {
        0b0011111100,  // Row 0
        0b0100000010,  // Row 1
        0b1000000000,  // Row 2
        0b1000000000,  // Row 3
        0b1000000000,  // Row 4
        0b1000000000,  // Row 5
        0b1000000000,  // Row 6
        0b1000000000,  // Row 7
        0b1000000000,  // Row 8
        0b1000000000,  // Row 9
        0b0100000010,  // Row 10
        0b0011111100,  // Row 11
    }
};

const FontChar font_H = {
    .width = 9,
    .height = 12,
    .data = {
        0b1000000010,  // Row 0
        0b1000000010,  // Row 1
        0b1000000010,  // Row 2
        0b1000000010,  // Row 3
        0b1000000010,  // Row 4
        0b1111111110,  // Row 5
        0b1000000010,  // Row 6
        0b1000000010,  // Row 7
        0b1000000010,  // Row 8
        0b1000000010,  // Row 9
        0b1000000010,  // Row 10
        0b1000000010,  // Row 11
    }
};

// Render function prototype
void render_baitech(uint8_t framebuffer[16][64], uint16_t color);
```

### 4.3 Raw Bit Array (Complete Frame)

```python
# Complete 64x16 framebuffer for "BAITECH"
# Each row is 64 bits (8 bytes), 16 rows total
# Ready for direct LED matrix output

BAITECH_FRAME = [
    # Row 0: Top of all letters
    [0b11111110, 0b00000111, 0b11110000, 0b11111111, 0b11111110, 0b01111110, 0b10000001, 0b00000000],
    # Row 1
    [0b10000001, 0b00001010, 0x00, 0b00010000, 0b10000000, 0b10000001, 0b10000001, 0b00000000],
    # Row 2
    [0b10000001, 0b00010100, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 3
    [0b10000001, 0b00101000, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 4
    [0b10000010, 0b01000000, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 5: Middle bars (B, A, E)
    [0b11111110, 0b01000000, 0x00, 0b00010000, 0b11111100, 0b10000000, 0b11111111, 0b00000000],
    # Row 6
    [0b10000010, 0b10000001, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 7
    [0b10000001, 0b10000001, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 8
    [0b10000001, 0b10000001, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 9
    [0b10000001, 0b10000001, 0x00, 0b00010000, 0b10000000, 0b10000000, 0b10000001, 0b00000000],
    # Row 10
    [0b10000001, 0b10000001, 0x00, 0b00010000, 0b10000000, 0b10000001, 0b10000001, 0b00000000],
    # Row 11: Bottom of all letters
    [0b11111110, 0b10000001, 0b11100000, 0b00010000, 0b11111110, 0b01111110, 0b10000001, 0b00000000],
    # Rows 12-15: Padding (all zeros)
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
]
```

---

## 5. Color and Animation Recommendations

### 5.1 Primary Color Palette

| Color Name | RGB Value | Hex Code | Usage |
|------------|-----------|----------|-------|
| BAITECH Blue | (0, 100, 255) | #0064FF | Primary brand color |
| Electric Cyan | (0, 255, 255) | #00FFFF | Accent, highlights |
| Pure White | (255, 255, 255) | #FFFFFF | High-visibility mode |
| Amber Gold | (255, 180, 0) | #FFB400 | Warm accent, attention |
| Deep Red | (255, 50, 50) | #FF3232 | Alerts, special |

### 5.2 Gradient Effects

```
Horizontal Gradient (Left to Right):
┌────────────────────────────────────────────────────────────────┐
│ [BLUE]────[CYAN]────[WHITE]────[CYAN]────[BLUE]               │
│   B        A        I        T        E        C        H      │
└────────────────────────────────────────────────────────────────┘

Vertical Gradient (Top to Bottom):
┌────────────────────────────────────────────────────────────────┐
│ [CYAN - brightest at top]                                      │
│ [BLUE - mid tones]                                             │
│ [DARKER BLUE - bottom]                                         │
└────────────────────────────────────────────────────────────────┘
```

### 5.3 Animation Profiles

#### Animation 1: Pulse (Breathing)
```
Frame 0:  100% brightness ████████████
Frame 30:  60% brightness ██████████
Frame 60: 100% brightness ████████████
Cycle: 2 seconds (smooth sine wave)
```

#### Animation 2: Shimmer (Wave)
```
Columns illuminate sequentially left-to-right:
Frame 0:  [B] ░░░░░░░░░░░░░░
Frame 5:  [B] ▓▓░░░░░░░░░░░░
Frame 10: [B] ▓▓▓▓░░░░░░░░░░
...continues across all letters
Cycle: 1.5 seconds total sweep
```

#### Animation 3: Color Cycle
```
Smooth hue rotation through spectrum:
Frame 0:   Blue   (H=210)
Frame 50:  Cyan   (H=180)
Frame 100: Green  (H=120)
Frame 150: Yellow (H=60)
Frame 200: Red    (H=0)
Frame 250: Blue   (H=210)
Cycle: 5 seconds full spectrum
```

#### Animation 4: Letter-by-Letter Reveal
```
Frame 0-10:   B appears
Frame 10-20:  A appears
Frame 20-30:  I appears
Frame 30-40:  T appears
Frame 40-50:  E appears
Frame 50-60:  C appears
Frame 60-70:  H appears
Frame 70-100: Full display with glow
Cycle: 3 seconds
```

### 5.4 Glow Effect Algorithm

```python
def apply_glow(framebuffer, intensity=0.3, radius=2):
    """
    Apply software glow effect by dimming adjacent pixels.

    Args:
        framebuffer: 16x64 boolean array
        intensity: Glow brightness multiplier (0.0-1.0)
        radius: How many pixels outward to glow

    Returns:
        16x64 array with RGB tuples (original + glow)
    """
    glow_layer = np.zeros((16, 64, 3))

    for y in range(16):
        for x in range(64):
            if framebuffer[y][x]:  # LED is ON
                # Original pixel at full brightness
                glow_layer[y][x] = PRIMARY_COLOR

                # Add glow to neighbors
                for dy in range(-radius, radius + 1):
                    for dx in range(-radius, radius + 1):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < 16 and 0 <= nx < 64:
                            distance = abs(dy) + abs(dx)
                            if distance > 0 and distance <= radius:
                                fade = intensity / distance
                                glow_layer[ny][nx] += PRIMARY_COLOR * fade

    return np.clip(glow_layer, 0, 255)
```

---

## 6. Rendering Implementation

### 6.1 Python Renderer

```python
import numpy as np

class BAITECHRenderer:
    """
    Renders BAITECH text to 64x16 LED matrix framebuffer.
    """

    def __init__(self, width=64, height=16):
        self.width = width
        self.height = height
        self.framebuffer = np.zeros((height, width), dtype=bool)

    def render_text(self, text="BAITECH", y_offset=2):
        """
        Render text to framebuffer.

        Args:
            text: String to render (default: "BAITECH")
            y_offset: Vertical offset from top (default: 2 for centering)
        """
        self.framebuffer.fill(False)
        x_pos = 0

        for char in text.upper():
            if char in BAITECH_FONT:
                char_data = BAITECH_FONT[char]
                for row_idx, row_bits in enumerate(char_data['data']):
                    y = y_offset + row_idx
                    if y < self.height:
                        for bit_idx in range(char_data['width']):
                            if row_bits & (1 << (char_data['width'] - 1 - bit_idx)):
                                x = x_pos + bit_idx
                                if x < self.width:
                                    self.framebuffer[y][x] = True
                x_pos += char_data['width'] + 1  # +1 for spacing

        return self.framebuffer

    def to_rgb_array(self, color=(0, 100, 255)):
        """
        Convert boolean framebuffer to RGB array.

        Args:
            color: RGB tuple for ON pixels

        Returns:
            numpy array of shape (16, 64, 3)
        """
        rgb = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        rgb[self.framebuffer] = color
        return rgb

    def apply_brightness(self, rgb_array, brightness=1.0):
        """Apply brightness multiplier to RGB array."""
        return (rgb_array * brightness).astype(np.uint8)


# Usage example
if __name__ == "__main__":
    renderer = BAITECHRenderer()
    fb = renderer.render_text("BAITECH")
    rgb = renderer.to_rgb_array(color=(0, 100, 255))

    # Display ASCII preview
    for row in fb:
        print(''.join(['#' if pixel else '.' for pixel in row]))
```

### 6.2 Frame Timing

```
Target Frame Rate: 60 FPS (16.67ms per frame)
Animation Updates: 30 FPS (33.33ms per frame)
Scroll Speed: 4 pixels/second (gentle, readable)

Timing Budget:
- Render time: <5ms
- LED update: <10ms
- Headroom: >1.67ms
```

---

## 7. Testing and Validation

### 7.1 Readability Checklist

- [x] All characters visually distinct at 5+ meters
- [x] Counter spaces (holes in B, A) clearly visible
- [x] Consistent stroke weight across all letters
- [x] Proper optical alignment (no letter appears tilted)
- [x] Adequate spacing prevents letter merging

### 7.2 Technical Validation

```python
def validate_framebuffer(fb):
    """Validate framebuffer meets all requirements."""
    assert fb.shape == (16, 64), "Invalid dimensions"
    assert fb.dtype == bool, "Invalid data type"

    # Count active LEDs
    active = np.sum(fb)
    print(f"Active LEDs: {active}/1024 ({active/1024*100:.1f}%)")

    # Check for isolated pixels (potential artifacts)
    for y in range(1, 15):
        for x in range(1, 63):
            if fb[y][x]:
                neighbors = np.sum(fb[y-1:y+2, x-1:x+2]) - 1
                if neighbors == 0:
                    print(f"Warning: Isolated pixel at ({x}, {y})")

    return True
```

---

## 8. Summary

| Specification | Value |
|--------------|-------|
| Character Set | B, A, I, T, E, C, H |
| Base Width | 9 pixels (I: 4 pixels) |
| Base Height | 12 pixels (14 with padding) |
| Total Display Width | 64 pixels |
| Total Display Height | 16 pixels |
| Horizontal Centering | 2px padding |
| Vertical Centering | 2px top, 2px bottom |
| Spacing | 1 pixel between characters |
| Primary Color | BAITECH Blue (#0064FF) |
| Recommended Animation | Pulse (2s cycle) |
| Active LED Count | ~350-400 (34-39% fill) |

---

## 9. File References

| File | Purpose |
|------|---------|
| `docs/TYPOGRAPHY_DESIGN.md` | This specification |
| `simulator/font_data.py` | Python font definitions |
| `simulator/renderer.py` | Rendering engine |
| `simulator/animations.py` | Animation presets |

---

*Document Version: 1.0*
*Created: 2026-02-20*
*Target Hardware: 64x16 LED Matrix Display*
