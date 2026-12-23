# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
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
    return None


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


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
