"""月水金日付生成機能のテスト"""

from datetime import datetime
import pytest
from src.date_generator import get_mon_wed_fri_dates


class TestGetMonWedFriDates:
    """月水金の日付リスト生成のテスト"""

    def test_2025年11月の月水金を取得(self):
        """2025年11月の月水金の日付を正しく取得できること"""
        dates = get_mon_wed_fri_dates(2025, 11)

        # 2025年11月は月水金が12日ある
        assert len(dates) == 12

        # 最初の日付は11月3日(月)
        assert dates[0] == datetime(2025, 11, 3)

        # 最後の日付は11月28日(金)
        assert dates[-1] == datetime(2025, 11, 28)

        # すべて月水金であることを確認
        for date in dates:
            assert date.weekday() in [0, 2, 4], f"{date} は月水金ではありません"

    def test_2025年12月の月水金を取得(self):
        """2025年12月の月水金の日付を正しく取得できること"""
        dates = get_mon_wed_fri_dates(2025, 12)

        # 2025年12月は月水金が14日ある
        assert len(dates) == 14

        # 最初の日付は12月1日(月)
        assert dates[0] == datetime(2025, 12, 1)

        # 最後の日付は12月31日(水)
        assert dates[-1] == datetime(2025, 12, 31)

    def test_2026年1月の月水金を取得(self):
        """2026年1月の月水金の日付を正しく取得できること"""
        dates = get_mon_wed_fri_dates(2026, 1)

        # 2026年1月は月水金が13日ある
        assert len(dates) == 13

        # 最初の日付は1月2日(金)
        assert dates[0] == datetime(2026, 1, 2)

        # 最後の日付は1月30日(金)
        assert dates[-1] == datetime(2026, 1, 30)

    def test_戻り値の型がdatetimeのリストであること(self):
        """戻り値がdatetimeオブジェクトのリストであること"""
        dates = get_mon_wed_fri_dates(2025, 11)

        assert isinstance(dates, list)
        for date in dates:
            assert isinstance(date, datetime)

    def test_日付が昇順にソートされていること(self):
        """日付が昇順にソートされていること"""
        dates = get_mon_wed_fri_dates(2025, 11)

        for i in range(len(dates) - 1):
            assert dates[i] < dates[i + 1]

    def test_すべての日付が指定した月に含まれること(self):
        """すべての日付が指定した年月に含まれること"""
        year, month = 2025, 11
        dates = get_mon_wed_fri_dates(year, month)

        for date in dates:
            assert date.year == year
            assert date.month == month
