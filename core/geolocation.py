import requests
import time


class GeoLocator:

    cache = {}

    @classmethod
    def lookup(cls, ip):

        if not ip:
            return None

        if ip in cls.cache:
            return cls.cache[ip]

        try:

            response = requests.get(
                f"http://ip-api.com/json/{ip}",
                timeout=3
            )

            data = response.json()

            if data.get("status") != "success":
                return None

            result = {
                "country": data.get("country", "Unknown"),
                "city": data.get("city", "Unknown"),
                "isp": data.get("isp", "Unknown")
            }

            cls.cache[ip] = result

            time.sleep(0.1)

            return result

        except:
            return None