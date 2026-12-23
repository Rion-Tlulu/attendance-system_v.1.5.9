# 勤怠管理システム | Attendance Management System

![バージョン v1.5.9](https://img.shields.io/badge/バージョン-v1.5.9-blue)
![Python 3.14.11](https://img.shields.io/badge/Python-3.14.11-3776AB?logo=python&logoColor=white)
![Django 5.2.20 LTS](https://img.shields.io/badge/Django-5.2.20_LTS-092E20?logo=django)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)
![自動テスト（2026年12月23日）](https://img.shields.io/badge/自動テスト-550件合格-success)

**出勤・退勤・休憩開始・休憩終了の打刻から、修正申請の承認、月次確定、CSV出力までを扱うWebアプリです。**

 ![勤怠管理システムメインビジュアル](docs/screenshot/main_visual.png)

C#で開発したデスクトップ版の勤怠管理システムをもとに、PythonとDjangoで個人開発しました。
社員が毎日迷わず打刻でき、管理者が修正の経緯を後から確認できることを重視しています。

| 社員の打刻画面 | 業務管理者の勤怠一覧 |
| --- | --- |
| [![勤務中の打刻ホーム](docs/screenshot/employee_screen.png)](docs/screenshot/employee_screen.png) | [![社員別の勤怠一覧](docs/screenshot/admin_screen.png)](docs/screenshot/admin_screen.png) |
| 勤務中は「休憩開始」と「退勤」を選べます。 | 未完了の勤務や審査待ちの申請の件数を確認し、申請一覧から審査できます。 |

[スマートフォンでの表示例](docs/screenshot/responsive_design.png)もご覧いただけます。掲載画像は現行版と一部異なる場合があります。

## プロジェクト概要

| 項目 | 内容 |
| --- | --- |
| 開発形態 | 個人開発・就職活動用ポートフォリオ |
| 開発開始 | 2026年10月15日 |
| 利用環境 | Windowsのローカル環境 |
| 想定する勤務形態 | 1日1勤務。複数回の休憩や日をまたぐ勤務に対応 |
| 設計目標 | 登録100人・同時利用20人 |

KING OF TIME、ジョブカン勤怠管理、freee人事労務を調査し、社員と管理者が日々行う操作を整理しました。

## 主な機能

| 全社員が使える機能 | 業務管理者が追加で使える機能 |
| --- | --- |
| 出退勤・休憩の打刻 | 全社員の勤怠の検索・未完了勤務の確認 |
| 自分の日別・月次勤怠と実働グラフの確認 | 社員別の月次確定・解除、確定済みデータの日次・月次CSV出力 |
| 勤怠の修正申請・取下げ・履歴確認 | 申請の承認・差戻し、利用停止中の社員の代理申請 |
| アプリ内通知の確認・既読管理 | 社員・部署の登録、部署別の社員番号の自動採番 |
| パスワード変更 | 業務管理者権限の付与・取消、操作履歴の確認 |

業務管理者も自分の勤怠を記録します。申請の承認・差戻しは対象社員と申請者以外の管理者が行い、自分の月次確定・解除は別の管理者に依頼します。

## 設計で工夫した点

### 打刻の重複を防ぐ

打刻ごとに操作IDを付け、通信が途切れて同じ操作が再送されても記録が重複しないようにしました。
勤務データ、打刻の原記録、操作履歴を1つのトランザクションで保存し、打刻に成功すると自動でログアウトします。

[打刻処理のコード](attendance/services.py) ・ [同時更新のテスト](management/test_sqlite_concurrency.py)

### 打刻の原記録と修正履歴を残す

打刻時の記録と承認後の勤怠を分けて保存し、誰がどの理由で変更したかを追跡できます。
月次確定時に日別の明細と月の集計値を保存します。確定を解除すると、その確定版を含む出力IDが失効し、古い内容のCSVを再取得できなくなります。

[承認・月次確定のコード](management/services.py) ・ [CSV出力のコード](management/export_batches.py)

### 権限の変更をすぐに反映する

サーバー側でアカウントの利用状態と現在の権限を確認します。
たとえば、管理権限を取り消された社員は、自分の申請履歴を引き続き確認できますが、過去にほかの社員のために作成した代理申請は閲覧できません。

[権限管理のコード](management/role_management.py) ・ [権限変更の回帰テスト](management/test_security.py)

## 使用技術

| 分野 | 技術 |
| --- | --- |
| バックエンド | Python 3.14.11 / Django 5.2.20（LTS） |
| フロントエンド | Django Templates / HTML / CSS / JavaScript |
| データベース | SQLite 3.50.4（検証環境） |
| 認証 | Django標準認証 / django-axes（ログイン試行の制限） |
| グラフ・画面素材 | Chart.js / Font Awesome / Google Fonts |
| バージョン管理 | Git / GitHub |

## テストと品質管理

**v1.5.9の自動テストは550件すべて合格しました**（2026年12月23日、Python 3.14.11）。

- 打刻の二重送信、権限取消後のアクセス、月次確定の解除後のCSV取得などを検証しました。
- ローカル環境の `manage.py check` と `pip check` は指摘なし。モデルの変更に伴う新規マイグレーションも不要でした。
- 今後の課題は、連続アクセス・同時打刻時の応答時間の改善と、実機でのアクセシビリティ検証です。

## ローカルで試す

初回の環境構築やテストの手順は[ローカル環境ガイド](docs/local-setup.md)にまとめています。
ログインには登録済みの社員アカウントが必要です。セットアップ済みの場合は、WindowsのGit Bashでプロジェクト直下から起動します。

```bash
source .venv/Scripts/activate
python manage.py check
python manage.py runserver 127.0.0.1:8000
```

[ログイン画面](http://127.0.0.1:8000/accounts/login/)を開きます。「ログイン情報を保存する」を選ぶと、ログアウト後も同じブラウザーで保存から30日間は自動入力されます。共用PCではオフにしてください。

[セキュリティ確認報告書](docs/security-review-v159.md)

## 今後の開発予定

QRコード付きデジタル社員証と、AIを活用した勤怠傾向の分析を検討しています。いずれも未実装です。
