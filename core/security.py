import subprocess


class SecurityAnalyzer:

    @staticmethod
    def firewall_enabled():

        try:

            result = subprocess.check_output(
                "netsh advfirewall show allprofiles",
                shell=True,
                text=True,
                encoding="utf-8",
                errors="ignore"
            )

            return "ON" in result.upper()

        except:
            return False

    @staticmethod
    def get_open_ports():

        ports = []

        try:

            result = subprocess.check_output(
                "netstat -ano",
                shell=True,
                text=True,
                encoding="utf-8",
                errors="ignore"
            )

            for line in result.splitlines():

                if "LISTENING" not in line:
                    continue

                parts = line.split()

                if len(parts) < 5:
                    continue

                local = parts[1]

                try:
                    port = local.split(":")[-1]

                    if port.isdigit():
                        ports.append(port)

                except:
                    pass

        except:
            pass

        return sorted(
            list(set(ports)),
            key=int
        )

    @staticmethod
    def calculate_score():

        score = 100

        firewall = SecurityAnalyzer.firewall_enabled()

        ports = SecurityAnalyzer.get_open_ports()

        if not firewall:
            score -= 40

        if len(ports) > 20:
            score -= 10

        if len(ports) > 40:
            score -= 10

        if score < 0:
            score = 0

        return score

    @staticmethod
    def get_summary():

        return {
            "firewall": SecurityAnalyzer.firewall_enabled(),
            "open_ports": len(
                SecurityAnalyzer.get_open_ports()
            ),
            "score": SecurityAnalyzer.calculate_score()
        }