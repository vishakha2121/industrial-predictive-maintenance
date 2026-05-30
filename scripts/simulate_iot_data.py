#!/usr/bin/env python3
"""
IoT Data Simulation Script
Generates synthetic sensor data and sends to API
"""

import requests
import json
import time
import random
import argparse
from datetime import datetime
import sys

# Colors for output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'

def generate_sensor_reading(machine_id, cycle=0):
    """Generate a single sensor reading with degradation"""
    
    # Base values
    base_temp = 75.0
    base_vib = 0.3
    base_pressure = 101.3
    base_rpm = 1500.0
    
    # Degradation effect (increases over time)
    degradation = min(1.0, cycle / 5000)
    
    # Add noise and degradation
    temperature = base_temp + random.gauss(0, 1) + (degradation * 10)
    vibration = base_vib + random.gauss(0, 0.05) + (degradation * 0.5)
    pressure = base_pressure + random.gauss(0, 0.5) - (degradation * 2)
    rpm = base_rpm + random.gauss(0, 20) + (degradation * 50)
    
    # Ensure values are within realistic ranges
    temperature = max(60, min(120, temperature))
    vibration = max(0.1, min(5.0, vibration))
    pressure = max(90, min(110, pressure))
    rpm = max(1000, min(3000, rpm))
    
    # Calculate health score
    temp_score = max(0, 100 - abs(temperature - 75) * 2)
    vib_score = max(0, 100 - vibration * 20)
    pressure_score = max(0, 100 - abs(pressure - 101.3) * 5)
    rpm_score = max(0, 100 - abs(rpm - 1500) / 15)
    
    health = (temp_score * 0.3 + vib_score * 0.4 + pressure_score * 0.2 + rpm_score * 0.1)
    
    return {
        "machine_id": machine_id,
        "timestamp": datetime.now().isoformat(),
        "cycle": cycle,
        "temperature": round(temperature, 2),
        "vibration": round(vibration, 3),
        "pressure": round(pressure, 2),
        "rpm": round(rpm, 0),
        "health_score": round(health, 2)
    }

def send_to_api(data, api_url="http://localhost:8000/api/v1/predict"):
    """Send sensor data to prediction API"""
    try:
        payload = {
            "machine_id": data["machine_id"],
            "sensor_data": {
                "temperature": data["temperature"],
                "vibration": data["vibration"],
                "pressure": data["pressure"],
                "rpm": data["rpm"]
            },
            "timestamp": data["timestamp"],
            "save_to_db": True
        }
        
        response = requests.post(api_url, json=payload, timeout=5)
        
        if response.status_code == 200:
            result = response.json()
            print(f"{Colors.GREEN}✓ Data sent successfully{Colors.END}")
            print(f"  Failure Probability: {result.get('failure_probability', 0)*100:.1f}%")
            print(f"  Risk Level: {result.get('risk_level', 'UNKNOWN')}")
            return True
        else:
            print(f"{Colors.RED}✗ API Error: {response.status_code}{Colors.END}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"{Colors.RED}✗ Cannot connect to API. Is the backend running?{Colors.END}")
        return False
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.END}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Simulate IoT sensor data')
    parser.add_argument('--machine', default='SIM-001', help='Machine ID')
    parser.add_argument('--interval', type=float, default=1.0, help='Interval between readings (seconds)')
    parser.add_argument('--cycles', type=int, default=100, help='Number of cycles to simulate')
    parser.add_argument('--api', default='http://localhost:8000/api/v1/predict', help='API endpoint')
    
    args = parser.parse_args()
    
    print(f"{Colors.HEADER}")
    print("=" * 50)
    print("  IoT Data Simulation")
    print("=" * 50)
    print(f"{Colors.END}")
    print(f"Machine ID: {args.machine}")
    print(f"Interval: {args.interval} seconds")
    print(f"Cycles: {args.cycles}")
    print(f"API: {args.api}")
    print("-" * 50)
    
    success_count = 0
    
    for cycle in range(1, args.cycles + 1):
        # Generate reading
        reading = generate_sensor_reading(args.machine, cycle)
        
        # Display reading
        print(f"\n{Colors.BLUE}[Cycle {cycle}/{args.cycles}]{Colors.END}")
        print(f"  Temp: {reading['temperature']}°C | Vib: {reading['vibration']} mm/s")
        print(f"  Pressure: {reading['pressure']} PSI | RPM: {reading['rpm']}")
        print(f"  Health: {reading['health_score']}%")
        
        # Send to API
        if send_to_api(reading, args.api):
            success_count += 1
        
        # Wait for next cycle
        if cycle < args.cycles:
            time.sleep(args.interval)
    
    # Summary
    print(f"\n{Colors.HEADER}{'='*50}{Colors.END}")
    print(f"Simulation Complete!")
    print(f"Success Rate: {success_count}/{args.cycles} ({success_count/args.cycles*100:.1f}%)")
    print(f"{Colors.HEADER}{'='*50}{Colors.END}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Simulation stopped by user{Colors.END}")
        sys.exit(0)