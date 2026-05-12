from pymavlink import mavutil
import time


# ==========================================
# Connection Settings
# ==========================================

connection_string = "udp:127.0.0.1:14550"
baud_rate = 115200
takeoff_altitude = 2


# ==========================================
# Connect to Vehicle
# ==========================================

print("Connecting to vehicle...")

vehicle = mavutil.mavlink_connection(
    connection_string,
    baud=baud_rate
)

vehicle.wait_heartbeat()

print("Connected successfully")


# ==========================================
# Change Flight Mode
# ==========================================

def set_mode(mode):

    modes = vehicle.mode_mapping()

    if mode not in modes:
        raise Exception(f"{mode} mode not supported")

    mode_id = modes[mode]

    vehicle.set_mode(mode_id)

    print(f"Mode changed to {mode}")

    time.sleep(2)


# ==========================================
# Arm Vehicle
# ==========================================

def arm():

    print("Arming drone...")

    vehicle.arducopter_arm()

    vehicle.motors_armed_wait()

    print("Drone armed")

    time.sleep(2)


# ==========================================
# Takeoff
# ==========================================

def takeoff(height):

    print(f"Taking off to {height} meters")

    vehicle.mav.command_long_send(
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        height
    )

    while True:

        msg = vehicle.recv_match(
            type='GLOBAL_POSITION_INT',
            blocking=True
        )

        if msg:

            altitude = msg.relative_alt / 1000.0

            print(f"Current Altitude : {altitude:.2f} m")

            if altitude >= height * 0.95:
                print("Target altitude reached")
                break

        time.sleep(0.2)


# ==========================================
# Land
# ==========================================

def land():

    print("Landing drone...")

    set_mode("LAND")

    time.sleep(10)

    print("Drone landed")


# ==========================================
# Main Mission
# ==========================================

try:

    set_mode("GUIDED")

    arm()

    takeoff(takeoff_altitude)

    print("Hovering...")
    time.sleep(5)

    land()

    print("Mission completed")


except KeyboardInterrupt:

    print("\nMission interrupted")

    land()


except Exception as error:

    print(f"\nError : {error}")

    try:
        land()

    except:
        pass