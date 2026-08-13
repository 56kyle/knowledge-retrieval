"""Command-line interface."""

import typer


app: typer.Typer = typer.Typer()


@app.command(name="knowledge-retrieval")
def main() -> None:
    """Knowledge Retrieval."""


if __name__ == "__main__":
    app()  # pragma: no cover
