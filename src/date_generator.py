"""月水金の日付を生成するモジュール"""

from datetime import datetime
import calendar


def get_mon_wed_fri_dates(year: int, month: int) -> list[datetime]:
    """
    指定した年月の月水金の日付リストを返す

    Args:
        year: 年
        month: 月

    Returns:
        月水金の日付リスト（datetime型）

    Examples:
        >>> dates = get_mon_wed_fri_dates(2025, 11)
        >>> len(dates)
        12
        >>> dates[0]
        datetime.datetime(2025, 11, 3, 0, 0)
    """
    # その月の日数を取得
    last_day_num = calendar.monthrange(year, month)[1]

    dates = []
    for day in range(1, last_day_num + 1):
        date = datetime(year, month, day)
        # 月曜日=0, 水曜日=2, 金曜日=4
        if date.weekday() in [0, 2, 4]:
            dates.append(date)

    return dates
