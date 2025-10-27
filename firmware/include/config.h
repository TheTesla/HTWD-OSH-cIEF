#ifndef CONFIG_H
#define CONFIG_H

// Configuration settings for the Capillary Isoelectric Focusing Machine

// Define the microcontroller type
#define MICROCONTROLLER_TYPE "ATmega328P"

// Define the clock frequency
#define CLOCK_FREQUENCY 16000000UL

// Define the serial communication settings
#define SERIAL_BAUD_RATE 9600

// Define the maximum number of channels
#define MAX_CHANNELS 4

// Define the default profile settings
#define DEFAULT_PROFILE "default_profile.json"

// Define the I/O pin assignments
#define PIN_HEATER 3
#define PIN_PUMP 5
#define PIN_VALVE 6
#define PIN_SENSOR 7

// Define the timeout settings (in milliseconds)
#define TIMEOUT_DURATION 10000

#endif // CONFIG_H