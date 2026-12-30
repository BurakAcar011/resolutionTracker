# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. streak "python check.py" any time.
#
# My plan:
# 1. Complete one "level" of the program every day until all of the levels are done.
# 2. Once all the levels of making the functions are done, make the user-oriented main menu that can call and actually bring all the functions together
# 3. Test every feature and debug as needed
# 4. Congratulate myself on finishing the project

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    count = 0
    days = []
    try:
        resolution = resolution.lower()
    except AttributeError:
        print("That's not a valid resolution. Please enter a string.")
        return None

    try:
        for checkIn in checkins:
            if resolution == checkIn[1].lower() and checkIn[0] not in days:
                count += 1
                days.append(checkIn[0])
        return count
    except AttributeError:
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None
    


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    days = []
    try:
        resolution = resolution.lower()
    except AttributeError:
        print("That's not a valid resolution. Please enter a string.")
        return None

    try:
        for checkIn in checkins:
            if resolution == checkIn[1].lower():
                day = date.fromisoformat(checkIn[0])
                if day not in days:
                    days.append(day)
    except AttributeError:
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None

    days.sort()
    longest = 0
    streak = 0
    previous = None

#Longest streak
    for day in days:
        if previous is not None and day == previous + timedelta(days=1):
            streak += 1
        else:
            streak = 1
        if streak > longest:
            longest = streak
        previous = day

#Current streak
    current = 0
    day = date.fromisoformat(today)
    if day not in days:
        day -= timedelta(days=1)

    while day in days:
        current += 1
        day -= timedelta(days=1)

    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):

    checkInDays = []
    try:
        resolution = resolution.lower()
    except AttributeError:
        print("That's not a valid resolution. Please enter a string.")
        return None

    try:
        for checkIn in checkins:
            if resolution == checkIn[1].lower():
                day = date.fromisoformat(checkIn[0])
                if day not in checkInDays:
                    checkInDays.append(day)
    except AttributeError:
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None

    if not checkInDays:
        return (0, 0)

    checkInDays.sort()
    firstDay = checkInDays[0]
    todayDate = date.fromisoformat(today)
    if firstDay > todayDate:
        return (0, 0)

    longest = 0
    current = 0
    day = firstDay
    currentMonth = (day.year, day.month)
    freezeUsed = False

    while day <= todayDate:
        dayMonth = (day.year, day.month)
        if dayMonth != currentMonth:
            currentMonth = dayMonth
            freezeUsed = False

        if day in checkInDays:
            current += 1
            if current > longest:
                longest = current
        elif day < todayDate:
            if freezeUsed:
                current = 0
            else:
                freezeUsed = True

        day += timedelta(days=1)

    return (longest, current)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    
    checkInDays = []
    try:
        resolution = resolution.lower()
    except AttributeError:
        print("That's not a valid resolution. Please enter a string.")
        return None

    todayDate = date.fromisoformat(today)
    try:
        for checkIn in checkins:
            if resolution == checkIn[1].lower():
                day = date.fromisoformat(checkIn[0])
                if day <= todayDate and day not in checkInDays:
                    checkInDays.append(day)
    except AttributeError:
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None

    if not checkInDays:
        return (0, 0)

    checkInDays.sort()
    firstDay = checkInDays[0]
    weekStart = firstDay - timedelta(days=firstDay.weekday())
    currentWeek = todayDate - timedelta(days=todayDate.weekday())
    longest = 0
    current = 0

    while weekStart <= currentWeek:
        daysThisWeek = 0
        for day in checkInDays:
            if weekStart <= day < weekStart + timedelta(days=7):
                daysThisWeek += 1

        if daysThisWeek >= per_week:
            current += 1
            if current > longest:
                longest = current
        elif weekStart < currentWeek:
            current = 0

        weekStart += timedelta(days=7)

    return (longest, current)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
