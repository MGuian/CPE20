import serial
import json
import time
import signal


class SerialHandler:
    def __init__(self, port: str, baudrate: int = 115200):
        self.port = port
        self.baudrate = baudrate
        self.ser = None
        self.start()
    
    def start(self):
        try:
            self.ser = serial.Serial(self.port, self.baudrate, timeout=1)
            print(f"Connected to {self.port} at {self.baud. rate} baud")
        except serial.SerialException as e:
            print(f"Error opening serial port {self.port}: {e}")
            raise
    
    def read_json_line(self) -> dict:
        line = self.ser.readline().decode('utf-8').strip()
        if not line:
            return None
        try:
            return json.loads(line)
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON: {e}")
            return None
    
    def close(self):
        if self.ser is not None:
            self.ser.close()


def main():
    handler = SerialHandler('/dev/ttyUSB0')  # Adjust port as needed
    
    try:
        while True:
            data = handler.read_json_line()
            if data is not None:
                timestamp = time.time()
                log_entry = {
                    "timestamp": timestamp,
                    "data": data
                }
                print(json.dumps(log_entry))
            time.sleep(0.1)  # Small delay to prevent busy waiting
    except KeyboardInterrupt:
        print("\nReceived Ctrl+C, shutting down...")
        handler.close()
    
    # Graceful exit
    print("Serial monitor stopped.")

# Handle SIGINT
signal.signal(signal.SIGINT, lambda sig, frame: main())

if __name__ == "__main__":
    main()