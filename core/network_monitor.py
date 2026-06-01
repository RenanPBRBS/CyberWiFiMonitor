import psutil
import time


class NetworkMonitor:

    def __init__(self):
        self.last_sent = psutil.net_io_counters().bytes_sent
        self.last_recv = psutil.net_io_counters().bytes_recv
        self.last_time = time.time()

        self.upload_speed = 0
        self.download_speed = 0

    def update(self):

        current = psutil.net_io_counters()

        now = time.time()

        elapsed = now - self.last_time

        if elapsed <= 0:
            return

        self.upload_speed = (
            current.bytes_sent - self.last_sent
        ) / elapsed

        self.download_speed = (
            current.bytes_recv - self.last_recv
        ) / elapsed

        self.last_sent = current.bytes_sent
        self.last_recv = current.bytes_recv
        self.last_time = now

    def format_speed(self, value):

        if value > 1024 * 1024:
            return f"{value / (1024 * 1024):.2f} MB/s"

        if value > 1024:
            return f"{value / 1024:.2f} KB/s"

        return f"{value:.0f} B/s"