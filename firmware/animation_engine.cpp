/**
 * @file animation_engine.cpp
 * @brief Animation engine implementation for Baitech LED Branding System
 */

#include "animation_engine.h"

// ============================================================================
// GLOBAL INSTANCES
// ============================================================================

AnimationEngine animationEngine;

// ============================================================================
// ANIMATION ENGINE IMPLEMENTATION
// ============================================================================

AnimationEngine::AnimationEngine() {
    currentPatternIndex = 0;
    patternCount = 6;  // 6 patterns per BRAND_DESIGN_SPEC.md
    lastFrameTime = 0;
    lastPatternChangeTime = 0;
    transitioning = false;
    transitionStartTime = 0;
    transitionProgress = 0;
    nextPatternIndex = 0;
    autoCycleEnabled = false;
    autoCycleInterval = 30000;
}

void AnimationEngine::init() {
    // Create pattern instances (6 patterns per BRAND_DESIGN_SPEC.md)
    patterns[0] = new IdlePattern();       // Circuit Pulse (30% brightness, 15 FPS)
    patterns[1] = new ServicesPattern();   // Service Scroll (45% brightness, 30 FPS)
    patterns[2] = new PromoPattern();      // Promo Flash (65% brightness, 40 FPS)
    patterns[3] = new TechWavePattern();   // TechWave (50% brightness, 30 FPS)
    patterns[4] = new LogoPattern();       // Logo Pulse (25% brightness, 15 FPS)
    patterns[5] = new ConfettiPattern();   // Confetti Burst (55% brightness, 40 FPS)

    // Initialize first pattern
    patterns[0]->init();

    // Record start time
    lastFrameTime = millis();
    lastPatternChangeTime = millis();

#ifdef DEBUG_SERIAL
    Serial.println("Animation Engine initialized");
    Serial.print("Total patterns: ");
    Serial.println(patternCount);
#endif
}

void AnimationEngine::update() {
    uint32_t now = millis();

    // Handle transition
    if (transitioning) {
        updateTransition();
        return;
    }

    // Check auto-cycle
    if (autoCycleEnabled && (now - lastPatternChangeTime >= autoCycleInterval)) {
        nextPattern();
        lastPatternChangeTime = now;
    }

    // Get current pattern
    Pattern* current = patterns[currentPatternIndex];

    // Check if it's time for a new frame
    if (now - lastFrameTime >= current->frameInterval) {
        // Update pattern
        current->update();

        // Apply brightness
        FastLED.setBrightness(current->targetBrightness);

        // Show LEDs
        FastLED.show();

        // Update frame time
        lastFrameTime = now;
    }
}

void AnimationEngine::nextPattern() {
    uint8_t next = (currentPatternIndex + 1) % patternCount;
    setPattern(next);
}

void AnimationEngine::setPattern(uint8_t index) {
    if (index >= patternCount) return;
    if (index == currentPatternIndex && !transitioning) return;

    startTransition(index);
}

uint8_t AnimationEngine::getCurrentPatternIndex() const {
    return currentPatternIndex;
}

const char* AnimationEngine::getCurrentPatternName() const {
    return patterns[currentPatternIndex]->name;
}

uint8_t AnimationEngine::getPatternCount() const {
    return patternCount;
}

void AnimationEngine::setAutoCycle(bool enable, uint32_t intervalMs) {
    autoCycleEnabled = enable;
    autoCycleInterval = intervalMs;

#ifdef DEBUG_SERIAL
    Serial.print("Auto-cycle: ");
    Serial.println(enable ? "ENABLED" : "DISABLED");
    if (enable) {
        Serial.print("Interval: ");
        Serial.print(intervalMs / 1000);
        Serial.println(" seconds");
    }
#endif
}

void AnimationEngine::startTransition(uint8_t newIndex) {
    // Save old buffer
    memcpy(oldBuffer, leds, NUM_LEDS * sizeof(CRGB));

    // Set up transition
    nextPatternIndex = newIndex;
    transitionStartTime = millis();
    transitionProgress = 0;
    transitioning = true;

    // Initialize new pattern
    patterns[newIndex]->init();

#ifdef DEBUG_SERIAL
    Serial.print("Transitioning to: ");
    Serial.println(patterns[newIndex]->name);
#endif
}

void AnimationEngine::updateTransition() {
    uint32_t now = millis();
    uint32_t elapsed = now - transitionStartTime;

    // Calculate progress (0-255)
    transitionProgress = (elapsed * 255) / TRANSITION_DURATION_MS;

    if (transitionProgress >= 255) {
        completeTransition();
        return;
    }

    // Get both patterns
    Pattern* oldPattern = patterns[currentPatternIndex];
    Pattern* newPattern = patterns[nextPatternIndex];

    // Update new pattern
    newPattern->update();

    // Blend buffers
    for (uint16_t i = 0; i < NUM_LEDS; i++) {
        leds[i] = blendColor(oldBuffer[i], leds[i], transitionProgress);
    }

    // Calculate blended brightness
    uint8_t blendedBrightness = lerpBrightness(
        oldPattern->targetBrightness,
        newPattern->targetBrightness,
        transitionProgress
    );

    FastLED.setBrightness(blendedBrightness);
    FastLED.show();
}

void AnimationEngine::completeTransition() {
    // Switch to new pattern
    currentPatternIndex = nextPatternIndex;
    transitioning = false;
    lastPatternChangeTime = millis();
    lastFrameTime = millis();

#ifdef DEBUG_SERIAL
    Serial.print("Now showing: ");
    Serial.println(patterns[currentPatternIndex]->name);
#endif
}

uint8_t AnimationEngine::lerpBrightness(uint8_t oldBright, uint8_t newBright, uint8_t progress) {
    uint16_t oldVal = oldBright;
    uint16_t newVal = newBright;
    uint16_t prog = progress;

    return (uint8_t)((oldVal * (255 - prog) + newVal * prog) / 255);
}

CRGB AnimationEngine::blendColor(CRGB oldColor, CRGB newColor, uint8_t amount) {
    uint16_t amt = amount;
    uint16_t invAmt = 255 - amount;

    return CRGB(
        (uint8_t)((oldColor.r * invAmt + newColor.r * amt) / 255),
        (uint8_t)((oldColor.g * invAmt + newColor.g * amt) / 255),
        (uint8_t)((oldColor.b * invAmt + newColor.b * amt) / 255)
    );
}
