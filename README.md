# Thermal Wearables: PID Temperature Control

This repository places the control firmware and analysis tools used for my "Thermal Wearables" portfolio project. It provides a closed-loop PID control system for knitted resistive heaters using an Arduino back-end and a Python front-end for real-time visualization.

**Note:** This repository focuses on the *control logic* and *system integration*. To protect ongoing research and pre-publication work, specific conductive yarn routing patterns and heater topologies are not included.

## Features
- **Arduino Firmware:** Implements a PID control loop with safety cutoffs, anti-windup (basic), and serial telemetry.
- **Python Dashboard:** Real-time plotting of temperature vs. setpoint to tune PID gains ($K_p, K_i, K_d$).
- **Safety First:** Hard-coded maximum temperature bounds to prevent overheating during testing.

## Hardware Setup
The code assumes a standard MOSFET low-side driver setup:
- **Microcontroller:** Arduino Uno / Nano (or compatible).
- **Heater Driver:** Logic-level MOSFET (e.g., IRLB8721) connected to `PWM_PIN` (Pin 3).
- **Temperature Sensor:** NTC Thermistor or compatible analog sensor connected to `SENSOR_PIN` (A0).
- **Power Supply:** External supply appropriate for your heater resistance (common grounds with Arduino).

### Wiring Overview
| Component | Pin | Note |
| :--- | :--- | :--- |
| Heater (+) | PSU (+) | Direct connection |
| Heater (-) | MOSFET Drain | Switched ground |
| MOSFET Gate| Pin 3 (PWM) | Via resistor protection |
| MOSFET Source| Ground | Common ground |
| Sensor Vout| Pin A0 | Voltage divider output |

## usage

### 1. Flash Firmware
1. Open `arduino/pid_temperature_control.ino` in the Arduino IDE.
2. Adjust `SETPOINT_C` and PID constants (`MATCH_KP`, `MATCH_KI`, `MATCH_KD`) for your thermal load.
3. **Important:** Calibrate `readTemperature()` in the code to match your specific sensor curve.
4. Upload to your board.

### 2. Run Python Plotter
Ensure you have Python installed, then install dependencies:
```bash
pip install -r python/requirements.txt
```

Run the plotter:
```bash
python python/plot_pid_temperature.py
```
*Note: You may need to edit `SERIAL_PORT` in the script to match your system (e.g., `COM3` or `/dev/tty.usbmodem...`).*

## PID Tuning
- **Overshoot?** Reduce $K_p$, increase $K_d$.
- **Slow to heat?** Increase $K_p$.
- **Steady-state error?** Increase $K_i$ (carefully).

## Safety Warning
*   **Thermal Runaway:** Always have a hardware power switch accessible.
*   **Skin Safety:** Do not wear prototypes directly on skin during initial tuning. Safe tunable limits are enforced in software (`MAX_TEMP_C`), but hardware failures can occur.

## License
MIT License. See [LICENSE](LICENSE) file.
