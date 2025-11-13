import calendar

# project to print the names of all months using the calendar module

print("List of all months:\n")

# the month name list in calendar starts from index 1
for month in calendar.month_name:
    if month:  # skips the empty string at index 0
        print(month)