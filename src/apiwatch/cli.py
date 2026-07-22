import asyncio

import typer

from .config import load_config
from .monitor import check_all_apis

app = typer.Typer(help="Devnexes APIWatch")


@app.command()
def start():
    """
    Start the API monitoring process.
    """
    config = load_config()

    typer.echo("🚀 Devnexes APIWatch")
    typer.echo("=" * 60)

    results = asyncio.run(check_all_apis(config["apis"]))

    for result in results:
        typer.echo(f"\nAPI: {result['name']}")
        typer.echo(f"URL: {result['url']}")
        typer.echo(f"Status Code: {result['status_code']}")
        typer.echo(f"Response Time: {result['response_time']} ms")
        typer.echo(f"Success: {result['success']}")

        if result["error"]:
            typer.echo(f"Error: {result['error']}")


if __name__ == "__main__":
    app()