# Thermal Wearables: Closed-Loop PID Control

**Embedded Systems | Control Theory | Technical Apparel**

This project implements a robust real-time PID control system for machine-knit thermal wearables. It bridges the gap between soft textile heaters and precise thermal regulation, enabling wearable applications that require stable temperature maintenance against environmental disturbances.

## Technical Architecure

- **Hardware**:
  - **Microcontroller**: Arduino / ESP32 based control unit.
  - **Power Stage**: MOSFET-based PWM switching for resistive heating elements.
  - **Sensing**: Integrated thermistors/RTDs embedded within the knit structure.

- **Control Logic**:
  - **PID Algorithm**: Tuned Proportional-Integral-Derivative controller running at 10Hz.
  - **Safety**: Hardware and software thermal run-away protection.
  - **Telemetry**: Real-time serial data streaming for loop tuning and validation.

## Repository Contents

- `/firmware`: C++ source code for the PID controller.
- `/interface`: Python-based GUI for real-time potting and setpoint adjustment.
- `/hardware`: Schematics for the power control PCB.

## Performance
The system achieves a steady-state error of < 0.5°C with a rise time of under 30 seconds for a 10°C step change.

---
*Part of the Computational Textiles portfolio.*
