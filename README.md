# Sign Language Translator Using AI (Smart Glove)

![Status](https://img.shields.io/badge/Status-Completed%20Prototype-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%204B-C51A4A?logo=raspberrypi&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Embedded%20AI%20%7C%20Assistive%20Tech-6F42C1)
![Milestone](https://img.shields.io/badge/Built-Diploma%203rd%20Year-blue)

> A wearable hardware-to-software assistive glove built around the Raspberry Pi 4 Model B that captures finger flexion and hand orientation in real time, interprets sign language gestures using AI, and converts them into spoken audio and text.

![Final Smart Glove Prototype](Last_Prototype.jpeg)

## Project Overview & Scope
This repository documents a Diploma (3rd-year) embedded AI project built to address the lighting and portability limitations of camera-based sign language translators through a self-contained wearable **Smart Glove**.

- **Completed:** Full wearable glove fabrication, perfboard soldering of the 5-channel voltage divider and SPI/I2C sensor bus, Raspberry Pi 4 integration, AI gesture interpretation pipeline, and real-time speech synthesis.
- **Core Capabilities:** Simultaneous 5-finger bend sensing (`MCP3208` 12-bit ADC) fused with 9-axis hand orientation tracking (`ICM-20948` IMU) to translate hand signs into spoken phrases.
- **Purpose:** Bridges hands-on embedded sensor interfacing with applied AI as a flagship Diploma final-year hardware-software build.

## Mechanical & Hardware Build
- **Wearable Chassis & Mounting:** Breathable glove housing five aligned flex sensors along each finger with a perfboard-soldered interconnect stage for strain relief and compact wiring.
- **Analog Sensing Stage:** Five flex sensors wired in 10kΩ voltage divider networks feeding a 12-bit `MCP3208` ADC over SPI.
- **Orientation & Motion Tracking:** `ICM-20948` 9-DOF IMU mounted on the back of the hand over I2C to distinguish gestures that share similar finger positions but differ in tilt or motion.
- **Control, Audio & Power:** Raspberry Pi 4 Model B handling data acquisition, AI inference, and audio output, powered untethered via a 5V portable power bank.

| Initial Prototype | Circuit Soldering & Hardware Integration |
| :---: | :---: |
| ![First Prototype](First_Prototype.jpeg) | ![Soldering Stage](Soldering.jpeg) |

## System Architecture

    [ 5x Flex Sensors ] ──► [ 10kΩ Voltage Dividers ] ──► [ MCP3208 12-bit ADC (SPI) ] ──┐
                                                                                         ▼
                                                                                [ Raspberry Pi 4B ]
                                                                                         ▲
                                                   [ ICM-20948 9-DOF IMU (I2C) ] ────────┘
                                                                                         │
                                                                                         ▼
                                                                 [ Gesture Classification & AI Pipeline ]
                                                                                         │
                                                                                         ▼
                                                                    [ Text Display & Speech Output (TTS) ]

## Bill of Materials (BOM)

| Component | Qty | Function / Role |
| :--- | :---: | :--- |
| **Raspberry Pi 4 Model B** | 1 | Edge compute unit running sensor fusion, AI inference, and TTS |
| **Flex Sensors** | 5 | Measures bend resistance across all five fingers |
| **MCP3208 (12-bit, 8-ch ADC)** | 1 | SPI analog-to-digital conversion for the five flex sensor channels |
| **ICM-20948 (9-DOF IMU)** | 1 | I2C accelerometer, gyroscope, and magnetometer for hand tilt/orientation |
| **10kΩ Fixed Resistors** | 5 | Voltage divider network converting flex resistance shifts to analog voltages |
| **Audio Output Stage (DAC / Speaker)** | 1 | Plays real-time synthesized speech output |
| **Wearable Glove & Perfboard** | 1 set | Soldered circuit integration and ergonomic sensor mounting |
| **5V Portable Power Bank & Jumper Wires** | 1 set | Untethered power supply and sensor-to-GPIO interconnects |

## Software & AI Workflow
1. **Sensor Acquisition:** Samples 5-channel 12-bit flex values over SPI (`spidev`) alongside 9-axis orientation vectors over I2C (`smbus2`) in Python 3.
2. **Preprocessing & Calibration:** Normalizes baseline open-hand and closed-fist thresholds to suppress sensor drift and noise.
3. **Gesture Interpretation:** Maps fused sensor vectors to sign labels and formats natural, readable phrases through the AI pipeline.
4. **Speech Synthesis:** Converts the translated text into spoken audio in real time using Python Text-to-Speech (TTS).

## Repository Structure

    Sign-Language-Translator-Using-AI/
    ├── First_Prototype.jpeg   # Early breadboard / proof-of-concept build
    ├── Soldering.jpeg         # Perfboard soldering and wiring stage
    ├── Last_Prototype.jpeg    # Final assembled Smart Glove prototype
    └── README.md              # Hardware specifications, BOM, and project documentation

## Contributors
- **Gottumukkala Sri Vaishnavi** ([@Sri-Vaishnavi-G](https://github.com/Sri-Vaishnavi-G)) — Hardware interfacing, sensor acquisition, AI pipeline, and documentation
- **Sri Vidya** ([@Srividya1089](https://github.com/Srividya1089)) — Hardware assembly, soldering, calibration, and system testing
