# 海外アフィ（英語比較記事サイト）

mob決定（2026-12-12）：今日中に実装、週2ペース更新、完全自動。mobdesign本体には足さず、別フォルダ・別リポジトリ・別Netlifyサイト。本体のコード・ドメイン・計測IDは引き継がない。

## 構成

- `articles/*.md` … 記事原稿。Markdown 1ファイル＝記事1本。frontmatter（title / slug / description / date / price_checked / category）必須
- `build.py` … 静的サイト生成（依存なし）。比較表・出典・料金確認日・広告表示を共通化。開示文がない記事はビルドエラーになる
- `site/` … 生成物（トップ一覧、記事ページ、開示ページ、sitemap.xml、robots.txt）。デプロイ対象
- `registration-list.md` … 紹介プログラム登録一覧とデプロイに必要なmob作業
- `metrics.csv` … 記事ごとの数字記録（公開後に検索表示・クリック・成果を記録）
- `metrics-check-log.md` … 週2ジョブの数字チェック記録（2026-12-16追加。取れない数字は理由つきで未確認と書き、0と混ぜない）
- `topics.md` … テーマ候補と公開済み管理

## 記事追加の手順（週2ジョブが実行）

0. 数字チェック（金曜の回のみ・週1回）：公開サイトの記事数とアフィリエイトリンク掲載状態を確認する。Metricoolの紹介ダッシュボードはログイン済みで見える場合のみクリック・登録・成果・報酬を読み、`metrics-check-log.md` へ追記する。ログインや承認が必要で見えない場合は無理に進めず「未確認（理由）」と記録して報告する。Search Console未接続の間、検索表示・クリックは未確認とする。自分のアフィリエイトリンクはクリックしない
1. `topics.md` から未公開テーマを1つ選ぶ（AI・SNSツール比較。候補プログラム：Buffer、Metricool、Later、Copy.ai、Koala AI、ElevenLabs。Semrushは後回し）
2. 公式情報（料金ページ・公式ヘルプ）だけで事実確認する。紹介率・価格の数字は公式確認できたものだけ書き、未確認は未確認と明記
3. 英語記事を `articles/<slug>.md` に書く。開示文を冒頭に置く。使っていない体験を書かない（spec比較であることを明記）
4. `python3 build.py --base-url <公開URL>` でビルド。PC・スマホ幅で表示確認（比較表が読めるか、出典・広告表示・リンクが確認できるか）
5. 公開経路が接続済みなら本番反映。未接続ならローカルに溜めて報告する
6. `topics.md` と `metrics.csv` を更新し、メインチャットへ報告

## 禁止事項

- アカウント登録・課金・ドメイン購入・アフィリエイトプログラム登録はしない（mob判断）
- 公式確認できない数字を書かない。体験していないことを体験したように書かない
- 本体（mobdesign）のコード・ドメイン・計測IDを使わない

## 現在の状態（2026-12-12）

- 公開済み：https://tool-compare-notes.netlify.app/ （別リポジトリ tool-compare-notes、別Netlifyサイト。mobdesign-studio.com とは別で、課金・ドメイン購入なし）
- 記事2本（Buffer vs Metricool／Metricool Pricing Explained）公開中。Metricool紹介リンク https://i.mtr.cool/tool-compare-notes を反映済み（実画面表示は初年度20%）
- 週2更新ジョブ稼働中（火・金）。記事追加から公開まで自動
- 未実施：Zexel登録と受け取り設定（銀行振込またはPayPal可、最低支払額$200）。本人入力が要るためmob作業で、報酬発生前でよい。詳細は `registration-list.md`
