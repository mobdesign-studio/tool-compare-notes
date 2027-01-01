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
- `x-faceless-playbook.md` … 海外X英語（@firststoresetup）顔出しなし運用手順。読者調査・3スカウト・引用投稿・二番煎じ・X記事ゲート・アカウント増殖ゲート（2026-12-19制定、@WritesToProfit参考）
- `audience-research.md` … @firststoresetupの読者調査文書。投稿候補の出所、金曜週次改善で更新

## 記事追加の手順（週2ジョブが実行）

0. 数字チェック（毎月第1金曜の回のみ・月1回、2026-12-18 mob決定）：公開サイトの記事数とアフィリエイトリンク掲載状態を確認する。Metricoolの紹介ダッシュボードはログイン済みで見える場合のみクリック・登録・成果・報酬を読み、`metrics-check-log.md` へ追記する。ログインや承認が必要で見えない場合は無理に進めず「未確認（理由）」と記録して報告する。Search Consoleは2026-12-16接続済みで、表示回数・クリック・順位・インデックス状況も月1チェックで読む。自分のアフィリエイトリンクはクリックしない。あわせて掲載中案件の公式ページで終了・条件変更が出ていないか確認し、出ていたら報告の1行目に書く（2026-12-21 @fx123fxl参考。終わった案件へ読者を送り続けない）
1. `topics.md` から未公開テーマを1つ選ぶ（AI・SNSツール比較。候補プログラム：Buffer、Metricool、Later、Copy.ai、Koala AI、ElevenLabs。Semrushは後回し）
2. 公式情報（料金ページ・公式ヘルプ）だけで事実確認する。紹介率・価格の数字は公式確認できたものだけ書き、未確認は未確認と明記
3. 英語記事を `articles/<slug>.md` に書く。開示文を冒頭に置く。使っていない体験を書かない（spec比較であることを明記）。題材は「申し込む直前の迷い」（自分の使い方ならどれでいくら変わるか）まで絞り、冒頭3行で分かることを示し、向いている人だけでなく向いていない人も書く（2026-12-21 @fx123fxl参考）
4. `python3 build.py --base-url <公開URL>` でビルド。PC・スマホ幅で表示確認（比較表が読めるか、出典・広告表示・リンクが確認できるか）
5. 公開経路が接続済みなら本番反映。未接続ならローカルに溜めて報告する
6. `topics.md` と `metrics.csv` を更新し、専用サイドチャット「95 新規事業開発｜海外SEOアフィ」へ報告

## 禁止事項

- アカウント登録・課金・ドメイン購入・アフィリエイトプログラム登録はしない（mob判断）
- 公式確認できない数字を書かない。体験していないことを体験したように書かない
- 紹介する場所（サイト・SNS）をASP／プログラムに登録していない状態でリンクを貼らない。プレゼントと引き換えにクリック・申し込みをお願いしない。根拠のないランキングや、他商品を不当に悪く見せる比較をしない（2026-12-21 @fx123fxl公開前チェック9項目から差分のみ）
- 本体（mobdesign）のコード・ドメイン・計測IDを使わない

## 現在の状態（2027-01-01）

- 公開済み：https://tool-compare-notes.netlify.app/ （別リポジトリ tool-compare-notes、別Netlifyサイト。mobdesign-studio.com とは別で、課金・ドメイン購入なし）
- 記事9本（Buffer vs Metricool／Metricool Pricing Explained／Buffer Pricing Explained／Metricool vs Later／Shopify配送設定／Buffer vs Later／Later Pricing Explained／Koala AI Pricing Explained／Copy.ai vs Koala AI）公開中。Metricool紹介リンク https://i.mtr.cool/tool-compare-notes は3本に掲載。Buffer vs LaterとLater Pricing ExplainedとKoala AI Pricing ExplainedとCopy.ai vs Koala AIは紹介リンク未発行のためリンクなし（開示文に明記）。2027-01-01月1チェックではMetricoolダッシュボードはログイン画面のためクリック・登録・成果・報酬は未確認（0ではない）。2026-12-16実測はクリック0・登録0・成果0・報酬$0、表示紹介率は25%・1ユーザー上限$100。2026-12-18再確認でクリック0・登録0・成果0・報酬$0、検索表示0・クリック0
- Search Console接続済み（2026-12-16）。2027-01-01月1チェック：直近28日表示18・クリック0・平均掲載順位40.7、インデックス登録済み5ページ・未登録4ページ、サイトマップ成功・検出10ページ。buffer-pricing-explainedの登録リクエストは1日の割り当て超過で未処理、later-pricing-explainedとkoala-ai-pricing-explainedも次回再試行。
- 週2更新ジョブ稼働中（火・金）。記事追加から公開まで自動。数字チェックは月1回（毎月第1金曜）
- 未実施：Bufferアフィ申請（Buffer記事2本に収益リンクなし）、Zexel登録と受け取り設定（銀行振込またはPayPal可、最低支払額$200。報酬が近づいてからでよい）。登録はmob判断。詳細は `registration-list.md`
