import urequests
import blynklib
from machine import Pin, time_pulse_us
import network
import time

SSID = 'Airtel_satu_6657'
PASSWORD = 'air62452'
BLYNK_AUTH = "rfeCWY--vMXAELkPknjIqiMrnBaqzA7U"
GOOGLE_URL = "https://script.google.com/macros/s/AKfycbzeyxkFXLW_6Gg0ZAOdmQqw5XKNvkJfqTEd3HJuPfPcJEKvP8oL64iCogKEnYs8VvEA/exec"

TANK_HEIGHT = 22

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)
print("Connecting WiFi...")
while not wifi.isconnected():
    time.sleep(1)
print("✅ Connected:", wifi.ifconfig())

blynk = blynklib.Blynk(BLYNK_AUTH, insecure=True, port=80)

trigger = Pin(5, Pin.OUT)
echo = Pin(4, Pin.IN)
buzzer = Pin(14, Pin.OUT)
relay = Pin(13, Pin.OUT)
relay.value(1)  # Motor OFF

last_sheet_update = time.ticks_ms()
last_blynk_update = time.ticks_ms()

def measure_distance():
    trigger.off()
    time.sleep_us(2)
    trigger.on()
    time.sleep_us(10)
    trigger.off()
    try:
        duration = time_pulse_us(echo, 1, 500000)
        distance = (duration / 2) / 29.1
        return round(distance, 2)
    except:
        return -1

print("🟢 Tank Level Monitor Started...")

motor_state = False

while True:
    if not wifi.isconnected():
        wifi.connect(SSID, PASSWORD)

    distance = measure_distance()

    if distance == -1 or distance > 400:
        water_level_cm = 0
        water_level_percent = 0
        buzzer.on()
        relay.value(1)
        motor_state = False
    else:
        water_level_cm = max(0, TANK_HEIGHT - distance)
        water_level_percent = max(0, min(100, (water_level_cm / TANK_HEIGHT) * 100))

        if water_level_percent <= 8:
            buzzer.on()
            relay.value(0)
            motor_state = True
        elif water_level_percent >= 60:
            buzzer.on()
            relay.value(1)
            motor_state = False
        else:
            buzzer.off()
            relay.value(0 if motor_state else 1)

    print("💧 Water Level: {:.2f} cm | {:.2f}%".format(water_level_cm, water_level_percent))

    current_time = time.ticks_ms()

    if time.ticks_diff(current_time, last_sheet_update) >= 5000:
        try:
            response = urequests.post(GOOGLE_URL, json={
                "level_cm": "{:.2f}".format(water_level_cm),
                "level_percent": "{:.2f}".format(water_level_percent),
                "source": "tank"
            })
            print("✅ Sheets updated:", response.text)
            response.close()
        except Exception as e:
            print("❌ Sheets error:", e)
        last_sheet_update = current_time

    if time.ticks_diff(current_time, last_blynk_update) >= 2000:
        try:
            blynk.virtual_write(0, round(water_level_percent, 2))
            print("✅ Blynk updated")
        except Exception as e:
            print("❌ Blynk error:", e)
        last_blynk_update = current_time

    blynk.run()
    time.sleep(0.1)