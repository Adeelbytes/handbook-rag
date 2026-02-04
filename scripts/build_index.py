#!/usr/bin/env python
import typer
from fyp_rag.pdf_parser import extract_chunks
from fyp_rag.index import build_index
from fyp_rag.config import PDF_PATH

app = typer.Typer()

@app.command()
def main():
    if not PDF_PATH.exists():
        typer.echo(f"Place handbook at {PDF_PATH}", err=True)
        raise typer.Exit(1)
    chunks = extract_chunks(PDF_PATH)
    build_index(chunks)

if __name__ == "__main__":
    main()