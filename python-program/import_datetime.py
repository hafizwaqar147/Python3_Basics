import datetime

# 1. Get current date and time (naive, no timezone)
now = datetime.datetime.now()
print("Current date and time:", now)

# 2. Get only the current date
today = datetime.date.today()
print("Today's date:", today)

# 3. Create a specific date (e.g., birthday)
birthday = datetime.date(1990, 5, 17)
print("Birthday date:", birthday)

# 4. Calculate days between today and birthday
days_since_birthday = (today - birthday).days
print("Days since birthday:", days_since_birthday)

# 5. Format current date and time to a readable string
formatted_now = now.strftime("%A, %B %d, %Y %I:%M %p")
print("Formatted current date and time:", formatted_now)

# 6. Convert string to datetime object
date_str = "2025-12-25 15:30:00"
dt_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print("Converted string to datetime object:", dt_obj)

# 7. Convert string to date object
date_only_str = "2025-12-25"
date_obj = datetime.datetime.strptime(date_only_str, "%Y-%m-%d").date()
print("Converted string to date object:", date_obj)

# 8. Convert string to time object
time_only_str = "15:30:00"
time_obj = datetime.datetime.strptime(time_only_str, "%H:%M:%S").time()
print("Converted string to time object:", time_obj)

# 9. Add timezone info to datetime (UTC)
timezone_utc = datetime.timezone.utc
dt_aware = dt_obj.replace(tzinfo=timezone_utc)
print("Datetime with UTC timezone:", dt_aware)

# 10. Create a timezone with offset (e.g., UTC+5:30)
ist = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
dt_ist = dt_aware.astimezone(ist)
print("Datetime converted to IST timezone:", dt_ist)

# 11. Format datetime with timezone info
formatted_tz = dt_ist.strftime("%A, %B %d, %Y %I:%M %p %Z%z")
print("Formatted datetime with timezone info:", formatted_tz)