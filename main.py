from time import sleep
from rich.console import Console
from rich.progress import Progress

console = Console()

console.print("[bold cyan]Rich Progress Demo[/bold cyan]")
console.print("Starting task...\n")

with Progress() as progress:
    task = progress.add_task("Processing", total=100)

    while not progress.finished:
        progress.update(task, advance=5)
        sleep(0.1)

console.print("\n[bold green]Task completed successfully![/bold green]")