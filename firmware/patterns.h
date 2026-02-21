/**
 * @file patterns.h
 * @brief Pattern class declarations for Baitech LED Branding System
 *
 * Defines the base Pattern class and six derived pattern classes:
 * - VerticalScrollPattern: Vertical services scroll, one at a time, 30% brightness
 * - ServicesPattern: Comma-separated continuous scroll, 45% brightness
 * - PromoPattern: Flash deals with 1px margins and sliding website, 65% brightness
 * - ServiceShowcasePattern: Rotating service highlights, 50% brightness
 * - LogoPattern: Letter-by-letter BAITECH.co.ke animation, 25% brightness
 * - ConfettiPattern: One-time slow THANK YOU animation, 55% brightness
 *
 * All patterns use millis()-based timing with NO delay() calls.
 * Version 2.0 - Polish Update per POLISH_DESIGN.md
 */

#ifndef PATTERNS_H
#define PATTERNS_H

#include <FastLED.h>
#include "config.h"

// ============================================================================
// BASE PATTERN CLASS
// ============================================================================

/**
 * @class Pattern
 * @brief Abstract base class for all animation patterns
 */
class Pattern {
public:
    const char* name;
    uint8_t targetBrightness;
    uint16_t frameInterval;

    Pattern(const char* n, uint8_t bright, uint16_t interval);
    virtual ~Pattern();

    virtual void init() = 0;
    virtual void update() = 0;

protected:
    bool initialized;
};

// ============================================================================
// VERTICAL SCROLL PATTERN - Services Scroll Up One at a Time (Pattern 1)
// ============================================================================

/**
 * @class VerticalScrollPattern
 * @brief Services scroll UP vertically, one service at a time centered
 *
 * Power Target: <30W, 30% brightness
 * Animation: Vertical smooth scroll like movie credits
 * Use Case: Clear, readable service display
 *
 * Replaces ServicesGridPattern per POLISH_DESIGN.md
 */
class VerticalScrollPattern : public Pattern {
private:
    float scrollY;              // Current Y position (float for smoothness)
    uint8_t currentService;     // Index of service at center
    uint32_t lastUpdateTime;    // millis() timing

    // Service heights with gaps
    static const uint8_t SERVICE_HEIGHT = 10;  // 8px text + 2px padding
    static const uint8_t GAP_HEIGHT = 6;

    // Calculate total scroll height
    // 11 services * 10px + 10 gaps * 6px = 110 + 60 = 170px
    static const uint16_t TOTAL_SCROLL_HEIGHT = 170;

public:
    VerticalScrollPattern();
    void init() override;
    void update() override;

private:
    void renderServices();
    void drawServiceText(uint8_t serviceIndex, int16_t y);
    int16_t getServiceWidth(uint8_t serviceIndex);
    void drawTextCentered(const char* text, int16_t y, CRGB color);
    void drawCharAt(char c, int16_t x, uint8_t y, CRGB color);
};

// Legacy aliases for backward compatibility
typedef VerticalScrollPattern ServicesGridPattern;
typedef VerticalScrollPattern IdlePattern;

// ============================================================================
// SERVICES PATTERN - Comma-Separated Continuous Scroll (Pattern 2)
// ============================================================================

/**
 * @class ServicesPattern
 * @brief Comma-separated continuous horizontal scroll - NO GAPS
 *
 * Power Target: <45W, 45% brightness
 * Animation: Continuous horizontal scroll "CCTV, TV MOUNTING, PC REPAIR, ..."
 * Use Case: Fix blank screens, continuous readable services
 */
class ServicesPattern : public Pattern {
private:
    float scrollPosition;
    uint32_t lastScrollTime;
    float brightnessScale;
    float scrollSpeed;

    // Full comma-separated text string
    static const uint16_t TEXT_BUFFER_SIZE = 256;
    char fullText[TEXT_BUFFER_SIZE];
    uint16_t totalTextWidth;

public:
    ServicesPattern();
    void init() override;
    void update() override;

private:
    void buildFullTextString();
    void drawTextAt(int16_t x, uint8_t y);
    void drawCharAt(char c, int16_t x, uint8_t y, CRGB color);
    CRGB getServiceColor(char c, uint8_t serviceNameIndex);
    void drawRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color);
    CRGB scaleColor(CRGB color, float scale);
};

// ============================================================================
// PROMO PATTERN - Flash Deals with 1px Margins + Sliding Website
// ============================================================================

/**
 * @class PromoPattern
 * @brief Eye-catching flash deals with reduced margins and sliding website
 *
 * Power Target: <80W, 65% brightness (maximum allowed)
 * Animation: Flashing deals with sparkles + "baitech.co.ke" sliding at bottom
 * Frame Margin: 1px (reduced from 3px for more content space)
 */
class PromoPattern : public Pattern {
private:
    uint16_t step;
    uint8_t flashState;
    uint32_t lastFlashTime;
    uint8_t currentDeal;
    uint8_t dealHue;
    uint8_t sparkleDensity;
    int16_t websiteX;           // Sliding website position
    uint32_t websiteStartTime;

public:
    PromoPattern();
    void init() override;
    void update() override;

private:
    void drawDealBanner();
    void drawDealText(const char* text, uint8_t x, uint8_t y, CRGB color);
    void drawSlidingWebsite();
    void addSparkles(uint8_t count);
};

// ============================================================================
// SERVICE SHOWCASE PATTERN - Rotating Service Highlights (Pattern 4)
// ============================================================================

/**
 * @class ServiceShowcasePattern
 * @brief Rotating service highlights with icon and particle effects
 *
 * Power Target: <50W, 50% brightness
 * Animation: Service icon with orbiting particles, name ticker below
 * Use Case: Brand-relevant content replacing generic TechWave
 *
 * Replaces TechWavePattern per POLISH_DESIGN.md
 */
class ServiceShowcasePattern : public Pattern {
private:
    uint8_t currentService;
    uint32_t serviceStartTime;
    uint8_t phase;              // Animation phase
    uint8_t glowIntensity;
    uint16_t particleAngles[8]; // 8 orbiting particles

    // Service display duration: 4000ms per service
    static const uint32_t SERVICE_DURATION_MS = 4000;

public:
    ServiceShowcasePattern();
    void init() override;
    void update() override;

private:
    void drawServiceIcon();
    void drawServiceName();
    void drawWebsiteReference();
    void drawOrbitingParticles();
    void drawParticle(uint8_t angle, CRGB color);
};

// Legacy alias for backward compatibility
typedef ServiceShowcasePattern TechWavePattern;

// ============================================================================
// LOGO PATTERN - Letter-by-Letter Animated Reveal (Pattern 5)
// ============================================================================

/**
 * @class LogoPattern
 * @brief BAITECH letter-by-letter animated reveal with .co.ke
 *
 * Power Target: <25W, 25% brightness
 * Animation: Letters slide in ONE BY ONE, domain types in after
 * Use Case: Dramatic brand reveal with enhanced recognition
 */
class LogoPattern : public Pattern {
private:
    uint32_t animationStartTime;
    uint8_t glowPhase;
    uint16_t frameCount;

    // Animation timing
    static const uint16_t LETTER_DURATION_MS = 600;     // Per letter
    static const uint16_t DOMAIN_CHAR_MS = 200;         // Per domain char
    static const uint16_t TOTAL_ANIMATION_MS = 8000;    // Full cycle

    // Letter positions for "BAITECH"
    static const uint8_t LETTER_X_POSITIONS[7];
    static const CRGB LETTER_COLORS[7];

public:
    LogoPattern();
    void init() override;
    void update() override;

private:
    void drawAnimatedLogo(uint32_t elapsed);
    void drawLetter(char c, uint8_t x, uint8_t y, CRGB color);
    void drawDomain(uint32_t domainTime);
    void drawGlowEffect();
    void drawCharPixelPerfect(char c, uint8_t x, uint8_t y, CRGB color);
};

// ============================================================================
// CONFETTI PATTERN - One-Time Slow THANK YOU (Pattern 6)
// ============================================================================

/**
 * @class ConfettiPattern
 * @brief ONE TIME slow, graceful THANK YOU animation
 *
 * Power Target: <55W, 55% brightness
 * Animation: Single graceful particle burst, then hold message
 * Use Case: Thank you after purchase with baitech.co.ke reference
 */
class ConfettiPattern : public Pattern {
private:
    // Particle structure
    struct Particle {
        float x;
        float y;
        float vx;
        float vy;
        CRGB color;
        uint16_t life;
        uint16_t maxLife;
    };

    // Animation states
    enum State {
        BUILDING,
        EXPANDING,
        DRIFTING,
        MESSAGE_FADEIN,
        HOLDING,
        COMPLETE
    };

    static const uint8_t MAX_PARTICLES = 40;  // Reduced for cleaner look
    Particle particles[MAX_PARTICLES];
    uint8_t particleCount;
    State currentState;
    uint32_t stateStartTime;
    float messageAlpha;
    float websiteAlpha;

public:
    ConfettiPattern();
    void init() override;
    void update() override;

private:
    void createParticles();
    void updateParticles();
    void drawMessage();
    void drawCenterGlow(float progress);
    void drawMessageText(const char* text, uint8_t x, uint8_t y, uint8_t alpha);
    void drawMessageChar(char c, uint8_t x, uint8_t y, CRGB color);
};

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Calculate brightness value from percentage
 */
uint8_t percentToBrightness(uint8_t percent);

/**
 * Draw a line between two points (Bresenham's algorithm)
 */
void drawLine(uint8_t x0, uint8_t y0, uint8_t x1, uint8_t y1, CRGB color);

/**
 * Draw a rectangle
 */
void drawRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color);

/**
 * Fill a rectangle
 */
void fillRect(uint8_t x, uint8_t y, uint8_t w, uint8_t h, CRGB color);

#endif // PATTERNS_H
