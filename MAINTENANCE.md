# DrivePulseマニュアルの更新手順

- 公開先: https://snow-paws-engineering.github.io/drivepulse-support/manual/
- 日本語本文: `manual/index.html` / 共通デザイン: `manual/manual.css` / 画面画像: `manual/images/`
- 対象ソース: DrivePulse v1.2.50。2026-12-03に最新ソースとDEPLOY_STATUS.mdを確認。アプリ本体・ビルド・配信設定は変更しない。
- この版の画面画像は既存のv1.2.50ブラウザー検証成果物を再利用。実アプリと同じReact画面だがAndroid実機撮影ではない。カテゴリ選択と設定のみで、車両名・ナンバー・アカウント・個人の記録は含まない。PNGを改変せず使用。

## 次回更新（3工程）

1. **確認**: アプリのAGENTS.mdと作業フォルダーのDEPLOY_STATUS.mdを読み、対象版・実装・配信状況を区別する。変更された機能のソースと共通ヘルプだけを確認し、画面名・制限・保存動作を照合する。未実装の企画や未確認の外部連携成功を説明へ加えない。
2. **編集**: 対応する章と更新日・対象版・下記根拠表を更新。アンカーIDは維持。必要時だけテスト専用の架空データで実画面を撮影し、ナンバー、VIN、名前、写真、通知、メール、アカウント等の写り込みを確認する。実機／Web検証の区別をキャプションに明記する。
3. **検証・反映**: `python check_links.py` を実行し、320/390/1280pxで目次・表・画像・FAQ・トップへの導線を確認。既存3法務ページの内容とリンクを保つ。リモートの最新mainを確認し、そのtreeをベースに変更ファイルだけを1コミットへ追加する。権限・既存の承認範囲を確認して公開し、Pagesの完了と公開URLの内容・画像・リンクを確認。DEPLOY_STATUS.mdに結果・対象コミット・未確認項目を追記する。

## 再生成による上書きへの注意

アプリ側 `scripts/prepare-github-pages.mjs` は旧トップと法務ページのみを生成し、旧ZIPにはマニュアルが含まれない。旧出力でサポートサイト全体を置き換えない。このリポジトリを公開用の正本とし、法務ページを更新する場合も該当ファイルだけ差し替える。アプリ側生成スクリプトの統合は今回の範囲外。

## 多言語化

既存の推奨URLを維持し、`manual/` は日本語を提供する。将来英語を作る場合は `manual/en/index.html` へ本文を追加し、言語切り替え・各ページのlang/canonical/hreflangを追加する。章IDは言語に依存しない現在の英字IDを共通で使用。CSSと説明のない画像は共有し、画面内文字が異なる画像は言語別に用意する。未作成言語へのリンクは先行追加しない。現在は静的HTMLで配信し、JavaScriptや外部ライブラリに依存しない。

## 本文の根拠（アプリのsrc/からの相対パス）

| 章 | 確認したソース |
| --- | --- |
| 初期設定・画面移動 | App.tsx, components/SettingsView.tsx |
| 車両 | components/AddVehicleModal.tsx, SettingsView.tsx, context/AppContext.tsx |
| 給油・燃費 | components/AddFuelModal.tsx, utils/analytics.ts, fuelTrips.ts |
| 整備・カテゴリ | components/AddMaintenanceModal.tsx, MaintenanceCategorySettings.tsx, utils/maintenanceCategories.ts, maintenanceCosts.ts |
| 在庫 | components/PartsView.tsx, InventoryHelpContent.tsx, InventoryEditor.tsx |
| パーツ・連携 | components/VehiclePartsModal.tsx, MaintenanceLinkEditor.tsx, utils/maintenanceLink.ts, maintenancePreview.ts |
| 履歴・分析・期日 | components/LogListView.tsx, AnalyticsView.tsx, RemindersView.tsx |
| 共有 | components/ShareHelpContent.tsx, SharePreview.tsx |
| 保存・復元 | components/SettingsView.tsx, DriveBackupSection.tsx |
| 設定・プラン | components/SettingsView.tsx, BillingSection.tsx, utils/billing.ts |

外部の広告表示・Google Play購入/復元・Google Drive実アカウント保存/復元・SNSへの実受け渡しは今回検証しない。本文は確認できたUI操作の説明であり、配信開始や実サービス動作成功の証明ではない。問い合わせ時に個人データ全体の送付を求めない。

## 公式SNSの更新

`social-accounts.json` に表示名・アカウント名・プロフィールURLを登録する。`python render-social.py` でトップ、マニュアル、公式リンク集のマーク付き一覧を再生成する。`python render-social.py --check` と `python check_links.py` で検証し、JSONと生成したHTMLを同じコミットへ含める。SNSリンクは同じタブで開き、SNS用の外部スクリプトは読み込まない。ロゴを追加するときは、各社の公式素材と利用条件を確認する。Instagram・TikTokは利用条件を確認したうえで、承認済み素材を入手するまでテキストリンクを使う。
