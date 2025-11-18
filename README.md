# Autorag (MVP)

定量最適化RAG実験ハブのMVPです。`search.yml`で指定したチャンク戦略・埋め込み・LLM構成を自動探索し、精度/コスト/レイテンシを計測してパレート分析とレポート生成を目指します。

## Quick Start (Phase0)
1. **Python 3.12** を用意。
2. **uv** をインストール: `curl -LsSf https://astral.sh/uv/install.sh | sh`
3. 依存関係をインストール:
   ```bash
   uv venv
   source .venv/bin/activate
   uv pip install -e .
   ```
4. OpenAI APIキーを環境変数に設定:
   ```bash
   export OPENAI_API_KEY=sk-...
   ```
5. CLIを確認:
   ```bash
   uv run autorag --help
   ```

## 環境変数
- `OPENAI_API_KEY` (必須)
- `PINECONE_API_KEY`, `PINECONE_ENVIRONMENT` (Phase1以降で利用予定)

## 開発メモ
- `uv run autorag init` や `uv run autorag optimize` を利用して開発を進めます（現在はプレースホルダ）。
- Pyprojectは`src/`レイアウトで構成。`autorag.cli:app` がエントリポイントです。
- Phase0.5で汎用サンプルデータ、Phase1以降でDocumentPipeline/Benchmark実装を追加予定です。
