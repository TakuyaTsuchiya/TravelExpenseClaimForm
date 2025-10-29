"""Excel更新機能のテスト"""

from datetime import datetime
import pytest
import openpyxl
from pathlib import Path
from src.expense_updater import update_expense_dates


class TestUpdateExpenseDates:
    """Excel更新機能のテスト"""

    @pytest.fixture
    def sample_excel_file(self, tmp_path):
        """テスト用のサンプルExcelファイルを作成"""
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = '交通費精算書'

        # ヘッダー情報
        ws['A1'] = '交通費精算書'
        ws['B2'] = '株式会社RIPT'
        ws['A3'] = '氏名'
        ws['B3'] = '土屋　拓也'
        ws['A4'] = '申請日'
        ws['B4'] = datetime(2025, 9, 30)

        # 交通費セクション
        ws['A5'] = '日時'
        ws['B5'] = '摘要'
        ws['C5'] = '交通機関'
        ws['D5'] = '出発地'
        ws['E5'] = '~'
        ws['F5'] = '到着地'
        ws['G5'] = '片道/往復'
        ws['H5'] = '金額'

        # 交通費データ（9月のデータ）
        travel_data = [
            (datetime(2025, 9, 1), '通勤', 'ゆりかもめ、都営浅草線', 'お台場海浜公園', '~', '戸越', '往復', 1090),
            (datetime(2025, 9, 3), '通勤', 'ゆりかもめ、都営浅草線', 'お台場海浜公園', '~', '戸越', '往復', 1090),
            (datetime(2025, 9, 5), '通勤', 'ゆりかもめ、都営浅草線', 'お台場海浜公園', '~', '戸越', '往復', 1090),
        ]

        start_row = 6
        for i, data in enumerate(travel_data):
            row = start_row + i
            ws[f'A{row}'] = data[0]
            ws[f'B{row}'] = data[1]
            ws[f'C{row}'] = data[2]
            ws[f'D{row}'] = data[3]
            ws[f'E{row}'] = data[4]
            ws[f'F{row}'] = data[5]
            ws[f'G{row}'] = data[6]
            ws[f'H{row}'] = data[7]

        # 交通費の合計
        ws[f'A{start_row + len(travel_data)}'] = '交通費の合計'
        ws[f'H{start_row + len(travel_data)}'] = 3270

        # ITツールセクション
        it_section_start = start_row + len(travel_data) + 2
        ws[f'A{it_section_start}'] = '日時'
        ws[f'B{it_section_start}'] = '摘要'
        ws[f'H{it_section_start}'] = '金額'

        file_path = tmp_path / "test_expense.xlsx"
        wb.save(file_path)
        return file_path

    def test_日付が月水金に更新される(self, sample_excel_file, tmp_path):
        """Excelの日付が指定月の月水金に更新されること"""
        output_file = tmp_path / "output.xlsx"

        # 2025年11月に更新
        result_file = update_expense_dates(
            str(sample_excel_file),
            str(output_file),
            2025,
            11
        )

        # 結果を検証
        wb = openpyxl.load_workbook(result_file)
        ws = wb['交通費精算書']

        # 申請日が11月末日に更新されているか
        assert ws['B4'].value == datetime(2025, 11, 30)

        # 交通費の日付が11月の月水金になっているか
        dates = []
        for row in range(6, 20):  # 適当な範囲でスキャン
            cell_value = ws[f'A{row}'].value
            if cell_value is None or cell_value == '交通費の合計':
                break
            if isinstance(cell_value, datetime):
                dates.append(cell_value)

        # 2025年11月の月水金は12日
        assert len(dates) == 12

        # すべて月水金であることを確認
        for date in dates:
            assert date.weekday() in [0, 2, 4], f"{date} は月水金ではありません"
            assert date.year == 2025
            assert date.month == 11

    def test_他のデータは変更されない(self, sample_excel_file, tmp_path):
        """日付以外のデータは変更されないこと"""
        output_file = tmp_path / "output.xlsx"

        # 元のデータを読み込み
        original_wb = openpyxl.load_workbook(sample_excel_file)
        original_ws = original_wb['交通費精算書']

        # 更新実行
        result_file = update_expense_dates(
            str(sample_excel_file),
            str(output_file),
            2025,
            11
        )

        # 結果を検証
        result_wb = openpyxl.load_workbook(result_file)
        result_ws = result_wb['交通費精算書']

        # 会社名が変わっていないか
        assert result_ws['B2'].value == original_ws['B2'].value

        # 氏名が変わっていないか
        assert result_ws['B3'].value == original_ws['B3'].value

        # 交通費データの他の列（摘要、交通機関など）が変わっていないか
        assert result_ws['B6'].value == original_ws['B6'].value  # 摘要
        assert result_ws['C6'].value == original_ws['C6'].value  # 交通機関
        assert result_ws['G6'].value == original_ws['G6'].value  # 片道/往復
        assert result_ws['H6'].value == original_ws['H6'].value  # 金額

    def test_ファイル名が正しく生成される(self, sample_excel_file, tmp_path):
        """出力ファイル名が正しい形式で生成されること"""
        output_file = tmp_path / "output.xlsx"

        result_file = update_expense_dates(
            str(sample_excel_file),
            str(output_file),
            2025,
            11
        )

        # ファイル名が "YYYY年MM月_交通費精算書_..." の形式になっているか
        result_path = Path(result_file)
        assert result_path.name.startswith('2025年11月_交通費精算書_')
        assert result_path.suffix == '.xlsx'

    def test_不正な月でエラーが発生する(self, sample_excel_file, tmp_path):
        """不正な月を指定するとエラーが発生すること"""
        output_file = tmp_path / "output.xlsx"

        with pytest.raises(ValueError):
            update_expense_dates(
                str(sample_excel_file),
                str(output_file),
                2025,
                13  # 不正な月
            )
