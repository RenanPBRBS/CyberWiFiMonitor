import socket
import requests
import psutil
from datetime import datetime


class NetworkInfo:

    @staticmethod
    def get_hostname():
        try:
            return socket.gethostname()
        except:
            return "Unknown"

    @staticmethod
    def get_local_ip():
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "Unknown"

    @staticmethod
    def get_public_ip():
        try:
            return requests.get(
                "https://api.ipify.org",
                timeout=3
            ).text
        except:
            return "Unknown"

    @staticmethod
    def get_gateway():

        try:

            output = __import__("subprocess").check_output(
                "ipconfig",
                text=True,
                encoding="utf-8",
                errors="ignore"
            )

            for line in output.splitlines():

                if "Gateway Padrão" in line:

                    parts = line.split(":")

                    if len(parts) > 1:

                        gateway = parts[-1].strip()

                        if gateway:
                            return gateway

            return "Unknown"

        except:
            return "Unknown"

    @staticmethod
    def get_dns_servers():

        dns_list = []

        try:

            output = __import__("subprocess").check_output(
                "ipconfig /all",
                text=True,
                encoding="utf-8",
                errors="ignore"
            )

            lines = output.splitlines()

            collecting = False

            for line in lines:

                if "Servidores DNS" in line:

                    collecting = True

                    dns = line.split(":")[-1].strip()

                    if dns:
                        dns_list.append(dns)

                    continue

                if collecting:

                    if line.startswith(" " * 10):

                        value = line.strip()

                        if value:
                            dns_list.append(value)

                    else:
                        break

        except:
            pass

        return dns_list

    @staticmethod
    def get_network_io():

        stats = psutil.net_io_counters()

        return {
            "bytes_sent": stats.bytes_sent,
            "bytes_recv": stats.bytes_recv
        }