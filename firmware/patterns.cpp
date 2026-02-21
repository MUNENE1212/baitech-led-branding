/**
 * @file patterns.cpp
 * @brief Pattern implementations for Baitech LED Branding System
 *
 * Implements six animation patterns per POLISH_DESIGN.md:
 * 1. VerticalScrollPattern - Services scroll UP, one at a time (30% brightness)
 * 2. ServicesPattern - Comma-separated continuous scroll, no gaps (45% brightness)
 * 3. PromoPattern - 1px margins, sliding website (65% brightness)
 * 4. ServiceShowcasePattern - Rotating service highlights (50% brightness)
 * 5. LogoPattern - Letter-by-letter reveal with .co.ke (25% brightness)
 * 6. ConfettiPattern - One-time slow THANK YOU (55% brightness)
 *
 * All patterns use millis()-based timing - NO delay() calls.
 * Version 2.0 - Polish Update
 */

#include "patterns.h"

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

uint8_t percentToBrightness(uint8_t percent) {
    return (percent * BRIGHTNESS_MAX) / 100;
}

void drawLine(uint8_t x0, uint8_t y0, uint8_t x1, uint8_t y1, CRGB color) {
    int dx = abs(x1 - x0);
    int dy = abs(y1 - y0);
    int sx = x0 < x1 ? 1 : -1;
    int sy = y0 < y1 ? 1 : -1;
    int err = dx - dy;

    while (true) {
        if (x0 < PANEL_WIDTH && y0 < PANEL_HEIGHT) {
            uint16_t idx = XY(x0, y0);
            if (idx < NUM_LEDS) {
                leds[idx] = color;
            }
        }

        if (x0 == x1 && y0 == y1) break;

        int e2 = 2 * err;
        if (e2 > -dy) {
            err -= dy;
            x0 += sx;
        }
        if (e2 < dx) {
            err += dx;
            y0 += sy;
        }
    }
}

void drawRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color) {
    for (uint8_t i = 0; i < w; i++) {
        uint16_t idx1 = XY(x + i, y);
        uint16_t idx2 = XY(x + i, y + h - 1);
        if (idx1 < NUM_LEDS) leds[idx1] = color;
        if (idx2 < NUM_LEDS) leds[idx2] = color;
    }
    for (uint8_t i = 0; i < h; i++) {
        uint16_t idx1 = XY(x, y + i);
        uint16_t idx2 = XY(x + w - 1, y + i);
        if (idx1 < NUM_LEDS) leds[idx1] = color;
        if (idx2 < NUM_LEDS) leds[idx2] = color;
    }
}

void fillRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color) {
    for (uint8_t dy = 0; dy < h; dy++) {
        for (uint8_t dx = 0; dx < w; dx++) {
            uint8_t px = x + dx;
            uint8_t py = y + dy;
            if (px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                uint16_t idx = XY(px, py);
                if (idx < NUM_LEDS) {
                    leds[idx] = color;
                }
            }
        }
    }
}

// ============================================================================
// BASE PATTERN CLASS IMPLEMENTATION
// ============================================================================

Pattern::Pattern(const char* n, uint8_t bright, uint16_t interval)
    : name(n), frameInterval(interval), initialized(false) {
    targetBrightness = (bright * BRIGHTNESS_MAX) / 100;
    if (targetBrightness > BRIGHTNESS_MAX) {
        targetBrightness = BRIGHTNESS_MAX;
    }
}

Pattern::~Pattern() {}

// ============================================================================
// VERTICAL SCROLL PATTERN - Services Scroll Up One at a Time (Pattern 1)
// ============================================================================

VerticalScrollPattern::VerticalScrollPattern()
    : Pattern("VerticalScroll", percentToBrightness(BRIGHTNESS_IDLE_PERCENT), FRAME_INTERVAL_SLOW) {
    scrollY = PANEL_HEIGHT;
    currentService = 0;
    lastUpdateTime = 0;
}

void VerticalScrollPattern::init() {
    scrollY = PANEL_HEIGHT;
    currentService = 0;
    lastUpdateTime = millis();
    initialized = true;
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);
}

void VerticalScrollPattern::update() {
    uint32_t now = millis();
    float deltaTime = (now - lastUpdateTime) / 1000.0;
    lastUpdateTime = now;

    // Scroll up at 15 pixels per second
    scrollY -= 15.0 * deltaTime;

    // Reset when all services scrolled
    if (scrollY < -TOTAL_SCROLL_HEIGHT) {
        scrollY = PANEL_HEIGHT;
    }

    // Clear and render
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);
    renderServices();
}

void VerticalScrollPattern::renderServices() {
    // Draw frame border
    drawRect(2, 2, PANEL_WIDTH - 4, PANEL_HEIGHT - 4, NEON_CYAN);

    // Calculate positions for each service
    int16_t serviceY = (int16_t)scrollY;

    for (uint8_t i = 0; i < SERVICE_COUNT; i++) {
        // Only draw if potentially visible
        if (serviceY > -SERVICE_HEIGHT && serviceY < PANEL_HEIGHT + SERVICE_HEIGHT) {
            drawServiceText(i, serviceY);
        }
        // Move to next service position
        serviceY += SERVICE_HEIGHT + GAP_HEIGHT;
    }
}

void VerticalScrollPattern::drawServiceText(uint8_t serviceIndex, int16_t y) {
    if (serviceIndex >= SERVICE_COUNT) return;

    const ServiceData& service = SERVICES_DATA[serviceIndex];
    CRGB color = service.color;

    // Scale to 30% brightness
    color.r = (color.r * 30) / 100;
    color.g = (color.g * 30) / 100;
    color.b = (color.b * 30) / 100;

    // Special shimmer for LED BRANDING
    if (service.isSpecial) {
        uint8_t shimmer = beatsin8(30, 150, 255);
        color.r = (COLOR_LED_BRAND.r * 30 * shimmer) / 25500;
        color.g = (COLOR_LED_BRAND.g * 30 * shimmer) / 25500;
        color.b = (COLOR_LED_BRAND.b * 30 * shimmer) / 25500;
    }

    // Center the text
    int16_t width = getServiceWidth(serviceIndex);
    int16_t startX = (PANEL_WIDTH - width) / 2;

    // Draw the text centered
    const char* text = service.name;
    int16_t currentX = startX;
    for (uint8_t i = 0; text[i] != '\0'; i++) {
        drawCharAt(text[i], currentX, y, color);
        currentX += 6;  // 5px char + 1px spacing
    }
}

int16_t VerticalScrollPattern::getServiceWidth(uint8_t serviceIndex) {
    if (serviceIndex >= SERVICE_COUNT) return 0;
    return strlen(SERVICES_DATA[serviceIndex].name) * 6;
}

void VerticalScrollPattern::drawCharAt(char c, int16_t x, uint8_t y, CRGB color) {
    // 5x6 font definition
    static const uint8_t font[][6] = {
        {0x0E, 0x11, 0x1F, 0x11, 0x11}, // A
        {0x1E, 0x11, 0x1E, 0x11, 0x1E}, // B
        {0x0F, 0x10, 0x10, 0x10, 0x0F}, // C
        {0x1E, 0x11, 0x11, 0x11, 0x1E}, // D
        {0x1F, 0x10, 0x1E, 0x10, 0x1F}, // E
        {0x1F, 0x10, 0x1E, 0x10, 0x10}, // F
        {0x0F, 0x10, 0x17, 0x11, 0x0F}, // G
        {0x11, 0x11, 0x1F, 0x11, 0x11}, // H
        {0x0E, 0x04, 0x04, 0x04, 0x0E}, // I
        {0x07, 0x01, 0x01, 0x11, 0x0E}, // J
        {0x11, 0x12, 0x1C, 0x12, 0x11}, // K
        {0x10, 0x10, 0x10, 0x10, 0x1F}, // L
        {0x11, 0x1B, 0x15, 0x11, 0x11}, // M
        {0x11, 0x19, 0x15, 0x13, 0x11}, // N
        {0x0E, 0x11, 0x11, 0x11, 0x0E}, // O
        {0x1E, 0x11, 0x1E, 0x10, 0x10}, // P
        {0x0E, 0x11, 0x15, 0x12, 0x0D}, // Q
        {0x1E, 0x11, 0x1E, 0x14, 0x12}, // R
        {0x0F, 0x10, 0x0E, 0x01, 0x1E}, // S
        {0x1F, 0x04, 0x04, 0x04, 0x04}, // T
        {0x11, 0x11, 0x11, 0x11, 0x0E}, // U
        {0x11, 0x11, 0x0A, 0x0A, 0x04}, // V
        {0x11, 0x11, 0x15, 0x1B, 0x11}, // W
        {0x11, 0x0A, 0x04, 0x0A, 0x11}, // X
        {0x11, 0x0A, 0x04, 0x04, 0x04}, // Y
        {0x1F, 0x01, 0x02, 0x04, 0x1F}, // Z
    };

    const uint8_t* charData = nullptr;
    if (c >= 'A' && c <= 'Z') {
        charData = font[c - 'A'];
    } else if (c == ' ') {
        return;
    }

    if (charData == nullptr) return;

    for (uint8_t row = 0; row < 5; row++) {
        uint8_t rowData = charData[row];
        for (uint8_t col = 0; col < 5; col++) {
            if (rowData & (1 << (4 - col))) {
                int16_t px = x + col;
                uint8_t py = y + row + 5;  // Offset for vertical centering
                if (px >= 0 && px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                    uint16_t idx = XY(px, py);
                    if (idx < NUM_LEDS) {
                        leds[idx] = color;
                    }
                }
            }
        }
    }
}

// ============================================================================
// SERVICES PATTERN - Comma-Separated Continuous Scroll (Pattern 2)
// ============================================================================

ServicesPattern::ServicesPattern()
    : Pattern("Services", percentToBrightness(BRIGHTNESS_SERVICES_PERCENT), FRAME_INTERVAL_DEFAULT) {
    scrollPosition = PANEL_WIDTH;
    lastScrollTime = 0;
    brightnessScale = 0.45;
    scrollSpeed = 1.0;
    totalTextWidth = 0;
}

void ServicesPattern::init() {
    scrollPosition = PANEL_WIDTH;
    lastScrollTime = millis();
    buildFullTextString();
    initialized = true;
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);
}

void ServicesPattern::buildFullTextString() {
    // Build comma-separated string: "CCTV SYSTEMS, TV MOUNTING, PC REPAIR, ..."
    strcpy(fullText, "");
    totalTextWidth = 0;

    for (uint8_t i = 0; i < SERVICE_COUNT; i++) {
        strcat(fullText, SERVICES_DATA[i].name);
        totalTextWidth += strlen(SERVICES_DATA[i].name) * 5;

        if (i < SERVICE_COUNT - 1) {
            strcat(fullText, ", ");
            totalTextWidth += 7;  // comma + space
        }
    }
}

void ServicesPattern::update() {
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);

    // Draw frame
    drawRect(0, 0, PANEL_WIDTH, PANEL_HEIGHT, NEON_CYAN);
    drawRect(1, 1, PANEL_WIDTH - 2, PANEL_HEIGHT - 2, CRGB(0, 30, 60));

    uint32_t now = millis();
    if (now - lastScrollTime >= 33) {
        scrollPosition -= scrollSpeed;
        lastScrollTime = now;

        // Reset when text scrolls off screen
        if (scrollPosition < -totalTextWidth) {
            scrollPosition = PANEL_WIDTH;
        }
    }

    // Draw the text
    drawTextAt((int16_t)scrollPosition, 5);
}

void ServicesPattern::drawTextAt(int16_t x, uint8_t y) {
    int16_t currentX = x;

    for (uint8_t i = 0; fullText[i] != '\0'; i++) {
        if (currentX >= -5 && currentX < PANEL_WIDTH) {
            CRGB color = scaleColor(DIM_WHITE, brightnessScale);
            // Determine if this is part of a service name
            for (uint8_t s = 0; s < SERVICE_COUNT; s++) {
                const char* name = SERVICES_DATA[s].name;
                uint8_t nameLen = strlen(name);
                // Check if current position matches start of this service name
                if (i + nameLen <= strlen(fullText)) {
                    bool match = true;
                    for (uint8_t j = 0; j < nameLen && match; j++) {
                        if (fullText[i + j] != name[j]) match = false;
                    }
                    if (match) {
                        color = scaleColor(SERVICES_DATA[s].color, brightnessScale);
                        break;
                    }
                }
            }
            drawCharAt(fullText[i], currentX, y, color);
        }
        currentX += 5;
    }
}

void ServicesPattern::drawCharAt(char c, int16_t x, uint8_t y, CRGB color) {
    static const uint8_t font[][6] = {
        {0x00, 0x00, 0x00, 0x00, 0x00}, // Space
        {0x0E, 0x11, 0x1F, 0x11, 0x11}, // A
        {0x1E, 0x11, 0x1E, 0x11, 0x1E}, // B
        {0x0F, 0x10, 0x10, 0x10, 0x0F}, // C
        {0x1E, 0x11, 0x11, 0x11, 0x1E}, // D
        {0x1F, 0x10, 0x1E, 0x10, 0x1F}, // E
        {0x1F, 0x10, 0x1E, 0x10, 0x10}, // F
        {0x0F, 0x10, 0x17, 0x11, 0x0F}, // G
        {0x11, 0x11, 0x1F, 0x11, 0x11}, // H
        {0x0E, 0x04, 0x04, 0x04, 0x0E}, // I
        {0x07, 0x01, 0x01, 0x11, 0x0E}, // J
        {0x11, 0x12, 0x1C, 0x12, 0x11}, // K
        {0x10, 0x10, 0x10, 0x10, 0x1F}, // L
        {0x11, 0x1B, 0x15, 0x11, 0x11}, // M
        {0x11, 0x19, 0x15, 0x13, 0x11}, // N
        {0x0E, 0x11, 0x11, 0x11, 0x0E}, // O
        {0x1E, 0x11, 0x1E, 0x10, 0x10}, // P
        {0x0E, 0x11, 0x15, 0x12, 0x0D}, // Q
        {0x1E, 0x11, 0x1E, 0x14, 0x12}, // R
        {0x0F, 0x10, 0x0E, 0x01, 0x1E}, // S
        {0x1F, 0x04, 0x04, 0x04, 0x04}, // T
        {0x11, 0x11, 0x11, 0x11, 0x0E}, // U
        {0x11, 0x11, 0x0A, 0x0A, 0x04}, // V
        {0x11, 0x11, 0x15, 0x1B, 0x11}, // W
        {0x11, 0x0A, 0x04, 0x0A, 0x11}, // X
        {0x11, 0x0A, 0x04, 0x04, 0x04}, // Y
        {0x1F, 0x01, 0x02, 0x04, 0x1F}, // Z
    };

    const uint8_t* charData = nullptr;
    if (c == ' ') {
        return;
    } else if (c == ',') {
        static const uint8_t comma[] = {0x00, 0x00, 0x00, 0x04, 0x08};
        charData = comma;
    } else if (c >= 'A' && c <= 'Z') {
        charData = font[c - 'A' + 1];
    }

    if (charData == nullptr) return;

    for (uint8_t row = 0; row < 5; row++) {
        uint8_t rowData = charData[row];
        for (uint8_t col = 0; col < 5; col++) {
            if (rowData & (1 << (4 - col))) {
                int16_t px = x + col;
                uint8_t py = y + row;
                if (px >= 0 && px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                    uint16_t idx = XY(px, py);
                    if (idx < NUM_LEDS) {
                        leds[idx] = color;
                    }
                }
            }
        }
    }
}

CRGB ServicesPattern::scaleColor(CRGB color, float scale) {
    return CRGB(
        (uint8_t)(color.r * scale),
        (uint8_t)(color.g * scale),
        (uint8_t)(color.b * scale)
    );
}

void ServicesPattern::drawRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color) {
    for (uint8_t i = 0; i < w; i++) {
        uint16_t idx1 = XY(x + i, y);
        uint16_t idx2 = XY(x + i, y + h - 1);
        if (idx1 < NUM_LEDS) leds[idx1] = color;
        if (idx2 < NUM_LEDS) leds[idx2] = color;
    }
    for (uint8_t i = 0; i < h; i++) {
        uint16_t idx1 = XY(x, y + i);
        uint16_t idx2 = XY(x + w - 1, y + i);
        if (idx1 < NUM_LEDS) leds[idx1] = color;
        if (idx2 < NUM_LEDS) leds[idx2] = color;
    }
}

// ============================================================================
// PROMO PATTERN - Flash Deals with 1px Margins + Sliding Website
// ============================================================================

PromoPattern::PromoPattern()
    : Pattern("Promo", percentToBrightness(BRIGHTNESS_PROMO_PERCENT), FRAME_INTERVAL_FAST) {
    step = 0;
    flashState = 0;
    lastFlashTime = 0;
    currentDeal = 0;
    dealHue = 0;
    sparkleDensity = SPARKLE_DENSITY;
    websiteX = PANEL_WIDTH;
    websiteStartTime = 0;
}

void PromoPattern::init() {
    step = 0;
    flashState = 0;
    lastFlashTime = millis();
    currentDeal = 0;
    dealHue = 0;
    websiteX = PANEL_WIDTH;
    websiteStartTime = millis();
    initialized = true;
    fill_solid(leds, NUM_LEDS, BRAND_COLOR_BACKGROUND);
}

void PromoPattern::update() {
    uint32_t now = millis();

    // Flash effect
    if (now - lastFlashTime >= FLASH_DURATION_MS) {
        flashState = !flashState;
        lastFlashTime = now;
    }

    // Clear with slight fade for trail
    if (flashState) {
        fill_solid(leds, NUM_LEDS, BRAND_COLOR_PROMO);
        fadeToBlackBy(leds, NUM_LEDS, 150);
    } else {
        fadeToBlackBy(leds, NUM_LEDS, 30);
    }

    // Draw deal banner with 1px margin
    drawDealBanner();

    // Add sparkles
    addSparkles(sparkleDensity);

    // Draw sliding website
    drawSlidingWebsite();

    // Color cycle
    dealHue = (dealHue + FLASH_COLOR_CYCLE_SPEED) % 255;

    step++;
}

void PromoPattern::drawDealBanner() {
    // Frame border with 1px margin (reduced from 3px)
    CRGB bannerColor = flashState ? BRAND_COLOR_PROMO : BRAND_COLOR_ACCENT;

    fillRect(1, 1, PANEL_WIDTH - 2, PANEL_HEIGHT - 4, CRGB(0, 0, 20));
    drawRect(1, 1, PANEL_WIDTH - 2, PANEL_HEIGHT - 4, bannerColor);

    // Draw rotating promo text (no prices)
    const char* promoTexts[] = {
        "HOT DEAL!",
        "SPECIAL OFFER",
        "GRAND SALE",
        "BEST PRICES",
        "VISIT US"
    };
    uint8_t promoCount = 5;
    uint8_t currentPromo = (step / 100) % promoCount;

    const char* text = promoTexts[currentPromo];
    uint8_t textWidth = strlen(text) * 4;
    uint8_t startX = (PANEL_WIDTH - textWidth) / 2;

    CRGB textColor = flashState ? CRGB::White : BRAND_COLOR_PRIMARY;
    drawDealText(text, startX, 4, textColor);
}

void PromoPattern::drawDealText(const char* text, uint8_t x, uint8_t y, CRGB color) {
    uint8_t currentX = x;
    for (uint8_t i = 0; text[i] != '\0'; i++) {
        if (currentX >= PANEL_WIDTH - 3) break;

        // Simple 3x5 font for promo text
        static const uint8_t promoFont[][5] = {
            {0x00, 0x00, 0x00, 0x00, 0x00}, // Space
            {0x00, 0x00, 0x5F, 0x00, 0x00}, // !
            {0x0E, 0x11, 0x11, 0x11, 0x0E}, // O
            {0x1F, 0x09, 0x09, 0x09, 0x06}, // R
            {0x00, 0x00, 0x1F, 0x00, 0x00}, // T
            {0x1F, 0x01, 0x02, 0x04, 0x1F}, // S
            {0x11, 0x11, 0x11, 0x11, 0x0E}, // U
            {0x04, 0x04, 0x04, 0x00, 0x04}, // !
            {0x1F, 0x10, 0x1E, 0x01, 0x1E}, // S
            {0x0E, 0x11, 0x11, 0x11, 0x0E}, // P
            {0x0E, 0x11, 0x1F, 0x11, 0x11}, // A
            {0x1E, 0x09, 0x09, 0x09, 0x1E}, // D
            {0x1F, 0x10, 0x10, 0x10, 0x10}, // L
            {0x1F, 0x10, 0x1E, 0x10, 0x10}, // F
            {0x1F, 0x10, 0x10, 0x10, 0x10}, // E
            {0x1F, 0x04, 0x04, 0x04, 0x04}, // T
            {0x0E, 0x11, 0x11, 0x11, 0x0E}, // C
            {0x1F, 0x02, 0x04, 0x08, 0x1F}, // N
            {0x11, 0x11, 0x1F, 0x11, 0x11}, // H
            {0x04, 0x04, 0x04, 0x04, 0x04}, // I
            {0x11, 0x0A, 0x04, 0x0A, 0x11}, // V
        };

        uint8_t charIndex = 0;
        switch (text[i]) {
            case ' ': charIndex = 0; break;
            case '!': charIndex = 1; break;
            case 'O': charIndex = 2; break;
            case 'R': charIndex = 3; break;
            case 'T': charIndex = 4; break;
            case 'S': charIndex = 5; break;
            case 'U': charIndex = 6; break;
            case 'A': charIndex = 10; break;
            case 'D': charIndex = 11; break;
            case 'L': charIndex = 12; break;
            case 'F': charIndex = 13; break;
            case 'E': charIndex = 14; break;
            case 'C': charIndex = 16; break;
            case 'N': charIndex = 17; break;
            case 'H': charIndex = 18; break;
            case 'I': charIndex = 19; break;
            case 'V': charIndex = 20; break;
            case 'P': charIndex = 9; break;
            case 'G': charIndex = 6; break;
            case 'B': charIndex = 3; break;
        }

        if (charIndex > 0) {
            for (uint8_t row = 0; row < 5; row++) {
                uint8_t rowData = promoFont[charIndex][row];
                for (uint8_t col = 0; col < 3; col++) {
                    if (rowData & (1 << (4 - col))) {
                        uint8_t px = currentX + col;
                        uint8_t py = y + row;
                        if (px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                            uint16_t idx = XY(px, py);
                            if (idx < NUM_LEDS) {
                                leds[idx] = color;
                            }
                        }
                    }
                }
            }
        }

        currentX += 4;
    }
}

void PromoPattern::drawSlidingWebsite() {
    // Website slides across bottom row
    uint32_t cycleTime = 5000;  // 5 seconds to cross screen
    uint32_t currentTime = millis() - websiteStartTime;
    float progress = (currentTime % cycleTime) / (float)cycleTime;

    // Start at X=64 (off right), end at X=-60 (off left)
    int16_t textX = PANEL_WIDTH - (int16_t)(progress * (PANEL_WIDTH + 60));

    const char* website = "baitech.co.ke";
    CRGB webColor = CRGB(160, 160, 160);  // 80% white

    // Draw tiny text at bottom row
    uint8_t currentX = textX;
    for (uint8_t i = 0; website[i] != '\0'; i++) {
        if (currentX >= 0 && currentX < PANEL_WIDTH) {
            // Simple 3x5 tiny font
            uint8_t px = currentX;
            uint8_t py = PANEL_HEIGHT - 2;
            if (py < PANEL_HEIGHT && px < PANEL_WIDTH) {
                // Draw letter dots
                if (website[i] != '.') {
                    uint16_t idx = XY(px, py);
                    if (idx < NUM_LEDS) {
                        leds[idx] = webColor;
                    }
                }
            }
        }
        currentX += 4;
    }
}

void PromoPattern::addSparkles(uint8_t count) {
    for (uint8_t i = 0; i < count; i++) {
        uint16_t pos = random16(NUM_LEDS);
        uint8_t hue = dealHue + random8(64);
        leds[pos] = CHSV(hue, 255, 255);
    }
}

// ============================================================================
// SERVICE SHOWCASE PATTERN - Rotating Service Highlights (Pattern 4)
// ============================================================================

ServiceShowcasePattern::ServiceShowcasePattern()
    : Pattern("ServiceShowcase", percentToBrightness(BRIGHTNESS_TECHWAVE_PERCENT), FRAME_INTERVAL_DEFAULT) {
    currentService = 0;
    serviceStartTime = 0;
    phase = 0;
    glowIntensity = 0;
    for (uint8_t i = 0; i < 8; i++) {
        particleAngles[i] = i * 32;  // Distribute particles evenly
    }
}

void ServiceShowcasePattern::init() {
    currentService = 0;
    serviceStartTime = millis();
    phase = 0;
    glowIntensity = 0;
    for (uint8_t i = 0; i < 8; i++) {
        particleAngles[i] = i * 32;
    }
    initialized = true;
    fill_solid(leds, NUM_LEDS, BRAND_COLOR_BACKGROUND);
}

void ServiceShowcasePattern::update() {
    // Fade for trail effect
    fadeToBlackBy(leds, NUM_LEDS, 20);

    uint32_t elapsed = millis() - serviceStartTime;

    // Check if time to switch service
    if (elapsed >= SERVICE_DURATION_MS) {
        currentService = (currentService + 1) % SERVICE_COUNT;
        serviceStartTime = millis();
        elapsed = 0;
    }

    // Draw service icon (first letter of service)
    drawServiceIcon();

    // Draw service name
    drawServiceName();

    // Draw website reference
    drawWebsiteReference();

    // Draw orbiting particles
    drawOrbitingParticles();

    phase++;
}

void ServiceShowcasePattern::drawServiceIcon() {
    const ServiceData& service = SERVICES_DATA[currentService];
    CRGB color = service.color;

    // Get first letter of service
    char firstLetter = service.name[0];

    // Draw icon in center (approx 32, 6)
    uint8_t centerX = 32;
    uint8_t centerY = 6;

    // Draw circular border
    for (uint8_t angle = 0; angle < 255; angle += 32) {
        uint8_t x = centerX + (sin8(angle) - 128) * 5 / 128;
        uint8_t y = centerY + (cos8(angle) - 128) * 5 / 128;
        if (x < PANEL_WIDTH && y < PANEL_HEIGHT) {
            uint16_t idx = XY(x, y);
            if (idx < NUM_LEDS) {
                leds[idx] = color;
            }
        }
    }

    // Draw first letter in center (simplified)
    if (centerY > 2 && centerY < PANEL_HEIGHT - 2) {
        uint16_t idx = XY(centerX, centerY);
        if (idx < NUM_LEDS) {
            leds[idx] = color;
        }
    }
}

void ServiceShowcasePattern::drawServiceName() {
    const ServiceData& service = SERVICES_DATA[currentService];
    const char* name = service.name;

    // Draw at bottom (row 12-14)
    uint8_t nameY = 12;
    uint8_t nameWidth = strlen(name) * 4;
    uint8_t startX = (PANEL_WIDTH - nameWidth) / 2;

    CRGB color = CRGB(130, 130, 130);  // White at 50%

    for (uint8_t i = 0; name[i] != '\0'; i++) {
        if (startX + i * 4 < PANEL_WIDTH - 3) {
            // Draw simplified character
            uint8_t px = startX + i * 4;
            if (px < PANEL_WIDTH && nameY < PANEL_HEIGHT) {
                uint16_t idx = XY(px, nameY);
                if (idx < NUM_LEDS) {
                    leds[idx] = color;
                }
            }
        }
    }
}

void ServiceShowcasePattern::drawWebsiteReference() {
    const char* website = "baitech.co.ke";
    uint8_t webWidth = strlen(website) * 3;
    uint8_t startX = (PANEL_WIDTH - webWidth) / 2;
    uint8_t webY = 15;  // Bottom row

    CRGB color = CRGB(0, 110, 110);  // NEON_CYAN at 50%

    // Draw as simple dots
    for (uint8_t i = 0; website[i] != '\0'; i++) {
        uint8_t px = startX + i * 3;
        if (px < PANEL_WIDTH && webY < PANEL_HEIGHT) {
            uint16_t idx = XY(px, webY);
            if (idx < NUM_LEDS && website[i] != '.') {
                leds[idx] = color;
            }
        }
    }
}

void ServiceShowcasePattern::drawOrbitingParticles() {
    const ServiceData& service = SERVICES_DATA[currentService];
    CRGB color = service.color;

    // Update and draw 8 orbiting particles
    for (uint8_t i = 0; i < 8; i++) {
        particleAngles[i] += 3;  // Rotation speed
        drawParticle(particleAngles[i], color);
    }
}

void ServiceShowcasePattern::drawParticle(uint8_t angle, CRGB color) {
    uint8_t centerX = 32;
    uint8_t centerY = 6;
    uint8_t radius = 8;

    int8_t x = centerX + ((int8_t)(sin8(angle) - 128) * radius / 128);
    int8_t y = centerY + ((int8_t)(cos8(angle) - 128) * radius / 128);

    if (x >= 0 && x < PANEL_WIDTH && y >= 0 && y < PANEL_HEIGHT) {
        uint16_t idx = XY(x, y);
        if (idx < NUM_LEDS) {
            leds[idx] = color;
        }
    }
}

// ============================================================================
// LOGO PATTERN - Letter-by-Letter Animated Reveal (Pattern 5)
// ============================================================================

// Letter positions for "BAITECH" - fills entire 64px width
const uint8_t LogoPattern::LETTER_X_POSITIONS[7] = {0, 10, 20, 25, 35, 45, 55};
const CRGB LogoPattern::LETTER_COLORS[7] = {
    TECH_BLUE, NEON_CYAN, ELECTRIC_GREEN,
    TECH_BLUE, NEON_CYAN, TECH_BLUE, NEON_CYAN
};

LogoPattern::LogoPattern()
    : Pattern("Logo", percentToBrightness(BRIGHTNESS_LOGO_PERCENT), FRAME_INTERVAL_SLOW) {
    animationStartTime = 0;
    glowPhase = 0;
    frameCount = 0;
}

void LogoPattern::init() {
    animationStartTime = millis();
    glowPhase = 0;
    frameCount = 0;
    initialized = true;
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);
}

void LogoPattern::update() {
    frameCount++;

    // Clear and redraw with animation effects
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);

    // Draw animated glow background first
    drawGlowEffect();

    // Calculate elapsed time
    uint32_t elapsed = millis() - animationStartTime;

    // Reset animation after full cycle
    if (elapsed >= TOTAL_ANIMATION_MS) {
        animationStartTime = millis();
        elapsed = 0;
    }

    // Draw animated logo
    drawAnimatedLogo(elapsed);

    // Apply breathing pulse
    uint8_t pulseValue = beatsin8(LOGO_PULSE_BPM, 200, 255, glowPhase * 8);
    nscale8_video(leds, NUM_LEDS, pulseValue);

    glowPhase++;
}

void LogoPattern::drawAnimatedLogo(uint32_t elapsed) {
    const char* letters = "BAITECH";

    // Draw each letter based on timing
    for (uint8_t i = 0; i < 7; i++) {
        uint32_t letterStart = i * LETTER_DURATION_MS;
        uint32_t letterEnd = letterStart + LETTER_DURATION_MS;

        if (elapsed < letterStart) {
            // Letter not yet visible - draw above screen
            // (skip drawing)
        } else if (elapsed < letterEnd) {
            // Letter is sliding in
            float progress = (elapsed - letterStart) / (float)LETTER_DURATION_MS;
            int8_t y = -12 + (int8_t)(progress * 14);  // -12 to +2

            drawCharPixelPerfect(letters[i], LETTER_X_POSITIONS[i], y, LETTER_COLORS[i]);
        } else {
            // Letter in final position
            drawCharPixelPerfect(letters[i], LETTER_X_POSITIONS[i], 2, LETTER_COLORS[i]);
        }
    }

    // Draw domain after all letters (starting at 4200ms)
    if (elapsed >= 4200) {
        drawDomain(elapsed - 4200);
    }
}

void LogoPattern::drawDomain(uint32_t domainTime) {
    const char* domain = ".co.ke";

    // Reveal character by character
    uint8_t charsToShow = min(domainTime / DOMAIN_CHAR_MS, (uint32_t)6);

    uint8_t startX = 26;  // Centered
    uint8_t y = 14;       // Bottom row

    CRGB domainColor = DIM_WHITE;

    for (uint8_t i = 0; i < charsToShow; i++) {
        uint8_t px = startX + i * 6;
        if (px < PANEL_WIDTH && y < PANEL_HEIGHT) {
            // Draw simplified character as dots
            uint16_t idx = XY(px, y);
            if (idx < NUM_LEDS) {
                leds[idx] = domainColor;
            }
        }
    }
}

void LogoPattern::drawCharPixelPerfect(char c, uint8_t x, uint8_t y, CRGB color) {
    // Variable-width pixel-perfect font for BAITECH
    static const uint16_t fontB[] = {0x1FC, 0x102, 0x102, 0x102, 0x104, 0x1FC, 0x104, 0x102, 0x102, 0x102, 0x102, 0x1FC};
    static const uint16_t fontA[] = {0x010, 0x010, 0x028, 0x028, 0x044, 0x044, 0x082, 0x082, 0x1FE, 0x102, 0x102, 0x102};
    static const uint16_t fontI[] = {0x00E, 0x004, 0x004, 0x004, 0x004, 0x004, 0x004, 0x004, 0x004, 0x004, 0x004, 0x00E};
    static const uint16_t fontT[] = {0x1FE, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010, 0x010};
    static const uint16_t fontE[] = {0x1FE, 0x100, 0x100, 0x100, 0x100, 0x1FC, 0x100, 0x100, 0x100, 0x100, 0x100, 0x1FE};
    static const uint16_t fontC[] = {0x0FC, 0x102, 0x100, 0x100, 0x100, 0x100, 0x100, 0x100, 0x100, 0x100, 0x102, 0x0FC};
    static const uint16_t fontH[] = {0x102, 0x102, 0x102, 0x102, 0x102, 0x1FE, 0x102, 0x102, 0x102, 0x102, 0x102, 0x102};

    const uint16_t* fontData = nullptr;
    uint8_t width = 9;

    switch (c) {
        case 'B': fontData = fontB; width = 9; break;
        case 'A': fontData = fontA; width = 9; break;
        case 'I': fontData = fontI; width = 4; break;
        case 'T': fontData = fontT; width = 9; break;
        case 'E': fontData = fontE; width = 9; break;
        case 'C': fontData = fontC; width = 9; break;
        case 'H': fontData = fontH; width = 9; break;
        default: return;
    }

    for (uint8_t row = 0; row < 12; row++) {
        uint16_t rowData = fontData[row];
        for (uint8_t col = 0; col < width; col++) {
            if (rowData & (1 << (width - 1 - col))) {
                uint8_t px = x + col;
                uint8_t py = y + row;
                if (px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                    uint16_t idx = XY(px, py);
                    if (idx < NUM_LEDS) {
                        leds[idx] = color;
                    }
                }
            }
        }
    }
}

void LogoPattern::drawGlowEffect() {
    // Animated glow background
    uint8_t glowIntensity = beatsin8(LOGO_PULSE_BPM, 5, 15, glowPhase * 0.05);

    // Draw faint glow lines at top and bottom
    for (uint8_t x = 0; x < PANEL_WIDTH; x++) {
        uint8_t intensity = glowIntensity + (5 * sin8(x * 26 + glowPhase * 2) / 255);
        // Top glow line (row 0)
        leds[XY(x, 0)] = CRGB(0, intensity / 2, intensity);
        // Bottom glow line (row 15)
        leds[XY(x, PANEL_HEIGHT - 1)] = CRGB(0, intensity / 2, intensity);
    }

    // Corner accents
    uint8_t cornerGlow = beatsin8(LOGO_PULSE_BPM * 2, 10, 30, glowPhase);

    // Draw corner glows
    for (uint8_t i = 0; i < 4; i++) {
        for (uint8_t j = 0; j < 4; j++) {
            uint8_t dist = i + j;
            if (dist < 4) {
                uint8_t intensity = cornerGlow / (dist + 1);
                // Top-left
                leds[XY(i, j)] = CRGB(0, intensity, intensity);
                // Top-right
                leds[XY(PANEL_WIDTH - 1 - i, j)] = CRGB(0, intensity, intensity);
                // Bottom-left
                leds[XY(i, PANEL_HEIGHT - 1 - j)] = CRGB(0, intensity, intensity);
                // Bottom-right
                leds[XY(PANEL_WIDTH - 1 - i, PANEL_HEIGHT - 1 - j)] = CRGB(0, intensity, intensity);
            }
        }
    }
}

// ============================================================================
// CONFETTI PATTERN - One-Time Slow THANK YOU (Pattern 6)
// ============================================================================

// Brand colors for confetti
static const CRGB confettiColors[] = {
    TECH_BLUE, NEON_CYAN, ELECTRIC_GREEN, PROMO_ORANGE, GOLD_ACCENT
};
static const uint8_t confettiColorCount = 5;

ConfettiPattern::ConfettiPattern()
    : Pattern("Confetti", percentToBrightness(BRIGHTNESS_CONFETTI_PERCENT), FRAME_INTERVAL_DEFAULT) {
    particleCount = 0;
    currentState = BUILDING;
    stateStartTime = 0;
    messageAlpha = 0.0;
    websiteAlpha = 0.0;
}

void ConfettiPattern::init() {
    particleCount = 0;
    currentState = BUILDING;
    stateStartTime = millis();
    messageAlpha = 0.0;
    websiteAlpha = 0.0;

    initialized = true;
    fill_solid(leds, NUM_LEDS, DEEP_SPACE);

    // Create particles at center
    createParticles();
}

void ConfettiPattern::update() {
    // Fade background
    fadeToBlackBy(leds, NUM_LEDS, 30);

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
            // Pattern stays complete - no action needed
            drawMessage();
            break;
    }
}

void ConfettiPattern::createParticles() {
    for (uint8_t i = 0; i < MAX_PARTICLES; i++) {
        particles[i].x = 32.0;  // Center X
        particles[i].y = 8.0;   // Center Y

        // Random angle
        float angle = random(360) * 3.14159 / 180.0;

        // Slow speed (0.3 to 0.8 px/frame)
        float speed = 0.3 + random(50) / 100.0;

        particles[i].vx = cos(angle) * speed;
        particles[i].vy = sin(angle) * speed;

        // Random brand color
        particles[i].color = confettiColors[random(confettiColorCount)];

        // Long lifetime (2000-4000ms)
        particles[i].life = 2000 + random(2000);
        particles[i].maxLife = particles[i].life;
    }
    particleCount = MAX_PARTICLES;
}

void ConfettiPattern::updateParticles() {
    for (uint8_t i = 0; i < particleCount; i++) {
        // Move
        particles[i].x += particles[i].vx;
        particles[i].y += particles[i].vy;

        // Gentle gravity (0.05)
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

void ConfettiPattern::drawMessage() {
    // Draw "THANK YOU" with alpha
    if (messageAlpha > 0) {
        uint8_t alpha = (uint8_t)(messageAlpha * 230);  // 90% max
        CRGB msgColor = CRGB(alpha, alpha, alpha);
        drawMessageText("THANK YOU", 9, 4, alpha);
    }

    // Draw "baitech.co.ke" with alpha
    if (websiteAlpha > 0) {
        uint8_t alpha = (uint8_t)(websiteAlpha * 154);  // 70% * 220
        CRGB webColor = CRGB(0, alpha, alpha);
        drawMessageText("baitech.co.ke", 8, 13, alpha);
    }
}

void ConfettiPattern::drawCenterGlow(float progress) {
    uint8_t centerX = 32;
    uint8_t centerY = 8;
    uint8_t intensity = (uint8_t)(progress * 133);  // 80% of 166

    // Draw expanding glow
    for (int8_t dy = -2; dy <= 2; dy++) {
        for (int8_t dx = -2; dx <= 2; dx++) {
            uint8_t x = centerX + dx;
            uint8_t y = centerY + dy;
            if (x < PANEL_WIDTH && y < PANEL_HEIGHT) {
                uint8_t dist = abs(dx) + abs(dy);
                if (dist < 3) {
                    uint8_t localIntensity = intensity - dist * 30;
                    leds[XY(x, y)] = CRGB(localIntensity, localIntensity, localIntensity);
                }
            }
        }
    }
}

void ConfettiPattern::drawMessageText(const char* text, uint8_t x, uint8_t y, uint8_t alpha) {
    uint8_t currentX = x;
    CRGB color = CRGB(alpha, alpha, alpha);

    for (uint8_t i = 0; text[i] != '\0'; i++) {
        if (currentX < PANEL_WIDTH - 3) {
            drawMessageChar(text[i], currentX, y, color);
        }
        currentX += 5;
    }
}

void ConfettiPattern::drawMessageChar(char c, uint8_t x, uint8_t y, CRGB color) {
    // 5x5 font for "THANK YOU!" and baitech.co.ke
    static const uint8_t messageFont[][5] = {
        {0x00, 0x00, 0x00, 0x00, 0x00}, // Space
        {0x1F, 0x04, 0x04, 0x04, 0x04}, // T
        {0x11, 0x11, 0x1F, 0x11, 0x11}, // H
        {0x0E, 0x11, 0x1F, 0x11, 0x11}, // A
        {0x11, 0x19, 0x15, 0x13, 0x11}, // N
        {0x11, 0x0A, 0x04, 0x04, 0x04}, // Y
        {0x0E, 0x11, 0x11, 0x11, 0x0E}, // O
        {0x11, 0x11, 0x11, 0x11, 0x0E}, // U
        {0x04, 0x04, 0x04, 0x00, 0x04}, // !
        {0x04, 0x02, 0x01, 0x02, 0x04}, // K
    };

    uint8_t charIndex = 0;
    switch (c) {
        case ' ': charIndex = 0; break;
        case 'T': charIndex = 1; break;
        case 'H': charIndex = 2; break;
        case 'A': charIndex = 3; break;
        case 'N': charIndex = 4; break;
        case 'Y': charIndex = 5; break;
        case 'O': charIndex = 6; break;
        case 'U': charIndex = 7; break;
        case '!': charIndex = 8; break;
        case 'K': case 'k': charIndex = 9; break;
        default: return;
    }

    for (uint8_t row = 0; row < 5; row++) {
        uint8_t rowData = messageFont[charIndex][row];
        for (uint8_t col = 0; col < 5; col++) {
            if (rowData & (1 << (4 - col))) {
                uint8_t px = x + col;
                uint8_t py = y + row;
                if (px < PANEL_WIDTH && py < PANEL_HEIGHT) {
                    leds[XY(px, py)] = color;
                }
            }
        }
    }
}

// ============================================================================
// COORDINATE MAPPING FUNCTIONS
// ============================================================================

uint16_t XY(uint8_t x, uint8_t y) {
    if (x >= PANEL_WIDTH || y >= PANEL_HEIGHT) {
        return NUM_LEDS - 1;
    }

    uint16_t index;
    if (y % 2 == 0) {
        index = (y * PANEL_WIDTH) + x;
    } else {
        index = (y * PANEL_WIDTH) + (PANEL_WIDTH - 1 - x);
    }

    return index;
}

uint16_t XY_Panel(uint8_t x, uint8_t y) {
    if (x >= PANEL_WIDTH || y >= PANEL_HEIGHT) {
        return NUM_LEDS - 1;
    }

    uint8_t panelX = x / SINGLE_PANEL_WIDTH;
    uint8_t panelY = y / SINGLE_PANEL_HEIGHT;
    uint8_t panel = panelY * 2 + panelX;

    uint8_t localX = x % SINGLE_PANEL_WIDTH;
    uint8_t localY = y % SINGLE_PANEL_HEIGHT;

    uint16_t localIndex;
    if (localY % 2 == 0) {
        localIndex = localY * SINGLE_PANEL_WIDTH + localX;
    } else {
        localIndex = localY * SINGLE_PANEL_WIDTH + (SINGLE_PANEL_WIDTH - 1 - localX);
    }

    return (panel * 256) + localIndex;
}
