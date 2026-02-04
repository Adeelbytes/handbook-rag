import typer
from ..prompt import qa

app = typer.Typer()

@app.command()
def ask(question: str):
    answer, src = qa(question)
    typer.echo(f"Answer: {answer}\n")
    if src:
        typer.echo("Sources:")
        for page, txt in src:
            typer.echo(f"  p. {page} – {txt}")

def main():
    app()

if __name__ == "__main__":
    main()