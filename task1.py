from datetime import datetime


def get_days_from_today(date):
    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return None
    
    today = datetime.today().date() 
    difference = today - given_date
    return difference.days

print(get_days_from_today("2025-12-03"))
   