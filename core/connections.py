import psutil

class ConnectionsMonitor:

    @staticmethod
    def get_connections(limit=30):

        connections = []

        try:
            for conn in psutil.net_connections(kind="inet"):
                try:
                    pid = conn.pid

                    if not pid:
                        continue

                    process = psutil.Process(pid)
                    process_name = process.name()

                    local_addr = ""
                    remote_addr = ""
                    remote_ip = ""  # <-- Variável inicializada aqui para evitar o erro

                    if conn.laddr:
                        local_addr = f"{conn.laddr.ip}:{conn.laddr.port}"

                    if conn.raddr:
                        remote_ip = conn.raddr.ip
                        remote_port = conn.raddr.port
                        remote_addr = f"{remote_ip}:{remote_port}"

                    connections.append({
                        "process": process_name,
                        "pid": pid,
                        "local": local_addr,
                        "remote": remote_addr,
                        "status": conn.status,
                        "remote_ip": remote_ip,
                    })

                except:
                    continue

        except:
            pass

        connections.sort(
            key=lambda x: x["process"].lower()
        )

        return connections[:limit]