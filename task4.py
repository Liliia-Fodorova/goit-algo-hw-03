from datetime import datetime, timedelta


users = [
    {"name": "John", "birthday": "1985.12.25"},
    {"name": "Jane", "birthday": "1990.12.26"},
    {"name": "Anna", "birthday": "1995.12.27"},
    {"name": "Mark", "birthday": "1988.12.30"},
    {"name": "Alex", "birthday": "1992.01.10"},
    {"name": "Olga", "birthday": "1987.12.31"},
    {"name": "Peter", "birthday": "1993.01.01"},
    {"name": "Maria", "birthday": "1996.12.24"}
]

def get_upcoming_birthdays(users):
    today = datetime.today().date()

    upcoming_birthdays = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday.replace(year=today.year + 1)

        days_until_birthday = (birthday_this_year - today).days

        if 0 <= days_until_birthday <= 6:
            weekday = birthday_this_year.weekday()
            congratulation_date = birthday_this_year
 
            if weekday >= 5:
                congratulation_date = birthday_this_year + timedelta(days=7 - weekday)

            formatted_date = congratulation_date.strftime("%Y.%m.%d")    
            
            birthday_info = {
            "name": user["name"],
            "congratulation_date": formatted_date
            }
            upcoming_birthdays.append(birthday_info)

    return upcoming_birthdays

print(get_upcoming_birthdays([]))
print(get_upcoming_birthdays(users))
print(len(get_upcoming_birthdays(users)))