# Smart Water Management

This project monitors a cylindrical water tank's level, calculates daily usage, and sends email alerts if usage exceeds the allocated limit. It uses a Raspberry Pi Pico with ultrasonic sensors, Python scripts for data processing, Google Sheets for logging, Google Apps Script for email alerts, and Blynk for mobile monitoring.

---

## Project Workflow
1. **Raspberry Pi Pico** reads tank level using ultrasonic sensors.
2. **`tanklevel.py`** collects the readings and updates the current water level.
3. **`water_usage.py`** calculates daily usage, extra usage, and charges.
4. Data is logged to **Google Sheets** using the Blynk cloud and API calls.
5. **`appscript.gs`** in Google Sheets automatically sends email alerts if extra usage is detected.
6. Blynk app displays live water level on a mobile dashboard.

---

## Files
- **`tanklevel.py`** – Reads tank level via ultrasonic sensor connected to Raspberry Pi Pico.
- **`water_usage.py`** – Calculates usage, extra usage, and charges.
- **`appscript.gs`** – Google Apps Script that checks usage data and sends email alerts.

---

## Setup

### 1. Hardware
- Raspberry Pi Pico  
- Ultrasonic sensor (HC-SR04 or similar)  
- Jumper wires & breadboard  
- Water tank

### 2. Software & Tools
- **Thonny IDE** – to upload and run Python scripts on Raspberry Pi Pico.  
- **Blynk IoT App** – to send water level data to the cloud and view live updates.  
- **Google Sheets** – for storing usage logs.  
- **Google Apps Script** – for automated email alerts.

---

## Execution

### Step 1 – Tank Level Monitoring
1. Connect the ultrasonic sensor to Raspberry Pi Pico as per pin configuration in `tanklevel.py`.
2. Open **Thonny**.
3. Upload and run `tanklevel.py` on the Pico.
4. The script will send data to Blynk and update Google Sheets via the Blynk API.

### Step 2 – Usage Calculation
1. On your PC, run `water_usage.py` (Python 3 installed).
2. This script processes the data from Google Sheets and calculates daily and extra usage.

### Step 3 – Email Alerts
1. Open your Google Sheet where the data is logged.
2. Go to **Extensions → Apps Script** and paste `appscript.gs`.
3. Set a time-based trigger to run the script daily.

### Step 4 – Mobile Monitoring
1. Install the **Blynk IoT App** on your mobile.
2. Link your Blynk project with the Pico device.
3. Add widgets to display water level.

---

## Features
- Tank level monitoring
- Daily usage calculation
- Email alerts for extra usage
- Mobile dashboard via Blynk
- Data logging in Google Sheets

---

## Screenshots
![Tank Level Data](Blynk_data.png)
![Usage Report](Googlesheet_data.png)

---

## Author
Developed by **Meharunnisa Shaik**
