#!/usr/bin/env python3
"""
交通費精算書の日付を指定月の月水金に自動更新するCLIツール
"""

import sys
import argparse
from pathlib import Path
from src.expense_updater import update_expense_dates


def main():
    parser = argparse.ArgumentParser(
        description='交通費精算書の日付を指定月の月水金に自動更新します'
    )
    parser.add_argument(
        'input_file',
        help='入力Excelファイルのパス'
    )
    parser.add_argument(
        'year',
        type=int,
        help='年（例: 2025）'
    )
    parser.add_argument(
        'month',
        type=int,
        help='月（1-12）'
    )
    parser.add_argument(
        '-o', '--output',
        default='.',
        help='出力ディレクトリ（デフォルト: カレントディレクトリ）'
    )

    args = parser.parse_args()

    try:
        print(f"交通費精算書の日付を {args.year}年{args.month}月 の月水金に更新します...")
        print(f"入力ファイル: {args.input_file}")

        result_file = update_expense_dates(
            args.input_file,
            args.output,
            args.year,
            args.month
        )

        print(f"\n✓ 更新完了！")
        print(f"出力ファイル: {result_file}")

    except FileNotFoundError as e:
        print(f"エラー: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"エラー: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"予期しないエラーが発生しました: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
