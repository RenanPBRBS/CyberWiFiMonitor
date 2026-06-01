from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.columns import Columns

from core.network import NetworkInfo
from core.systeminfo import SystemInfo
from core.security import SecurityAnalyzer
from core.connections import ConnectionsMonitor

from rich.progress_bar import ProgressBar
from rich.text import Text

from core.network_monitor import NetworkMonitor

from core.geolocation import GeoLocator
from core.threat_detector import ThreatDetector

monitor = NetworkMonitor()


def build_dashboard():

    # =========================
    # REDE
    # =========================
    monitor.update()

    network = Table(show_header=False)

    network.add_row(
        "Hostname",
        NetworkInfo.get_hostname()
    )

    network.add_row(
        "IP Local",
        NetworkInfo.get_local_ip()
    )

    network.add_row(
        "IP Público",
        NetworkInfo.get_public_ip()
    )

    network.add_row(
        "Gateway",
        NetworkInfo.get_gateway()
    )

    dns = ", ".join(
        NetworkInfo.get_dns_servers()[:2]
    )

    network.add_row(
        "DNS",
        dns if dns else "Unknown"
    )

    network_panel = Panel(
        network,
        title="🌐 Rede",
        border_style="bright_cyan"
    )

    # =========================
    # SISTEMA
    # =========================

    ram = SystemInfo.get_ram_usage()
    disk = SystemInfo.get_disk_usage()

    system = Table(show_header=False)

    system.add_row(
        "CPU",
        f"{SystemInfo.get_cpu_usage()}%"
    )

    system.add_row(
        "RAM",
        f"{ram['percent']}%"
    )

    system.add_row(
        "Disco",
        f"{disk['percent']}%"
    )

    system.add_row(
        "Boot",
        SystemInfo.get_boot_time()
    )

    system_panel = Panel(
        system,
        title="💻 Sistema",
        border_style="bright_green"
    )

    # =========================
    # SEGURANÇA
    # =========================

    security_data = SecurityAnalyzer.get_summary()

    security = Table(show_header=False)

    security.add_row(
        "Firewall",
        "ON" if security_data["firewall"] else "OFF"
    )

    security.add_row(
        "Portas abertas",
        str(security_data["open_ports"])
    )

    security.add_row(
        "Score",
        f"{security_data['score']}/100"
    )

    security_panel = Panel(
        security,
        title="🔒 Segurança",
        border_style="bright_red"
    )

    # =========================
    # TRÁFEGO (Movido para cá)
    # =========================

    traffic = Table(show_header=False)

    traffic.add_row(
        "⬆ Upload",
        monitor.format_speed(
            monitor.upload_speed
        )
    )

    traffic.add_row(
        "⬇ Download",
        monitor.format_speed(
            monitor.download_speed
        )
    )

    traffic_panel = Panel(
        traffic,
        title="⚡ Cyber Traffic",
        border_style="bright_magenta"
    )

    # =========================
    # CONEXÕES
    # =========================

    conn_table = Table()

    conn_table.add_column(
        "Processo",
        style="cyan"
    )

    conn_table.add_column(
        "Remoto",
        style="green"
    )

    conn_table.add_column(
        "Status",
        style="yellow"
    )

    connections = ConnectionsMonitor.get_connections(
        limit=15
    )

    for conn in connections:

        country = ""

        try:

            if conn["remote_ip"]:

                geo = GeoLocator.lookup(
                    conn["remote_ip"]
                )

                if geo:
                    country = geo["country"]

        except:
            pass

        conn_table.add_row(
            conn["process"],
            f"{country} {conn['remote'][:25]}",
            conn["status"]
        )

    connections_panel = Panel(
        conn_table,
        title="🌎 Conexões Ativas",
        border_style="bright_magenta"
    )

    # =========================
    # AGRUPAMENTO FINAL (O traffic_panel já existe agora)
    # =========================

    top = Columns(
        [
            network_panel,
            system_panel,
            security_panel,
            traffic_panel
        ]
    )

    alerts = ThreatDetector.analyze()

    alert_table = Table(show_header=False)

    if alerts:

        for alert in alerts[:8]:

            alert_table.add_row(
                f"⚠ {alert}"
            )

    else:

        alert_table.add_row(
            "Nenhuma ameaça detectada"
        )

    alerts_panel = Panel(
        alert_table,
        title="🚨 Alertas",
        border_style="bright_red"
    )

    return Group(
        top,
        alerts_panel,
        connections_panel
    )