import typer
from .config import load_config

app = typer.Typer(help="Devnexes APIWatch")


@app.command()
def start():
    config = load_config()

    typer.echo("🚀 Devnexes APIWatch")
    typer.echo("Loaded APIs:\n")

    for api in config["apis"]:
        typer.echo(f"- {api['name']} -> {api['url']}")


if __name__ == "__main__":
    app()