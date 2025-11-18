"""Command-line interface for Autorag MVP."""
from __future__ import annotations

import os
import typer

app = typer.Typer(help="Autorag: RAG実験をCLIから最適化するツール")


def require_env_var(name: str) -> str:
    value = os.getenv(name)
    if not value:
        typer.secho(
            f"環境変数 {name} が未設定です。export してから再実行してください。",
            fg=typer.colors.RED,
        )
        raise typer.Exit(code=1)
    return value


@app.callback()
def main() -> None:
    """Global initialization hook that checks required env vars."""
    require_env_var("OPENAI_API_KEY")


@app.command()
def init() -> None:
    """プロジェクト雛形を生成（Phase0.5以降で実装）。"""
    typer.echo("autorag init: まだ実装されていません。")


@app.command()
def optimize(
    docs: str = typer.Option(..., "--docs", help="ドキュメントディレクトリへのパス"),
    queries: str = typer.Option(..., "--queries", help="クエリJSONのパス"),
    config: str = typer.Option(..., "--config", help="search.ymlへのパス"),
) -> None:
    """RAG構成を最適化（Phase1以降で実装）。"""
    typer.echo("autorag optimize: 実装前のプレースホルダです。")


if __name__ == "__main__":
    app()
