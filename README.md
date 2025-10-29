# 交通費精算書 日付自動更新ツール

月水金の通勤日の交通費精算書を毎月作成するのが面倒だったので、日付を自動更新するツールを作りました。

## 機能

- 指定した年月の月・水・金曜日の日付を自動生成
- Excelファイルの交通費精算書の日付を一括更新
- 他のデータ（摘要、交通機関、金額など）はそのまま保持
- 申請日も月末日に自動更新

## 使い方

### セットアップ

```bash
# 依存パッケージをインストール
pip install -r requirements.txt
```

### 基本的な使い方

```bash
python update_expense.py <入力ファイル> <年> <月> [-o 出力ディレクトリ]
```

### 例

```bash
# 2025年11月の交通費精算書を生成
python update_expense.py ~/Downloads/2025年10月_交通費精算書_株式会社RIPT土屋.xlsx 2025 11

# 出力先を指定
python update_expense.py input.xlsx 2025 12 -o ~/Desktop/output
```

## 出力

自動的に `YYYY年MM月_交通費精算書_<会社名>土屋.xlsx` という名前でファイルが生成されます。

例: `2025年11月_交通費精算書_株式会社RIPT土屋.xlsx`

## テスト

```bash
# すべてのテストを実行
python3 -m pytest tests/ -v

# 特定のテストのみ実行
python3 -m pytest tests/test_date_generator.py -v
```

## プロジェクト構造

```
.
├── src/
│   ├── __init__.py
│   ├── date_generator.py      # 月水金の日付生成
│   └── expense_updater.py     # Excel更新機能
├── tests/
│   ├── test_date_generator.py # 日付生成のテスト
│   ├── test_expense_updater.py # Excel更新のテスト
│   └── test_init_database.py  # 統合テスト
├── update_expense.py          # CLIツール
├── requirements.txt
└── README.md
```

## 開発について

このツールはTDD（テスト駆動開発）で作成されました。

1. テストを先に書く
2. テストを実行して失敗を確認
3. 実装を書く
4. テストが通ることを確認

すべての機能にテストがあるため、安心して変更・拡張できます。

## 注意事項

- Excelファイルは `.xlsx` 形式に対応しています
- シート名は「交通費精算書」である必要があります
- 「日時」という列ヘッダーが必要です
