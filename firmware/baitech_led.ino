/**
 * @file baitech_led.ino
 * @brief Baitech LED Branding System - Main Arduino/ESP32 Sketch
 *
 * Project: Baitech Physical Shop LED Display
 * Location: Nairobi, Kenya
 *
 * Hardware:
 * - ESP32 DevKit V1
 * - 4x WS2812B 8x32 LED Panels (1024 LEDs total)
 * - 5V 10A Power Supply
 * - Push button for mode selection
 *
 * Services Displayed:
 * - Security Systems (CCTV)
 * - TV Wall Mounting
 * - Computer Repair
 * - Network Setup
 *
 * Animation Patterns (6 total per BRAND_DESIGN_SPEC.md):
 * 1. Circuit Pulse - Ambient circuit board effect (30% brightness, 15 FPS)
 * 2. Service Scroll - Scrolling services list (45% brightness, 30 FPS)
 * 3. Promo Flash - Flash deals display (65% brightness, 40 FPS)
 * 4. TechWave - Data stream visualization (50% brightness, 30 FPS)
 * 5. Logo Pulse - BAITECH brand display (25% brightness, 15 FPS)
 * 6. Confetti Burst - Celebration particle effect (55% brightness, 40 FPS)
 *
 * Controls:
 * - Press MODE_BUTTON_PIN to cycle through patterns
 *
 * Author: Baitech Solutions
 * Version: 1.0
 * Date: February 2026
 */

#include <FastLED.h>
#include "config.h"
#include "animation_engine.h"

// ============================================================================
// GLOBAL VARIABLES
// ============================================================================

// LED array
CRGB leds[NUM_LEDS];

// Button state
bool buttonPressed = false;
bool lastButtonState = HIGH;
uint32_t lastButtonTime = 0;
const uint16_t DEBOUNCE_MS = 50;

// ============================================================================
// SETUP
// ============================================================================

void setup() {
    // Initialize serial debug
#ifdef DEBUG_SERIAL
    Serial.begin(SERIAL_BAUD_RATE);
    Serial.println();
    Serial.println("========================================");
    Serial.println("  BAITECH LED BRANDING SYSTEM");
    Serial.println("  Premium Electronics & Tech Services");
    Serial.println("  Nairobi, Kenya");
    Serial.println("========================================");
    Serial.println();
#endif

    // Configure pins
    pinMode(MODE_BUTTON_PIN, INPUT_PULLUP);
    pinMode(STATUS_LED_PIN, OUTPUT);
    digitalWrite(STATUS_LED_PIN, LOW);

    // Initialize LED array
#ifdef DEBUG_SERIAL
    Serial.print("Initializing LEDs... ");
    Serial.print(NUM_LEDS);
    Serial.println(" pixels");
#endif

    FastLED.addLeds<WS2812B, DATA_PIN, GRB>(leds, NUM_LEDS);
    FastLED.setBrightness(BRIGHTNESS_MAX);
    FastLED.setCorrection(TypicalLEDStrip);
    FastLED.setTemperature(Tungsten40W);

    // Clear LEDs
    fill_solid(leds, NUM_LEDS, CRGB::Black);
    FastLED.show();

#ifdef DEBUG_SERIAL
    Serial.println("LEDs initialized");
#endif

    // Initialize animation engine
    animationEngine.init();

    // Enable auto-cycle (30 second intervals)
    animationEngine.setAutoCycle(true, 30000);

#ifdef DEBUG_SERIAL
    Serial.println("Starting main loop...");
    Serial.println();
#endif

    // Blink status LED to indicate ready
    for (uint8_t i = 0; i < 3; i++) {
        digitalWrite(STATUS_LED_PIN, HIGH);
        delay(100);
        digitalWrite(STATUS_LED_PIN, LOW);
        delay(100);
    }
}

// ============================================================================
// MAIN LOOP
// ============================================================================

void loop() {
    // Handle button input
    handleButton();

    // Update animation
    animationEngine.update();

    // Small delay to prevent watchdog issues
    delay(1);
}

// ============================================================================
// BUTTON HANDLING
// ============================================================================

/**
 * Handle button press with debouncing
 */
void handleButton() {
    bool currentState = digitalRead(MODE_BUTTON_PIN);
    uint32_t now = millis();

    // Check for state change
    if (currentState != lastButtonState) {
        lastButtonTime = now;
        lastButtonState = currentState;
    }

    // Check for valid press (debounced)
    if ((now - lastButtonTime) > DEBOUNCE_MS) {
        if (currentState == LOW && !buttonPressed) {
            buttonPressed = true;
            onButtonPress();
        } else if (currentState == HIGH) {
            buttonPressed = false;
        }
    }
}

/**
 * Called when button is pressed
 */
void onButtonPress() {
#ifdef DEBUG_SERIAL
    Serial.println("Button pressed - switching pattern");
#endif

    // Blink status LED
    digitalWrite(STATUS_LED_PIN, HIGH);
    delay(50);
    digitalWrite(STATUS_LED_PIN, LOW);

    // Switch to next pattern
    animationEngine.nextPattern();
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Print memory usage for debugging
 */
void printMemoryUsage() {
#ifdef DEBUG_SERIAL
    Serial.print("Free heap: ");
    Serial.print(ESP.getFreeHeap());
    Serial.println(" bytes");
#endif
}

/**
 * Print current status
 */
void printStatus() {
#ifdef DEBUG_SERIAL
    Serial.println();
    Serial.println("--- STATUS ---");
    Serial.print("Pattern: ");
    Serial.print(animationEngine.getCurrentPatternName());
    Serial.print(" (");
    Serial.print(animationEngine.getCurrentPatternIndex() + 1);
    Serial.print("/");
    Serial.print(animationEngine.getPatternCount());
    Serial.println(")");
    printMemoryUsage();
    Serial.println("--------------");
    Serial.println();
#endif
}
