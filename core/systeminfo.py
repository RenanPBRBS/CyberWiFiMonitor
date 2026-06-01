import platform
import psutil
from datetime import datetime


class SystemInfo:

    @staticmethod
    def get_cpu_usage():

        try:
            return psutil.cpu_percent(interval=1)
        except:
            return 0

    @staticmethod
    def get_ram_usage():

        try:

            ram = psutil.virtual_memory()

            return {
                "percent": ram.percent,
                "used_gb": round(ram.used / (1024 ** 3), 2),
                "total_gb": round(ram.total / (1024 ** 3), 2)
            }

        except:

            return {
                "percent": 0,
                "used_gb": 0,
                "total_gb": 0
            }

    @staticmethod
    def get_disk_usage():

        try:

            disk = psutil.disk_usage("/")

            return {
                "percent": disk.percent,
                "used_gb": round(disk.used / (1024 ** 3), 2),
                "total_gb": round(disk.total / (1024 ** 3), 2)
            }

        except:

            return {
                "percent": 0,
                "used_gb": 0,
                "total_gb": 0
            }

    @staticmethod
    def get_boot_time():

        try:

            boot = datetime.fromtimestamp(
                psutil.boot_time()
            )

            return boot.strftime(
                "%d/%m/%Y %H:%M:%S"
            )

        except:
            return "Unknown"

    @staticmethod
    def get_system_info():

        try:

            return {
                "os": platform.system(),
                "release": platform.release(),
                "version": platform.version(),
                "machine": platform.machine(),
                "processor": platform.processor()
            }

        except:

            return {
                "os": "Unknown",
                "release": "Unknown",
                "version": "Unknown",
                "machine": "Unknown",
                "processor": "Unknown"
            }

    @staticmethod
    def get_network_interfaces():

        interfaces = []

        try:

            for name, addrs in psutil.net_if_addrs().items():

                for addr in addrs:

                    if str(addr.family) == "AddressFamily.AF_INET":

                        interfaces.append({
                            "name": name,
                            "ip": addr.address
                        })

        except:
            pass

        return interfaces