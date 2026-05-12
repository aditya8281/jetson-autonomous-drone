# Autonomous Drone Control using Jetson and MAVLink

This project demonstrates a companion-computer UAV control pipeline using NVIDIA Jetson and Cube Orange running ArduPilot.

The Jetson communicates with the flight controller using MAVLink over USB and performs autonomous actions such as:
- mode switching
- arming
- autonomous takeoff
- altitude monitoring
- landing

The drone is monitored using Mission Planner telemetry on a ground station laptop.

---

# System Architecture

```text
Ground Station (Mission Planner)
            ↓
      Telemetry Link
            ↓
Cube Orange Flight Controller
            ↓
     MAVLink over USB
            ↓
     NVIDIA Jetson