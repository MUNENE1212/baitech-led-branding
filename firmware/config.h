/**
 * @file config.h
 * @brief Hardware configuration and constants for Baitech LED Branding System
 *
 * Project: Baitech Physical Shop LED Display
 * Location: Nairobi, Kenya
 * Target: ESP32 DevKit V1 with 4x WS2812B 8x32 Panels (1024 LEDs)
 *
 * Services: Security Systems, TV Mounting, Computer Repair, Network Setup
 * Products: Audio, Computer Accessories, Mobile Accessories, Gaming
 *
 * @note All timing values use millis() - NO delay() calls
 * @note Brightness capped at 65% for power management (10A PSU limit)
 */

#ifndef CONFIG_H
#define CONFIG_H

#include <FastLED.h>

// ============================================================================
// HARDWARE CONFIGURATION
// ============================================================================

/**
 * Total number of LEDs in the display
 * 4 panels x 256 LEDs per panel = 1024 LEDs
 */
#define NUM_LEDS 1024

/**
 * GPIO pin for LED data output
 * Using GPIO 18 for primary data line
 * Level shifter (74AHCT125) recommended for 3.3V to 5V conversion
 */
#define DATA_PIN 18

/**
 * Maximum brightness level (0-255)
 * Capped at 166 (65% of 255) to stay within 10A power supply limit
 */
#define BRIGHTNESS_MAX 166

/**
 * Display dimensions in LEDs
 * Effective resolution after 2x2 panel arrangement
 */
#define PANEL_WIDTH 64
#define PANEL_HEIGHT 16

/**
 * Single panel dimensions
 * Each WS2812B 8x32 flexible panel
 */
#define SINGLE_PANEL_WIDTH 32
#define SINGLE_PANEL_HEIGHT 8

// ============================================================================
// POWER MANAGEMENT
// ============================================================================

/**
 * Maximum allowed current in Amperes
 * 80% of 10A supply = 8A safe operating limit
 */
#define MAX_CURRENT_AMPS 8.0

/**
 * Milliamps per LED at full white (100% brightness)
 * WS2812B specification: 60mA per LED at full white
 */
#define MA_PER_LED_FULL 60

// ============================================================================
// ANIMATION TIMING
// ============================================================================

/**
 * Default frame interval in milliseconds
 * ~30 FPS for smooth animation
 */
#define FRAME_INTERVAL_DEFAULT 33

/**
 * Frame interval for fast animations (attention, promo)
 * ~40 FPS for snappy response
 */
#define FRAME_INTERVAL_FAST 25

/**
 * Frame interval for slow animations (idle, logo)
 * ~15 FPS for subtle effects
 */
#define FRAME_INTERVAL_SLOW 66

/**
 * Transition duration in milliseconds
 * Time for smooth crossfade between patterns
 */
#define TRANSITION_DURATION_MS 500

/**
 * Number of steps in pattern transition
 */
#define TRANSITION_STEPS 30

// ============================================================================
// PIN DEFINITIONS
// ============================================================================

/**
 * Mode button input pin
 * Active LOW with internal pull-up resistor
 */
#define MODE_BUTTON_PIN 21

/**
 * Status LED output pin
 */
#define STATUS_LED_PIN 22

/**
 * Debug output pin (optional)
 */
#define DEBUG_PIN 23

// ============================================================================
// BRIGHTNESS LEVELS BY PATTERN
// ============================================================================

// Idle pattern: 30% brightness - circuit board ambient
#define BRIGHTNESS_IDLE_PERCENT 30

// Services pattern: 45% brightness - scrolling text
#define BRIGHTNESS_SERVICES_PERCENT 45

// Promo pattern: 65% brightness (maximum) - flash deals
#define BRIGHTNESS_PROMO_PERCENT 65

// TechWave pattern: 50% brightness - data stream effect
#define BRIGHTNESS_TECHWAVE_PERCENT 50

// Logo pattern: 25% brightness - static brand display
#define BRIGHTNESS_LOGO_PERCENT 25

// Confetti pattern: 55% brightness - celebration effect
#define BRIGHTNESS_CONFETTI_PERCENT 55

// ============================================================================
// ANIMATION SPECIFIC CONSTANTS
// ============================================================================

// Idle pattern: Circuit board pulse effect
#define CIRCUIT_PULSE_SPEED 2
#define CIRCUIT_NODE_DENSITY 15
#define CIRCUIT_TRACE_SPEED 3

// Services pattern: Scrolling text
#define SCROLL_SPEED 1
#define CHAR_WIDTH 4
#define CHAR_HEIGHT 6
#define TEXT_GAP 3

// Promo pattern: Flash deals
#define FLASH_DURATION_MS 200
#define FLASH_COLOR_CYCLE_SPEED 5
#define DEAL_DISPLAY_TIME_MS 3000

// TechWave pattern: Data stream
#define WAVE_SPEED 2
#define WAVE_AMPLITUDE 4
#define DATA_STREAM_COUNT 5

// Logo pattern: Brand pulse
#define LOGO_PULSE_BPM 8
#define LOGO_GLOW_INTENSITY 50
#define LOGO_GLOW_RADIUS 2

// Confetti pattern: Celebration
#define CONFETTI_PARTICLE_COUNT 60
#define CONFETTI_BURST_DURATION_MS 2000
#define CONFETTI_PARTICLE_LIFETIME_MIN 800
#define CONFETTI_PARTICLE_LIFETIME_MAX 1500
#define CONFETTI_GRAVITY 0.2

// Sparkle effects
#define SPARKLE_DENSITY 15

// ============================================================================
// BAITECH BRAND COLOR PALETTE
// ============================================================================

/**
 * Brand colors for Baitech - Tech-focused palette (per BRAND_DESIGN_SPEC.md)
 * Primary: Tech Blue - Trust, reliability, technology
 * Secondary: Neon Cyan - Innovation, digital, modern
 * Accent: Electric Green - Growth, energy, eco-friendly
 */

// Primary brand color: Tech Blue
#define TECH_BLUE CRGB(0, 100, 255)

// Secondary brand color: Neon Cyan
#define NEON_CYAN CRGB(0, 220, 220)

// Accent color: Electric Green
#define ELECTRIC_GREEN CRGB(0, 255, 100)

// Promotional color: Promo Orange
#define PROMO_ORANGE CRGB(255, 150, 0)

// Premium color: Gold Accent
#define GOLD_ACCENT CRGB(255, 200, 50)

// Urgency color: Alert Red
#define ALERT_RED CRGB(255, 50, 50)

// Background color: Deep space black
#define DEEP_SPACE CRGB(2, 5, 15)

// Circuit/Trace color: Circuit Blue
#define CIRCUIT_BLUE CRGB(20, 60, 120)

// Low-brightness text: Dim White
#define DIM_WHITE CRGB(100, 100, 120)

// ============================================================================
// SERVICE CATEGORY COLORS (per SERVICES_DESIGN.md)
// ============================================================================

// Security - Alert Blue for CCTV Systems
#define COLOR_SECURITY CRGB(0, 80, 200)

// Entertainment - Gold for TV Mounting, Home Theater
#define COLOR_ENTERTAIN CRGB(255, 200, 50)

// Computer - Tech Cyan for PC Repair, Data Recovery, IT Support
#define COLOR_COMPUTER CRGB(0, 200, 220)

// Networking - Network Cyan for Network Setup
#define COLOR_NETWORK CRGB(0, 220, 200)

// Energy/Solar - Solar Green for Solar Installation
#define COLOR_SOLAR CRGB(50, 255, 100)

// Mobile - Promo Orange for Phone/Mobile Repair
#define COLOR_MOBILE CRGB(255, 150, 50)

// Smart Home - Smart Blue for Smart Home
#define COLOR_SMART CRGB(100, 150, 255)

// LED & Branding - Neon Purple for LED Design & Branding (NEW SERVICE)
#define COLOR_LED_BRAND CRGB(180, 100, 255)

// Legacy aliases for backward compatibility
#define BRAND_COLOR_PRIMARY TECH_BLUE
#define BRAND_COLOR_SECONDARY NEON_CYAN
#define BRAND_COLOR_ACCENT ELECTRIC_GREEN
#define BRAND_COLOR_PROMO PROMO_ORANGE
#define BRAND_COLOR_BACKGROUND DEEP_SPACE
#define CIRCUIT_COLOR CIRCUIT_BLUE

// ============================================================================
// BAITECH SERVICES DATA (All 11 Services)
// ============================================================================

/**
 * Total number of services
 */
#define SERVICE_COUNT 11

/**
 * Service data structure for color-coded services (NO PRICES per POLISH_DESIGN.md)
 */
struct ServiceData {
    const char* name;
    CRGB color;
    bool isSpecial;       // Special animation for LED BRANDING
};

/**
 * Complete service offerings with colors (NO PRICES - price-relative only)
 */
static const ServiceData SERVICES_DATA[] = {
    {"CCTV SYSTEMS", COLOR_SECURITY, false},
    {"TV MOUNTING", COLOR_ENTERTAIN, false},
    {"PC REPAIR", COLOR_COMPUTER, false},
    {"NETWORK SETUP", COLOR_NETWORK, false},
    {"HOME THEATER", COLOR_ENTERTAIN, false},
    {"SOLAR POWER", COLOR_SOLAR, false},
    {"PHONE REPAIR", COLOR_MOBILE, false},
    {"DATA RECOVERY", COLOR_COMPUTER, false},
    {"SMART HOME", COLOR_SMART, false},
    {"IT SUPPORT", COLOR_COMPUTER, false},
    {"LED BRANDING", COLOR_LED_BRAND, true},
};

/**
 * Baitech website reference constant
 */
const char* BAITECH_WEBSITE = "baitech.co.ke";

/**
 * Animation timing for polish updates
 */
const uint16_t LETTER_REVEAL_MS = 600;      // Per letter in logo
const uint16_t DOMAIN_REVEAL_MS = 200;      // Per character in domain
const uint16_t THANK_YOU_HOLD_MS = 10000;   // Total thank you animation time
const uint8_t PROMO_FRAME_MARGIN = 1;       // Reduced from 3

// Legacy services list for backward compatibility
static const char* SERVICES[] = {
    "CCTV SYSTEMS",
    "TV MOUNTING",
    "PC REPAIR",
    "NETWORK SETUP",
    "HOME THEATER",
    "SOLAR POWER",
    "PHONE REPAIR",
    "DATA RECOVERY",
    "SMART HOME",
    "IT SUPPORT",
    "LED BRANDING"
};

// ============================================================================
// DEBUG CONFIGURATION
// ============================================================================

/**
 * Enable serial debug output
 */
#define DEBUG_SERIAL

/**
 * Serial baud rate for debug output
 */
#define SERIAL_BAUD_RATE 115200

// ============================================================================
// FUNCTION PROTOTYPES
// ============================================================================

/**
 * Convert XY coordinates to LED index for serpentine layout
 */
uint16_t XY(uint8_t x, uint8_t y);

/**
 * Panel-aware coordinate mapping
 */
uint16_t XY_Panel(uint8_t x, uint8_t y);

// ============================================================================
// GLOBAL LED ARRAY
// ============================================================================

extern CRGB leds[NUM_LEDS];

#endif // CONFIG_H
