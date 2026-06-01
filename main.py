from rich.live import Live
from rich.console import Console
from rich.panel import Panel
import time

from ui.dashboard import build_dashboard


console = Console()


def main():

    console.clear()

    banner = Panel.fit(
        "[bold bright_cyan]"
        "CYBER WIFI MONITOR V3"
        "[/bold bright_cyan]\n"
        "[bright_magenta]"
        "Network Security Center"
        "[/bright_magenta]",
        border_style="bright_cyan"
    )

    console.print(banner)

    with Live(
        build_dashboard(),
        refresh_per_second=1,
        screen=True
    ) as live:

        while True:

            live.update(
                build_dashboard()
            )

            time.sleep(3)


if __name__ == "__main__":
    main()