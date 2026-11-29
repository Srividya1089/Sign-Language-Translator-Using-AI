import os
import sys
import time
import spidev
import smbus
import google.generativeai as genai
from gtts import gTTS

# --- 1. CONFIGURATION ---
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Please set the GEMINI_API_KEY environment variable.")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# SETTINGS
STABILITY_THRESHOLD = 80   # Allowed sensor variance while holding a sign
STABILITY_TIME = 1.5       # Seconds hand must stay still to trigger inference
SILENCE_REPEATS = True     # Prevents repeating the same phrase while held

# --- 2. HARDWARE SETUP ---

# SPI (MCP3208 ADC for Flex Sensors)
spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1350000

# I2C (ICM-20948 IMU)
IMU_ADDR = 0x68
PWR_MGMT_1 = 0x06
ACCEL_XOUT_H = 0x2D


def init_imu(retries=3):
    bus = smbus.SMBus(1)
    for _ in range(retries):
        try:
            bus.write_byte_data(IMU_ADDR, PWR_MGMT_1, 0x00)
            time.sleep(0.1)
            return bus
        except IOError:
            time.sleep(0.5)
    return None


bus = init_imu()

# --- 3. FUNCTIONS ---


def read_sensors():
    # Read 5 flex sensor channels over SPI
    flex = []
    for ch in range(5):
        adc = spi.xfer2([1, (8 + ch) << 4, 0])
        val = ((adc[1] & 3) << 8) + adc[2]
        flex.append(val)

    flex[3] = 900  # Calibration fallback for ring finger channel

    # Read 3-axis accelerometer over I2C
    if bus:
        try:
            def read_word(reg):
                h = bus.read_byte_data(IMU_ADDR, reg)
                l = bus.read_byte_data(IMU_ADDR, reg + 1)
                v = (h << 8) + l
                return -((65535 - v) + 1) if v >= 0x8000 else v

            acc = [
                read_word(ACCEL_XOUT_H),
                read_word(ACCEL_XOUT_H + 2),
                read_word(ACCEL_XOUT_H + 4),
            ]
        except Exception:
            acc = [0, 0, 0]
    else:
        acc = [0, 0, 0]

    return flex, acc


def speak(text):
    print(f"🗣️ Speaking: {text}")
    try:
        tts = gTTS(text=text, lang="en")
        tts.save("/tmp/speech.mp3")
        os.system("mpg321 -q -g 100 /tmp/speech.mp3")
    except Exception as e:
        print(f"Audio Error: {e}")


# --- 4. MAIN LOOP ---


def main():
    print("--- STARTING AUTO-MODE ---")
    speak("System Ready. Waiting for gesture.")

    last_flex = [0, 0, 0, 0, 0]
    stable_start_time = None
    triggered = False
    last_spoken_phrase = ""

    while True:
        # 1. Read current sensor values
        curr_flex, curr_acc = read_sensors()

        # 2. Check hand stability against previous reading
        diff = sum(abs(curr_flex[i] - last_flex[i]) for i in range(5))

        if diff < STABILITY_THRESHOLD:
            # Hand is still
            if stable_start_time is None:
                stable_start_time = time.time()

            # Trigger AI if held steady long enough
            elif (time.time() - stable_start_time) > STABILITY_TIME and not triggered:
                print(f"\n✋ Stable Gesture Detected! (Data: {curr_flex})")
                os.system("mpg321 -q -g 50 /usr/share/sounds/alsa/Front_Center.wav")

                prompt = (
                    "You are a sign language translator. "
                    f"Flex: {curr_flex}. Accel: {curr_acc}. "
                    "Identify the gesture. Return ONLY the phrase."
                )

                try:
                    response = model.generate_content(prompt)
                    phrase = response.text.strip()

                    if phrase != last_spoken_phrase or not SILENCE_REPEATS:
                        print(f"--> Detected: {phrase}")
                        speak(phrase)
                        last_spoken_phrase = phrase
                    else:
                        print(f"--> Ignored repeat: {phrase}")
                except Exception as e:
                    print(f"AI Error: {e}")

                triggered = True  # Wait until hand moves before re-triggering
        else:
            # Hand is moving
            stable_start_time = None
            triggered = False

        last_flex = curr_flex
        time.sleep(0.1)


if __name__ == "__main__":
    main()
