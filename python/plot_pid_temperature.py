import serial
import time
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import argparse
import os

# Configuration
SERIAL_PORT = '/dev/tty.usbmodem14101' # Update with your port
BAUD_RATE = 9600
OUTPUT_DIR = "./outputs/"

# Data storage
times = []
temps = []
setpoints = []

def parse_line(line):
    try:
        parts = line.decode('utf-8').strip().split(',')
        # Expect: time_s, temp_c, setpoint_c, pwm
        if len(parts) >= 3:
            return float(parts[0]), float(parts[1]), float(parts[2])
    except:
        pass
    return None, None, None

def animate(i, ser):
    if ser.in_waiting:
        line = ser.readline()
        t, temp, sp = parse_line(line)
        if t is not None:
            times.append(t)
            temps.append(temp)
            setpoints.append(sp)
            
            # Keep window manageable
            if len(times) > 100:
                times.pop(0)
                temps.pop(0)
                setpoints.pop(0)
                
            ax.clear()
            ax.plot(times, temps, label='Temperature (°C)', color='red')
            ax.plot(times, setpoints, label='Setpoint (°C)', color='green', linestyle='--')
            ax.set_ylim(20, 50)
            ax.set_xlabel('Time (s)')
            ax.set_ylabel('Temperature (°C)')
            ax.set_title('Real-time PID Temperature Control')
            ax.legend(loc='lower right')
            ax.grid(True)

def main():
    parser = argparse.ArgumentParser(description='Plot PID Temperature Data')
    parser.add_argument('--mode', choices=['serial', 'file'], default='serial', help='Read from serial or CSV file')
    parser.add_argument('--file', help='Path to CSV file if mode is file')
    args = parser.parse_args()

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    if args.mode == 'serial':
        print(f"Connecting to {SERIAL_PORT}...")
        try:
            ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
            time.sleep(2) # Wait for reset
        except serial.SerialException:
            print(f"Could not open port {SERIAL_PORT}. Using Mock Data mode for demo.")
            class MockSerial:
                def __init__(self): self.start = time.time(); self.in_waiting=True
                def readline(self):
                    elapsed = time.time() - self.start
                    # Simulate simple heating curve
                    val = 25 + (38-25)*(1 - 2.718**(-elapsed/5)) 
                    return f"{elapsed:.2f},{val:.2f},38.0,100\n".encode()
            ser = MockSerial()

        global fig, ax
        fig, ax = plt.subplots()
        ani = animation.FuncAnimation(fig, animate, fargs=(ser,), interval=100)
        plt.show()
        
        # Save on exit
        fig.savefig(os.path.join(OUTPUT_DIR, f"pid_plot_{int(time.time())}.png"))

    else:
        # File mode implementation omitted for brevity, focusing on live
        print("File mode not fully implemented in this preview.")

if __name__ == '__main__':
    main()
