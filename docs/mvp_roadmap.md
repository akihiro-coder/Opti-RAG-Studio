# 開発ロードマップ（MVP：2週間以内）

## 0. 背景と制約
- 開発者は 1 名。平日 1h/日、土日 2h/日を確保（合計 ~18h）。
- OpenAI / Pinecone / LangSmith アカウントあり。ユーザー利用時は `OPENAI_API_KEY` を必須にする。
- 目標は 2 週間以内に CLI ベースの MVP を完成させ、汎用サンプルデータで検証できる状態まで仕上げる。

## 1. フェーズ構成（Phase 0〜4 + 0.5）

### Phase 0: 基盤整備 (0.5〜1h)
- `autorag` CLI スケルトン作成、`OPENAI_API_KEY` 必須バリデーションを実装。
- README に環境変数設定と最小利用手順を記載。
- Poetry / uv などツールチェーン決定と初期依存関係導入。

### Phase 0.5: サンプルデータ整備 (1〜1.5h)
- 汎用テーマ 3 本（プロジェクトガイド、LLM 評価 Tips、コスト最適化）を自作 Markdown として記述。
- 10 問前後のクエリ + Ground Truth を `queries.json` 形式で作成。定義確認／手順／比較／コスト計算／逆張り提案を網羅。
- README に「汎用サンプルはダミーで置換可能」と明記。

### Phase 1: DocumentPipeline MVP (4〜5h)
- ローダー／スプリッター抽象と `search.yml` からの設定読込。
- Markdown/TXT ローダー + 簡易 PDF ローダー + Pinecone へのチャンク投入。
- Embedding 実装（OpenAI Embeddings）とチャンク設定検証用スクリプト。
- Config バリデーション（API キー／パラメータ）を CLI に組み込み。

### Phase 2: BenchmarkOrchestrator & MetricsEngine (6〜7h)
- グリッド探索と実行管理（逐次 or 並列）ロジックを構築。
- LangChain / Haystack いずれかで RAG パイプラインを組み立て、OpenAI LLM で回答生成。
- RAGAS 指標 + トークンコスト + レイテンシ計測を実装し、LangSmith トレースは任意オプションで扱う。
- API 失敗リトライ／コスト上限制御と結果の CSV/JSON 出力。

### Phase 3: 可視化とレポート (3〜4h)
- ParetoAnalyzer で精度・コスト・レイテンシの支配解を抽出し、カテゴリ（安価重視／速度重視／逆張り）を付与。
- Matplotlib 散布図 + 凡例生成。必要に応じてレイテンシ図も対応。
- ReportBuilder で Markdown レポート骨子（推奨 3 案、逆張り構成、次アクション）を生成。
- `autorag optimize` 実行例と README チュートリアルを整える。

### Phase 4: 仕上げ (残り時間)
- CLI ヘルプ、サンプル `search.yml`、最小 `results/` テンプレを追加。
- 価格テーブル更新コマンド（`autorag refresh-pricing`）の骨格を用意し、内部処理はスタブでも可。
- バグ修正・軽量リファクタ・ログ整備。

## 2. 1 セッション（1h）あたりの進め方
1. 5 分: 前回の進捗と次タスク確認。
2. 45 分: 実装・テストに集中（科目はフェーズ単位で選択）。
3. 10 分: TODO 更新、`results/` やメモへの記録、次回のタスクを明確化。
週末 2h 枠では Phase 2/3 など重めの実装に充てる。

## 3. 直近アクション
1. Phase 0: CLI/README/ツールチェーンの足場作り。
2. Phase 0.5: サンプル Markdown・`queries.json` 作成。
3. Phase 1: DocumentPipeline MVP 着手。
（以降は Phase 1 完了後に Phase 2〜4 を順に進める。）

