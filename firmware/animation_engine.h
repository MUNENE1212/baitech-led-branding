/**
 * @file animation_engine.h
 * @brief Animation engine for Baitech LED Branding System
 *
 * Manages pattern switching, transitions, and frame timing.
 * Uses non-blocking millis()-based timing for smooth animations.
 */

#ifndef ANIMATION_ENGINE_H
#define ANIMATION_ENGINE_H

#include <FastLED.h>
#include "config.h"
#include "patterns.h"

// ============================================================================
// ANIMATION ENGINE CLASS
// ============================================================================

/**
 * @class AnimationEngine
 * @brief Manages animation patterns, transitions, and display updates
 */
class AnimationEngine {
public:
    /**
     * Constructor
     */
    AnimationEngine();

    /**
     * Initialize the animation engine
     * Sets up LED array and default pattern
     */
    void init();

    /**
     * Main update loop - call this in Arduino loop()
     * Handles timing, pattern updates, and LED display
     */
    void update();

    /**
     * Switch to next pattern in sequence
     */
    void nextPattern();

    /**
     * Switch to specific pattern by index
     * @param index Pattern index (0-5)
     */
    void setPattern(uint8_t index);

    /**
     * Get current pattern index
     * @return Current pattern index
     */
    uint8_t getCurrentPatternIndex() const;

    /**
     * Get current pattern name
     * @return Pattern name string
     */
    const char* getCurrentPatternName() const;

    /**
     * Get total number of patterns
     * @return Pattern count
     */
    uint8_t getPatternCount() const;

    /**
     * Enable/disable auto-cycle mode
     * @param enable True to enable auto-cycling
     * @param intervalMs Interval between pattern changes (default 30 seconds)
     */
    void setAutoCycle(bool enable, uint32_t intervalMs = 30000);

private:
    // Pattern array (6 patterns total per BRAND_DESIGN_SPEC.md)
    Pattern* patterns[6];
    uint8_t currentPatternIndex;
    uint8_t patternCount;

    // Timing
    uint32_t lastFrameTime;
    uint32_t lastPatternChangeTime;

    // Transition state
    bool transitioning;
    uint32_t transitionStartTime;
    uint8_t transitionProgress;
    uint8_t nextPatternIndex;
    CRGB oldBuffer[NUM_LEDS];

    // Auto-cycle
    bool autoCycleEnabled;
    uint32_t autoCycleInterval;

    /**
     * Start transition to new pattern
     * @param newIndex Target pattern index
     */
    void startTransition(uint8_t newIndex);

    /**
     * Update transition animation
     */
    void updateTransition();

    /**
     * Complete transition
     */
    void completeTransition();

    /**
     * Calculate brightness interpolation during transition
     * @param oldBright Old pattern brightness
     * @param newBright New pattern brightness
     * @param progress Transition progress (0-255)
     * @return Interpolated brightness
     */
    uint8_t lerpBrightness(uint8_t oldBright, uint8_t newBright, uint8_t progress);

    /**
     * Blend two LED colors
     * @param oldColor Old color
     * @param newColor New color
     * @param amount Blend amount (0-255, 0=all old, 255=all new)
     * @return Blended color
     */
    CRGB blendColor(CRGB oldColor, CRGB newColor, uint8_t amount);
};

// ============================================================================
// GLOBAL ANIMATION ENGINE INSTANCE
// ============================================================================

extern AnimationEngine animationEngine;

#endif // ANIMATION_ENGINE_H
