import psutil
import time

class TrafficMonitor:
    def __init__(self):
        self.last = psutil.net_io_counters()
        self.last_time = time.time()

    def get_speed(self):
        current = psutil.net_io_counters()
        current_time = time.time()

        sent = current.bytes_sent - self.last.bytes_sent
        recv = current.bytes_recv - self.last.bytes_recv

        elapsed = current_time - self.last_time

        self.last = current
        self.last_time = current_time

        return {
            "upload_kb": round((sent / 1024) / elapsed, 2),
            "download_kb": round((recv / 1024) / elapsed, 2)
        }