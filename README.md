# Sign Language Translator Using AI (Smart Glove)

![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%204B-C51A4A?logo=raspberrypi&logoColor=white)
![Language](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Embedded%20AI%20%7C%20Assistive%20Tech-00979D)

> A wearable hardware-to-software assistive glove that captures finger flexion and hand orientation in real time, interprets sign language gestures using AI, and converts them into spoken audio and text.

![Final Smart Glove Prototype](Last_Prototype.jpeg)

## Overview
Camera-based sign language translators often break down under poor lighting or restricted angles. This project implements a portable, wearable **Sign-Language-to-Speech Smart Glove** powered by a Raspberry Pi 4 Model B. By fusing five analog flex sensors with a 9-DOF inertial measurement unit (IMU), the glove captures both static finger postures and hand orientation to produce real-time speech output.

## Build Progression

| Initial Prototype | Circuit Soldering & Hardware Integration |
| :---: | :---: |
| ![First Prototype](First_Prototype.jpeg) | ![Soldering Stage](Soldering.jpeg) |

## System Architecture

    [ 5x Flex Sensors ] ──► [ Voltage Dividers ] ──► [ MCP3208 12-bit ADC (SPI) ] ──┐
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

## Hardware Stack

| Component | Qty | Interface / Role |
| :--- | :---: | :--- |
| **Raspberry Pi 4 Model B** | 1 | Edge compute unit running sensor fusion, AI inference, and TTS |
| **Flex Sensors** | 5 | Measures bend resistance across all five fingers |
| **MCP3208 (12-bit, 8-ch ADC)** | 1 | SPI analog-to-digital conversion for the five flex sensor channels |
| **ICM-20948 (9-DOF IMU)** | 1 | I2C accelerometer, gyroscope, and magnetometer for hand tilt/orientation |
| **Fixed Resistors (Voltage Dividers)** | 5 | Converts flex sensor resistance shifts into readable analog voltages |
| **Wearable Glove & Perfboard** | 1 set | Soldered circuit integration and ergonomic sensor mounting |
| **Portable Power Supply** | 1 | Untethered 5V power for mobile operation |

## Software & AI Pipeline
1. **Sensor Acquisition:** Samples 5-channel 12-bit flex values over SPI (`MCP3208`) alongside 9-axis orientation vectors over I2C (`ICM-20948`).
2. **Preprocessing & Calibration:** Normalizes baseline open-hand and closed-fist thresholds to suppress sensor drift and noise.
3. **Gesture Interpretation:** Maps fused sensor readings to sign labels and formats readable output text.
4. **Speech Synthesis:** Speaks the translated phrase aloud in real time using Python Text-to-Speech (TTS).

## Repository Structure

    Sign-Language-Translator-Using-AI/
    ├── First_Prototype.jpeg   # Early breadboard / proof-of-concept build
    ├── Soldering.jpeg         # Perfboard soldering and wiring stage
    ├── Last_Prototype.jpeg    # Final assembled Smart Glove prototype
    └── README.md              # System architecture, hardware stack, and documentation

## Contributors
- **Gottumukkala Sri Vaishnavi** ([@Sri-Vaishnavi-G](https://github.com/Sri-Vaishnavi-G)) — Hardware interfacing, sensor acquisition, AI pipeline, and documentation
- **Sri Vidya** ([@Srividya1089](https://github.com/Srividya1089)) — Hardware assembly, soldering, calibration, and system testing
