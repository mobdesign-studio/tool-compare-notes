# 海外アフィ 紹介プログラム登録一覧（2026-12-12確認）

方針：登録・課金・価格確定はmob判断。クロは勝手に登録しない。数字は公式ページで確認できたものだけ書き、未確認は未確認と明記する。登録時は公開済みサイトURLが必要になるプログラムが多いため、順序は「別Netlifyサイト公開（mob承認後）→ 登録申請」が基本。

## 一覧

| プログラム | 紹介率（公式確認） | 審査 | 登録先・経路 | mob作業・判断事項 |
| --- | --- | --- | --- | --- |
| Buffer | 25%・紹介顧客の最初の12か月（公式 partners ページ／ヘルプ） | あり（申請審査。Buffer顧客であることが前提という記載あり） | https://buffer.com/partners （Dub経由） | Bufferアカウント要否の確認、申請、Dub／Stripe Expressの受け取り設定 |
| Metricool | 公式ヘルプ表記はAssociate 25%（1ユーザー上限$100）、Partner 50%（上限$300、条件は有料登録200件）。2026-12-12の実画面表示は初年度20%だったが、2026-12-16のAffiliation program画面では「Associate: 25% up to $100 per user」と表示され、公式ヘルプ表記と一致した（表示が変わった理由は未確認）。同日実測はClicks 0・Registrations 0・Paid Subscribers 0・Earnings $0。支払いは月1回・最低$200・Zexel経由（公式ヘルプ）。Zexel公式では受け取り方法は銀行振込またはPayPal（現地通貨、150か国超） | なし（Metricoolユーザーは全員自動でTier 1） | 登録済み（2026-12-12、mob承認・Googleログイン）。紹介リンク https://i.mtr.cool/tool-compare-notes を記事2本へ反映し公開済み | Zexel登録（Metricoolと同じメール）と受け取り方法設定は未実施。報酬発生前でよく、本人入力が要るためmob作業。PayPal受け取り可（Zexel公式確認2026-12-12） |
| Later | 公式ページ表記は「30% or higher」。PartnerStack掲載は20%（四半期に有料10件で25%、20件で30%）・最大1年。公式ページと掲載で食い違うため入口率は未確定として扱う | あり（PartnerStackで申請審査） | https://later.com/affiliate-program/ → PartnerStack | PartnerStackアカウント作成、申請、PayPal／Stripe受け取り設定 |
| Copy.ai | 未確認（公式ページで率を確認できず。二次情報では45%・12か月という記載が多いが、公式確認が取れるまで数字を使わない） | 未確認（申請審査ありという二次情報） | copy.ai/affiliates（PartnerStack経由という二次情報） | 公式ページで条件を再確認してから申請判断 |
| Koala AI | 30%・生涯継続、Cookie 60日、最低支払額$50、Wise払い（公式サポート） | あり（メール申請。読者層とサイト／SNSリンクを送る） | hello@koala.sh へメール申請。承認後 friends.koala.sh | 申請メールの送信（公開サイトURL添付）、Wise受け取り設定 |
| ElevenLabs | Starter/Creator/Pro/Scale 22%・最初の12か月、Business 11%、Enterprise対象外（公式規約を引用した確認情報）。PartnerStack経由 | あり（ElevenLabsアカウント必須、18歳以上、税務・支払い情報） | elevenlabs.io/affiliates → PartnerStack | ElevenLabsアカウント作成、PartnerStack申請、税務情報入力 |

Semrushは後回し（mob決定）。

## 登録の優先順位（推奨）

1. Metricool：審査なしで始められる。ただし無料アカウント作成はmob作業
2. Buffer：比較記事の本命。審査ありのため公開サイトURLができてから申請
3. Koala AI：生涯30%は強い。メール申請なので公開後に送る
4. Later／ElevenLabs：PartnerStack共通基盤。Laterは入口率の食い違いを申請時に確認
5. Copy.ai：公式条件の再確認が先

## 共通の注意

- 自己紹介（自分で買って紹介料を得る）は全プログラムで禁止
- ブランド名への広告出稿（商標キーワード入札）は禁止のプログラムが多い。集客は検索（SEO）のみで回す前提と一致
- 米国向け表示：報酬関係は記事冒頭と比較・リンク近くで明確に開示する（サイト側は実装済み）
- 受け取りには税務情報（W-8BEN等）や本人確認が求められる場合がある。入力はmob本人が行う
- 紹介リンクが発行されたら、記事内の公式リンクをアフィリエイトリンクへ差し替え、rel="sponsored nofollow" を付ける（週2ジョブの手順に含める）

## デプロイ（公開）に必要なmob作業

接続状態の実測（2026-12-12）：
- Netlify：コネクタなし。クロ側から直接デプロイできない
- Vercel：未接続（status: not_connected）
- GitHub：未ログイン（gh auth status: not logged in）
- Cloudflare：既存トークンはWorkers用（mob-post-workers）。Pages公開は未検証で、本体と分ける方針のため流用しない

公開はmob承認後。承認後の手順案（HP制作の仕組み流用：Codex制作→ローカル検品→mob承認→GitHub本番ブランチ→Netlify自動公開）：

1. mob：GitHubに別リポジトリを作成（例：overseas-affiliate）。本体リポジトリとは分ける
2. mob：Netlifyに別サイトを作成し、そのリポジトリと接続（無料サブドメイン開始可。独自ドメインは後付け、購入は別途承認）
3. mob：Netlifyプランとクレジット枠を確認（プランにより本番更新ごとにクレジット消費の可能性。週2回更新の消費量を先に確認）
4. クロ：build.py の --base-url を公開URLに合わせてビルドし、リポジトリへ反映。以後の週2更新は同じ経路
5. mob：公開URLが決まったら、上記プログラム登録を優先順に進める

（上記は公開前の記録。2026-12-12にmob承認のうえGitHubリポジトリ tool-compare-notes と別Netlifyサイトを接続し、https://tool-compare-notes.netlify.app/ へ公開済み。以後の週2更新は記事追加→自動公開で回る）
