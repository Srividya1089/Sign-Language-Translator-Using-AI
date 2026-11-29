# Sign Language Translator Using AI (Smart Glove)

![Status](https://img.shields.io/badge/Status-Completed%20Prototype-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%204B-C51A4A?logo=raspberrypi&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-Embedded%20AI%20%7C%20Assistive%20Tech-6F42C1)
![Milestone](https://img.shields.io/badge/Built-Diploma%203rd%20Year-blue)

> A portable, wearable hardware-to-software assistive glove built around the Raspberry Pi 4 Model B that fuses 5-finger flex sensing with 9-DOF IMU orientation tracking to translate sign language gestures into real-time text and spoken audio.

![Final Smart Glove Prototype](Last_Prototype.jpeg)

## Project Overview & Scope
Camera-based sign language translators struggle with ambient lighting, background clutter, and portability, while conventional microcontroller gloves are typically limited to static text output with small, rigid vocabularies. This Diploma 3rd-year project bridges that gap with a self-contained **Smart Glove** combining embedded sensor acquisition, AI gesture interpretation, and live speech synthesis.

- **Completed:** Wearable glove assembly, perfboard soldering of the 5-channel voltage divider and SPI/I²C/I²S buses, Raspberry Pi 4B integration, stability-gated Gemini AI inference pipeline (`src/main.py`), and real-time audio output.
- **Measured Performance:** Achieved **85–95% recognition accuracy** (subject to glove fit and calibration) with a **~1–2 second** end-to-end latency from gesture hold to spoken audio.
- **Purpose:** Bridges hands-on embedded hardware interfacing with applied generative AI as a flagship Diploma final-year build.

## Mechanical & Hardware Build
- **Wearable Chassis & Mounting:** Breathable stretchable glove housing five 4.5-inch flex sensors (one per finger) secured with Velcro, routed to a perfboard-soldered interconnect board for compact wiring and strain relief.
- **Analog Sensing Stage:** Five flex sensors wired in individual 10 kΩ voltage divider circuits feeding an 8-channel, 12-bit `MCP3208` ADC over SPI.
- **Orientation & Motion Tracking:** `ICM-20948` 9-DOF IMU (3-axis accelerometer, gyroscope, and magnetometer) over I²C to separate gestures that share similar finger bend profiles (e.g., `"A"` vs. `"S"`).
- **Audio & Power Stage:** `MAX98357A` I²S Class-D mono amplifier (3.2W) driving a 4Ω 3W mini speaker (200 Hz–15 kHz, 85–90 dB)—with 3.5 mm AUX speaker fallback—powered untethered by a 5V / 3A USB-C power bank with thermal heat sinks.

| Initial Prototype | Circuit Soldering & Hardware Integration |
| :---: | :---: |
| ![First Prototype](First_Prototype.jpeg) | ![Soldering Stage](Soldering.jpeg) |

## System Architecture

    [ 5x Flex Sensors ] ──► [ 10kΩ Voltage Dividers ] ──► [ MCP3208 12-bit ADC (SPI) ] ──┐
                                                                                         ▼
                                                                           [ Raspberry Pi 4B (4GB) ]
                                                                                         ▲
                                                   [ ICM-20948 9-DOF IMU (I2C) ] ────────┘
                                                                                         │
                                                                                         ▼
                                                       [ Stability Gating + Gemini AI Inference ]
                                                                                         │
                                                                                         ▼
                                                     [ Terminal Text + gTTS Audio (I2S DAC / AUX) ]

## Bill of Materials (BOM)

| Component | Qty | Specification / Role |
| :--- | :---: | :--- |
| **Raspberry Pi 4 Model B** | 1 | Quad-core ARM Cortex-A72 (4GB RAM, 64-bit Bookworm OS) |
| **Flex Sensors** | 5 | 4.5-inch resistive bend sensors (0–180°, one per finger) |
| **MCP3208 ADC** | 1 | 12-bit, 8-channel SPI analog-to-digital converter |
| **ICM-20948 IMU** | 1 | 9-DOF I²C motion sensor (accelerometer, gyro, magnetometer) |
| **MAX98357A I²S Amplifier** | 1 | Class-D digital audio amplifier (3.2W) for I²S speaker drive |
| **Mini Speaker / AUX Speaker** | 1 | 4Ω, 3W speaker (200 Hz–15 kHz) for spoken audio output |
| **10 kΩ Fixed Resistors** | 5 | Voltage divider network for flex sensor conditioning |
| **Perfboard, Glove & Velcro** | 1 set | Soldered circuit base, wearable mounting, and cable management |
| **5V / 3A USB-C Power Bank & 32GB microSD** | 1 set | Untethered power supply, OS storage, and cooling heat sinks |

## Hardware Pin Mapping

### Flex Sensors → MCP3208 ADC
| Finger | MCP3208 Channel | Circuit Stage |
| :--- | :---: | :--- |
| Thumb / Index / Middle / Ring / Pinky | `CH0` – `CH4` | 10 kΩ voltage divider per channel |

### Raspberry Pi 4B GPIO Connections
| Module | Module Pin | Raspberry Pi GPIO | Physical Pin | Protocol / Function |
| :--- | :---: | :---: | :---: | :--- |
| **MCP3208** | `VCC` / `VREF` | `3.3V` | 1 or 17 | Power & ADC reference voltage |
| **MCP3208** | `CLK` | `GPIO 11 (SCLK)` | 23 | SPI Serial Clock |
| **MCP3208** | `DOUT` | `GPIO 9 (MISO)` | 21 | SPI Data (ADC → Pi) |
| **MCP3208** | `DIN` | `GPIO 10 (MOSI)` | 19 | SPI Data (Pi → ADC) |
| **MCP3208** | `CS/SHDN` | `GPIO 8 (CE0)` | 24 | SPI Chip Select |
| **ICM-20948** | `VCC` | `3.3V` | 1 or 17 | IMU power rail |
| **ICM-20948** | `SCLK` | `GPIO 3 (SCL)` | 5 | I²C Serial Clock |
| **ICM-20948** | `SDI` | `GPIO 2 (SDA)` | 3 | I²C Serial Data |
| **MAX98357A** | `VCC` | `5V` | 2 or 4 | Class-D amplifier power rail |
| **MAX98357A** | `BCLK` | `GPIO 18 (PCM_CLK)` | 12 | I²S Bit Clock |
| **MAX98357A** | `LRCLK` | `GPIO 19 (PCM_FS)` | 35 | I²S Frame / Word Select |
| **MAX98357A** | `DIN` | `GPIO 20 (PCM_DIN)` | 38 | I²S Digital Audio Data |
| **All Modules** | `GND` | `GND` | Common | Shared ground reference |

## Software & AI Workflow
1. **Sensor Acquisition:** Samples 5-channel 12-bit flex values over SPI (`spidev` at 1.35 MHz) alongside 3-axis accelerometer readings over I²C (`smbus` at `0x68`).
2. **Stability Gating & Repeat Suppression:** Computes frame-to-frame flex delta at 10 Hz (`STABILITY_THRESHOLD = 80`). Only triggers inference once a gesture is held steady for **1.5 seconds**, plays an audio cue, and suppresses duplicate speech while the same sign remains held.
3. **AI Gesture Classification:** Dispatches the fused flex + accelerometer vector to the **Google Gemini API (`gemini-1.5-flash`)** to resolve the corresponding sign phrase.
4. **Speech Synthesis:** Converts the returned phrase into speech via `gTTS` and plays it out immediately through `mpg321` / ALSA.

## Experimental Results

### Sample Calibrated Outputs
| Gesture | Flex Sensor Values (`A0–A4`) | IMU Orientation | Classified Sign | Audio Output |
| :--- | :---: | :---: | :---: | :---: |
| Closed Fist | `870, 860, 880, 890, 870` | Roll: `0°`, Pitch: `0°` | `"A"` | `"A"` (spoken) |
| Flat Hand | `400, 410, 420, 430, 440` | Roll: `5°`, Pitch: `2°` | `"B"` | `"B"` (spoken) |
| Thumb Up | `920, 600, 600, 610, 620` | Roll: `-20°`, Pitch: `15°` | `"Yes"` | `"Yes"` (spoken) |
| Two Fingers | `430, 440, 870, 880, 890` | Roll: `10°`, Pitch: `-5°` | `"V"` | `"V"` (spoken) |

### Live Terminal Output Capture

    Thinking... (Data: [970, 985, 982, 900, 988])
    --> Detected: Hello
    Speaking: 'Hello'
    Ready for next gesture...

    Sensors: [988, 982, 982, 900, 987] | Accel: [0, 0, 0]
    Thinking... (Data: [988, 982, 982, 900, 987])
    --> Detected: OK
    Speaking: 'OK'

## Setup & Usage
1. Enable **SPI** and **I²C** via `sudo raspi-config` → **Interface Options**.
2. Install required packages on Raspberry Pi OS (64-bit):

       sudo apt install mpg321 python3-smbus
       pip install spidev google-generativeai gTTS

3. Export your Gemini API key and launch auto-mode:

       export GEMINI_API_KEY="your_api_key_here"
       python3 src/main.py

## Known Limitations & Future Scope
- **Form Factor:** Mounting a full-sized Raspberry Pi 4B on the hand adds bulk; migrating to an **ESP32** or **Raspberry Pi Zero 2W** with a custom flexible PCB / e-textile layout would make the wearable significantly lighter.
- **Network Latency:** Cloud-based Gemini API and `gTTS` calls introduce a 1–2 s delay tied to Wi-Fi speed; deploying a lightweight quantized on-device TinyML / TensorFlow Lite model would enable offline, sub-second inference.
- **Multi-Word Expansion:** Adding continuous gesture segmentation, bidirectional speech-to-sign feedback, and regional datasets (ISL / ASL / BSL) is planned for future iterations.

## Repository Structure

    Sign-Language-Translator-Using-AI/
    ├── src/
    │   └── main.py                 # Sensor acquisition, stability gating, Gemini AI, and TTS
    ├── First_Prototype.jpeg        # Early breadboard / proof-of-concept build
    ├── Soldering.jpeg              # Perfboard soldering and wiring stage
    ├── Last_Prototype.jpeg         # Final assembled Smart Glove prototype
    └── README.md                   # Architecture, GPIO pinouts, BOM, and test results

> Complete academic report and presentation slides are available upon request.

## Contributors
- **Gottumukkala Sri Vaishnavi** ([@Sri-Vaishnavi-G](https://github.com/Sri-Vaishnavi-G)) — Hardware interfacing, sensor acquisition, AI pipeline, and documentation
- **Varikuppala Srividya** ([@Srividya1089](https://github.com/Srividya1089)) — Hardware assembly, soldering, calibration, and system testing
