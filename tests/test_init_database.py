"""統合テスト: 実際のExcelファイルを使用"""

import pytest
from pathlib import Path
from datetime import datetime
import openpyxl
from src.expense_updater import update_expense_dates


class TestIntegrationWithRealFile:
    """実際のExcelファイルを使った統合テスト"""

    @pytest.fixture
    def input_file(self):
        """実際の入力ファイルパス"""
        return "/Users/tchytky/Downloads/2025年10月_交通費精算書_株式会社RIPT土屋.xlsx"

    @pytest.fixture
    def output_dir(self, tmp_path):
        """出力ディレクトリ"""
        output = tmp_path / "output"
        output.mkdir()
        return output

    def test_実際のExcelファイルを2025年11月に更新(self, input_file, output_dir):
        """実際のExcelファイルを2025年11月の月水金に更新できること"""
        # 入力ファイルの存在確認
        if not Path(input_file).exists():
            pytest.skip(f"入力ファイルが存在しません: {input_file}")

        # 更新実行
        result_file = update_expense_dates(
            input_file,
            str(output_dir),
            2025,
            11
        )

        # 結果を検証
        assert Path(result_file).exists()

        wb = openpyxl.load_workbook(result_file)
        ws = wb['交通費精算書']

        # ヘッダー情報が保持されているか
        assert ws['B2'].value == '株式会社RIPT'
        assert ws['B3'].value == '土屋　拓也'
        assert ws['B4'].value == datetime(2025, 11, 30)

        # 日付が更新されているか
        dates = []
        for row in range(6, 30):
            cell_value = ws[f'A{row}'].value
            if cell_value is None or cell_value == '交通費の合計':
                break
            if isinstance(cell_value, datetime):
                dates.append(cell_value)

        # 2025年11月の月水金は12日
        assert len(dates) == 12

        # すべて月水金であることを確認
        for date in dates:
            assert date.weekday() in [0, 2, 4]
            assert date.year == 2025
            assert date.month == 11

        print(f"\n✓ 成功: {result_file}")

    def test_実際のExcelファイルを2025年12月に更新(self, input_file, output_dir):
        """実際のExcelファイルを2025年12月の月水金に更新できること"""
        # 入力ファイルの存在確認
        if not Path(input_file).exists():
            pytest.skip(f"入力ファイルが存在しません: {input_file}")

        # 更新実行
        result_file = update_expense_dates(
            input_file,
            str(output_dir),
            2025,
            12
        )

        # 結果を検証
        wb = openpyxl.load_workbook(result_file)
        ws = wb['交通費精算書']

        # 申請日が12月末日になっているか
        assert ws['B4'].value == datetime(2025, 12, 31)

        # 日付が更新されているか
        dates = []
        for row in range(6, 30):
            cell_value = ws[f'A{row}'].value
            if cell_value is None or cell_value == '交通費の合計':
                break
            if isinstance(cell_value, datetime):
                dates.append(cell_value)

        # 2025年12月の月水金は14日
        assert len(dates) == 14

        print(f"\n✓ 成功: {result_file}")
