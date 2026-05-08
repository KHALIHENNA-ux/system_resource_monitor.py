import psutil
import time

THRESHOLD = 80  # Percentage to start warning

def monitor_system():
    print(f"--- Monitoring Started (Threshold: {THRESHOLD}%) ---")
    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            
            if ram > THRESHOLD:
                print(f"⚠️ ALERT! High RAM usage: {ram}%")
                procs = sorted(psutil.process_iter(['name', 'memory_info']), 
                               key=lambda x: x.info['memory_info'].rss, reverse=True)
                top_proc = procs[0].info['name']
                print(f"Top consumer is: {top_proc}")
            else:
                print(f"System OK - CPU: {cpu}% | RAM: {ram}%")
            
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

if __name__ == '__main__':
    monitor_system()
