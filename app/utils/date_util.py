from datetime import datetime
from dateutil.relativedelta import relativedelta


"""
yyyy-mm-dd の翌月1日を返す
"""
def get_next_month(date_str: str) -> str:
    date = datetime.strptime(date_str, "%Y-%m-%d")

    next_month = date + relativedelta(months=1)

    return next_month.strftime("%Y-%m-%d")