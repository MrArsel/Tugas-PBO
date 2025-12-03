from rich.console import Console
from rich.panel import Panel
from rich.align import Align

console = Console()

def header():
    header_text = Align.center("[bold white]💰 SISTEM KEUANGAN 💰[/bold white]")
    console.print(Panel(header_text, border_style="cyan"))
