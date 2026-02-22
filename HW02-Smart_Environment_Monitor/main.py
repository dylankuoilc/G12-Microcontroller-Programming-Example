"""
HW02: Smart Sentinel - Example Solution
Author: Gemini Agent
Date: 2026.01.05

Description:
This program demonstrates 3 levels of complexity for the Smart Environment Monitor.
Change the `CURRENT_LEVEL` variable to switch between modes.

Dependencies:
- machine (standard)
- time (standard)
- lcd_api.py (Required)
- esp8266_i2c_lcd.py (Required - or similar i2c_lcd library)

Hardware Connection (Example):
- Light Sensor (LDR): pin 34 (Analog Input)
- I2C SDA: pin 21
- I2C SCL: pin 22
"""

from machine import Pin, ADC, SoftI2C
import time

# ==========================================
# USER SETTINGS (CHANGE THIS!)
# ==========================================
# Level 1: Apprentice (Basic Value Display)
# Level 2: Engineer (Value + Status Logic)
# Level 3: Hacker (Visual Bar / Advanced)
CURRENT_LEVEL = 3 

SENSOR_PIN = 34
I2C_SDA = 21
I2C_SCL = 22

# ==========================================
# DRIVERS & SETUP
# ==========================================

# Initialize Sensor
try:
    sensor = ADC(Pin(SENSOR_PIN))
    sensor.atten(ADC.ATTN_11DB) # Full range: 0-3.3V (0-4095)
except Exception as e:
    print(" Sensor Init Error:", e)

# Initialize LCD
# Note: You need 'esp8266_i2c_lcd.py' and 'lcd_api.py' uploaded to your board
lcd = None
try:
    from esp8266_i2c_lcd import I2cLcd
    i2c = SoftI2C(scl=Pin(I2C_SCL), sda=Pin(I2C_SDA), freq=100000)
    lcd = I2cLcd(i2c, 0x27, 2, 16) # Address 0x27, 2 rows, 16 cols
    print("LCD Initialized")
except ImportError:
    print("❌ ERROR: Missing LCD libraries!")
    print("Please upload 'lcd_api.py' and 'esp8266_i2c_lcd.py' to your board.")
except Exception as e:
    print("LCD Init Error:", e)

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def splash_screen():
    """Shows the startup screen [Must have]"""
    if not lcd: return
    lcd.clear()
    lcd.putstr("Smart Sentinel\n")
    lcd.putstr("By: Dylan") # Replace with your name
    time.sleep(2)
    lcd.clear()

def get_sensor_value():
    """Reads and smooths sensor value"""
    # Simple average for stability
    total = 0
    for _ in range(5):
        total += sensor.read()
        time.sleep(0.01)
    return int(total / 5)

# ==========================================
# LEVEL LOGIC
# ==========================================

def run_level_1(val):
    """
    Level 1: The Apprentice
    Goal: Honestly display data.
    """
    if not lcd: 
        print(f"[L1] Value: {val}")
        return

    lcd.move_to(0, 0)
    lcd.putstr("Light Level:    ") # Spaces to clear old text
    
    lcd.move_to(0, 1)
    lcd.putstr(f"Val: {val}      ")

def run_level_2(val):
    """
    Level 2: The Engineer
    Goal: Interpret data for the user.
    """
    status = "Normal"
    if val > 3000:
        status = "Too Bright!"
    elif val < 500:
        status = "Too Dark!"
    else:
        status = "Good Light"

    if not lcd:
        print(f"[L2] Val: {val} | Status: {status}")
        return

    lcd.move_to(0, 0)
    lcd.putstr(f"Val: {val}      ")
    
    lcd.move_to(0, 1)
    lcd.putstr(f"{status:<16}") # Force clear rest of line

def run_level_3(val):
    """
    Level 3: The Hacker
    Goal: Visual representation (Progress Bar).
    """
    # Map 0-4095 to 0-16 blocks
    # 4095 / 16 ~= 256
    num_blocks = int(val / 256)
    if num_blocks > 16: num_blocks = 16
    
    bar_graph = "#" * num_blocks
    
    # Blink alarm if too high (simple non-blocking check could go here)
    if val > 3800:
        lcd.backlight_off()
        time.sleep(0.1)
        lcd.backlight_on()

    if not lcd:
        print(f"[L3] [{bar_graph:<16}] {val}")
        return

    lcd.move_to(0, 0)
    lcd.putstr(f"Light: {val}   ")
    
    lcd.move_to(0, 1)
    lcd.putstr(f"{bar_graph:<16}") # Pad with spaces

# ==========================================
# MAIN LOOP
# ==========================================

def main():
    splash_screen()
    
    print(f"Starting Smart Sentinel - Level {CURRENT_LEVEL}")
    
    while True:
        val = get_sensor_value()
        
        if CURRENT_LEVEL == 1:
            run_level_1(val)
        elif CURRENT_LEVEL == 2:
            run_level_2(val)
        elif CURRENT_LEVEL == 3:
            run_level_3(val)
            
        time.sleep(0.2) # Update rate

if __name__ == "__main__":
    main()
