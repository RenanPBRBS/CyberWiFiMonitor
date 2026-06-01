from collections import Counter

from core.connections import ConnectionsMonitor


class ThreatDetector:

    SAFE_PROCESSES = {
        "chrome.exe",
        "msedge.exe",
        "firefox.exe",
        "discord.exe",
        "steam.exe",
        "code.exe",
        "explorer.exe",
        "svchost.exe"
    }

    @classmethod
    def analyze(cls):

        alerts = []

        connections = ConnectionsMonitor.get_connections(
            limit=999
        )

        if len(connections) > 100:

            alerts.append(
                f"Muitas conexões abertas ({len(connections)})"
            )

        process_counter = Counter()

        for conn in connections:

            process_counter[
                conn["process"].lower()
            ] += 1

        for process, total in process_counter.items():

            if total > 20:

                alerts.append(
                    f"{process} possui {total} conexões"
                )

            if (
                process not in cls.SAFE_PROCESSES
                and total > 5
            ):
                alerts.append(
                    f"Processo incomum: {process}"
                )

        return alerts