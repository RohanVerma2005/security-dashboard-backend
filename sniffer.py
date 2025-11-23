import psutil
import time


class NetworkMonitor:
    def __init__(self):
        # Store the "previous" state so we can calculate the difference
        self.old_value = psutil.net_io_counters()
        self.last_time = time.time()

    def get_current_speed(self):
        """
        Calculates the upload/download speed in KB/s.
        """
        # 1. Get new stats
        new_value = psutil.net_io_counters()
        current_time = time.time()

        # 2. Calculate the difference (How many bytes changed?)
        time_diff = current_time - self.last_time
        if time_diff == 0:
            time_diff = 1  # Prevent division by zero error

        bytes_sent = new_value.bytes_sent - self.old_value.bytes_sent
        bytes_recv = new_value.bytes_recv - self.old_value.bytes_recv

        # 3. Update "old" values for the next check
        self.old_value = new_value
        self.last_time = current_time

        # 4. Convert Bytes to Kilobytes (KB)
        # dividing by 1024 converts bytes to KB.
        # dividing by time_diff gives us "per second"
        upload_speed = (bytes_sent / 1024) / time_diff
        download_speed = (bytes_recv / 1024) / time_diff

        return {
            "upload_speed_kbps": round(upload_speed, 2),
            "download_speed_kbps": round(download_speed, 2),
            "total_sent_mb": round(new_value.bytes_sent / (1024 * 1024), 2),
            "total_recv_mb": round(new_value.bytes_recv / (1024 * 1024), 2)
        }