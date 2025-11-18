# 開発手順と将来拡張方針

## 1. MVPの開発方針（体験Aに集中）
- **体験A**: ユーザーが自分のドキュメントと `search.yml` を投入すると、ツール側がRAG構成を自動生成・探索し、精度/コスト/レイテンシを計測してパレート分析＋レポートを返す。
- **理由**: 設定ファイルベースの実験サイクルを最速で提供でき、逆張り構成の検出やMarkdownレポート自動生成といった強みを短期間で実装可能なため。

### 1.1 開発ステップ概要
1. **Phase 0**: `autorag` CLIスケルトン、`OPENAI_API_KEY`チェック、READMEとツールチェーン整備。
2. **Phase 0.5**: 汎用サンプルドキュメント3本と `queries.json` を自作し、READMEに差し替え可能なダミーデータとして掲載。
3. **Phase 1**: DocumentPipeline（ローダー/スプリッター/埋め込み/Pinecone投入）と設定読み込みのMVPを構築。
4. **Phase 2**: BenchmarkOrchestratorとMetricsEngineでグリッド探索、RAGAS + コスト + レイテンシ計測、LangChain/Haystackによるパイプライン生成を実装。
5. **Phase 3**: ParetoAnalyzerとReportBuilderで散布図・Markdownレポートを自動生成し、推奨構成3案と逆張り構成を提示。
6. **Phase 4**: CLIヘルプ、サンプル`search.yml`、価格リフレッシュコマンドの骨格、バグ修正とチュートリアル整備。

### 1.2 MVPで必須の体験
- `autorag optimize --docs ./docs --queries queries.json --config search.yml` を実行すると、`results/benchmarks.csv|json` と `results/pareto.png`、`results/recommendation.md` が生成される。
- 全ての実行で `OPENAI_API_KEY`（必要に応じて Pinecone キー）を要求。ユーザーは自分のAPIを指定し、コストは各自負担。
- 逆張り構成やパレートフロントが自動でタグ付けされ、MarkdownレポートをREADMEや資料にそのまま転用できる。

## 2. 将来的な機能拡張（ロードマップ外の方向性）
1. **体験Bへの橋渡し**: ユーザーの独自RAGコードへメトリクス計測を差し込む軽量SDKやInstrumentationを提供し、実サービスの計測にも対応。
2. **探索アルゴリズム拡張**: ベイズ最適化、ランダム探索、ヒューリスティックガイド付きサンプリングなどをプラガブルに追加。
3. **外部ストア・再ランキングの拡充**: Pinecone/PgVector以外のベクターストア、ColBERTやCrossEncoder等の再ランキングモデルを簡単に差し替え可能に。
4. **可視化と共有**: Webダッシュボードやチーム共有リンクを用意し、複数ランの比較・差分ハイライトをブラウザで確認できるようにする。
5. **価格ウォッチ自動化**: `autorag refresh-pricing` を実動させ、API価格変動やモデル更新を通知・再ベンチ推奨するフローを構築。

## 3. 方針サマリ
- 短期（MVP）は「設定ファイル投入→自動ベンチ→パレートレポート」の一気通貫体験を確立することに専念する。
- 中長期でユーザー固有コードとの統合や高度な探索・可視化を段階的に広げ、体験Aで得たベンチ基盤を体験Bやエンタープライズ要件へ拡張していく。

