# CLIアーキテクチャ解説

## 1. Typerとは
- FastAPI作者が開発したPython製CLIフレームワークで、Clickを土台に型ヒントを活用した宣言的なコマンド定義を提供する。
- 関数に`@app.command()`などのデコレータを付与するだけで、サブコマンドやオプション、ヘルプテキストが自動生成される。
- Typerアプリ（`typer.Typer`インスタンス）は、エントリポイントとして呼び出すだけでCLI全体のルーティングや引数パースを内部で処理してくれる。

## 2. autoragでの利用方法
- `src/autorag/cli.py`内で`app = typer.Typer(...)`を定義し、`init`/`optimize`などの関数に`@app.command()`デコレータを付けることでコマンド登録を行っている。
- `@app.callback()`を使うと全サブコマンド共通の初期化を記述でき、今回のMVPではここで`OPENAI_API_KEY`の存在チェックを実施している。
- TyperがClickベースであるため、`typer.Option`/`typer.Argument`の型ヒントから自動的にCLIオプションの型のバリデーションやヘルプメッセージが生成される。

## 3. pyproject.tomlとの連携
- `pyproject.toml`の`[project.scripts]`に`autorag = "autorag.cli:app"`と記述すると、ビルド/インストール時に`autorag`という実行ファイルがエントリポイントとして生成される。
- この指定は「モジュール`autorag.cli`内の`app`オブジェクト（Typerインスタンス）を起動せよ」という意味で、`uv run autorag`や`python -m autorag`経由でコマンドが実行可能になる。
- その結果、利用者は`autorag init`や`autorag optimize`といったサブコマンドをシンプルに呼び出せ、Typerが自動生成したヘルプ (`autorag --help`) やエラーメッセージも利用できる。

## 4. 実行シーケンスのイメージ
1. ユーザーがターミナルで`uv run autorag --help`を実行。
2. uvがインストール済みパッケージから`autorag`スクリプトを呼び出し、`autorag.cli:app`を起動。
3. Typerが登録済みサブコマンド・オプションを解析し、ヘルプ表示やコマンド実行を行う。
4. `@app.callback()`で定義した処理が最初に走り、`OPENAI_API_KEY`未設定ならエラーで終了。設定済みなら指定コマンド（例: `optimize`）の処理へ進む。

このように、Typerと`pyproject.toml`のエントリポイント設定を組み合わせることで、少ないコード量で拡張性の高いCLIを実現している。

