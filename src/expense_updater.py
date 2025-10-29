"""Excel交通費精算書の日付を更新するモジュール"""

from datetime import datetime
import calendar
import openpyxl
from pathlib import Path
from .date_generator import get_mon_wed_fri_dates


def update_expense_dates(input_file: str, output_file: str, year: int, month: int) -> str:
    """
    Excelファイルの交通費日付を指定月の月水金に更新

    Args:
        input_file: 入力Excelファイルパス
        output_file: 出力Excelファイルパス（ディレクトリまたはファイル名）
        year: 年
        month: 月（1-12）

    Returns:
        作成されたファイルのパス

    Raises:
        ValueError: 不正な月が指定された場合
        FileNotFoundError: 入力ファイルが存在しない場合

    Examples:
        >>> update_expense_dates('input.xlsx', 'output/', 2025, 11)
        '/path/to/output/2025年11月_交通費精算書_株式会社RIPT土屋.xlsx'
    """
    # 月の妥当性チェック
    if not 1 <= month <= 12:
        raise ValueError(f"月は1-12の範囲で指定してください: {month}")

    # ファイルの存在チェック
    input_path = Path(input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"入力ファイルが見つかりません: {input_file}")

    # Excelファイルを読み込み
    wb = openpyxl.load_workbook(input_file)
    ws = wb['交通費精算書']

    # 指定月の月水金の日付を取得
    mon_wed_fri_dates = get_mon_wed_fri_dates(year, month)

    # 申請日を更新（B4セル）- 月末の日付にする
    last_day = calendar.monthrange(year, month)[1]
    申請日 = datetime(year, month, last_day)
    ws['B4'] = 申請日

    # 交通費の日付を更新
    # 「日時」ヘッダーを探して、その次の行から書き込む
    start_row = None
    for row in range(1, 20):
        if ws[f'A{row}'].value == '日時':
            start_row = row + 1
            break

    if start_row is None:
        raise ValueError("「日時」ヘッダーが見つかりません")

    # 日付を更新
    for i, date in enumerate(mon_wed_fri_dates):
        row = start_row + i
        ws[f'A{row}'] = date

    # 不要な行をクリア（新しいデータより後の行で、「交通費の合計」が出るまで）
    clear_row = start_row + len(mon_wed_fri_dates)
    for row in range(clear_row, clear_row + 20):
        cell_value = ws[f'A{row}'].value
        if cell_value == '交通費の合計':
            break
        if cell_value is not None:
            # 行全体をクリア
            for col in 'ABCDEFGH':
                ws[f'{col}{row}'].value = None

    # 新しいファイル名を生成
    company_name = ws['B2'].value or '株式会社RIPT'
    output_filename = f"{year}年{month:02d}月_交通費精算書_{company_name}土屋.xlsx"

    # 出力パスを決定
    output_path = Path(output_file)
    if output_path.is_dir() or str(output_file).endswith('/'):
        # ディレクトリが指定された場合
        output_path = output_path / output_filename
    else:
        # ファイル名が指定された場合、親ディレクトリに新しいファイル名で保存
        output_path = output_path.parent / output_filename

    # 親ディレクトリが存在しない場合は作成
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # 保存
    wb.save(output_path)

    return str(output_path)
