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
            if resolution == checkIn[1].lower() and checkIn[0] not in days:  #Same resolution on a new day?
                count += 1
                days.append(checkIn[0])  #Remember the day so its not counted twice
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
                day = date.fromisoformat(checkIn[0])  #Turn the text into a real date
                if day not in days:
                    days.append(day)
    except AttributeError:
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None

    days.sort()  #Oldest day first
    longest = 0
    streak = 0
    previous = None  #No day before the first one

#Longest streak
    for day in days:
        if previous is not None and day == previous + timedelta(days=1):  #Right after the last day?
            streak += 1
        else:
            streak = 1  
        if streak > longest: 
            longest = streak
        previous = day 

#Current streak
    current = 0
    day = date.fromisoformat(today) 
    if day not in days:  #No check in today yet, so start from yesterday
        day -= timedelta(days=1)

    while day in days:  #Count back until a day is missed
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

    if not checkInDays:  #No check ins means no streaks
        return (0, 0)

    checkInDays.sort()  #Oldest day first
    firstDay = checkInDays[0] 
    todayDate = date.fromisoformat(today)
    if firstDay > todayDate:  #Only future check ins?
        return (0, 0)

    longest = 0
    current = 0
    day = firstDay  #Start from the first check in
    currentMonth = (day.year, day.month)
    freezeUsed = False

    while day <= todayDate:  #For each day to today,
        dayMonth = (day.year, day.month)
        if dayMonth != currentMonth:  #New month, so get a new freeze
            currentMonth = dayMonth
            freezeUsed = False

        if day in checkInDays:  #Checked in today?
            current += 1
            if current > longest: 
                longest = current
        elif day < todayDate:  #Missed a day
            if freezeUsed:
                current = 0
            else:
                freezeUsed = True

        day += timedelta(days=1)  #Next day

    return (longest, current)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    
    checkInDays = []
    try:
        resolution = resolution.lower()  #Lowercase so capital letters don't matter
    except AttributeError: 
        print("That's not a valid resolution. Please enter a string.")
        return None

    todayDate = date.fromisoformat(today)  #Today as a real date
    try:
        for checkIn in checkins:
            if resolution == checkIn[1].lower():  #Same resolution?
                day = date.fromisoformat(checkIn[0])  #Turn the text into a real date
                if day <= todayDate and day not in checkInDays:  #Skip future days and repeats
                    checkInDays.append(day)
    except AttributeError:  
        print("That's not a valid resolution. Please enter a normal string resolution like a normal person.")
        return None
    except TypeError:
        print("That's not a valid checkin list.")
        return None

    if not checkInDays:  #No check ins means no streaks
        return (0, 0)

    checkInDays.sort()  #Oldest day first
    firstDay = checkInDays[0]  #The first check in
    weekStart = firstDay - timedelta(days=firstDay.weekday())  #Monday of the first week
    currentWeek = todayDate - timedelta(days=todayDate.weekday())  #Monday of this week
    longest = 0
    current = 0

    while weekStart <= currentWeek:  #Go week by week until this week
        daysThisWeek = 0
        for day in checkInDays:
            if weekStart <= day < weekStart + timedelta(days=7):  #Is the day in this week?
                daysThisWeek += 1

        if daysThisWeek >= per_week:  #Met the goal, so the streak goes up
            current += 1
            if current > longest:
                longest = current
        elif weekStart < currentWeek:
            current = 0

        weekStart += timedelta(days=7)  #Next week

    return (longest, current)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkIns, badLines).
def clean_log(lines, goals, today):
    checkIns = []
    badLines = []
    goalNames = []
    lineNumber = 0

    for name in goals:  
        goalNames.append(name.lower()) 

    for line in lines:  
        lineNumber += 1

        if type(line) != str:  #If not text, mark bad
            badLines.append(lineNumber)
            continue

        parts = line.split(",")

        if len(parts) != 2:  # If not 2 parts, mark bad
            badLines.append(lineNumber)
            continue

        dateText = parts[0].strip()  #The stripped date
        resolution = parts[1].strip().lower()  #The lowercase rseolution

        if resolution not in goalNames:  #If not one of the goals, mark bad
            badLines.append(lineNumber)
            continue

        if dateText.lower() == "undo": 
            found = False 
            position = len(checkIns) - 1  #Starting from the last checkin,

            while position >= 0 and found == False:  #Going backwards
                if checkIns[position][1] == resolution:  #If same resolution,
                    checkIns.pop(position)  #Remove the check in and stop the loop
                    found = True
                position -= 1 #Move back by one

            if found == False:  #If there was nothing to undo, mark bad
                badLines.append(lineNumber)
            continue


        goodDate = True 
        try:
            if "/" in dateText:  #m/d/y format
                month, day, year = dateText.split("/")  #Split to 3 parts
                checkInDate = str(date(int(year), int(month), int(day)))  #Make it YYYY-MM-DD format
                if len(year) != 4: 
                    goodDate = False
            else:  #Already in YYYY-MM-DD?
                checkInDate = str(date.fromisoformat(dateText))  #Check if it's a real date
                if len(dateText) != 10: 
                    goodDate = False

            if checkInDate > today:  #Future date?
                goodDate = False
        except ValueError:  #Not real date
            goodDate = False

        if goodDate:  #Save the checkin only if the date is good
            checkIns.append((checkInDate, resolution))
        else:  #If the date is bad, mark bad
            badLines.append(lineNumber)

    return (checkIns, badLines)


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    checkIns, badLines = clean_log(lines, goals, today)  #Clean the log before starting
    sortedRows = []
    rows = []

    for resolution in goals:
        days = days_done(checkIns, resolution) 
        goal = goals[resolution]

        if goal == "daily":
            longest, current = freeze_streaks(checkIns, resolution, today)
            unit = "days"
        else: 
            longest, current = weekly_streaks(checkIns, resolution, goal, today)
            unit = "weeks"

        sortedRows.append((-days, resolution, longest, current, unit))  #Most days first

    sortedRows.sort()  #Sort by dates then names

    #Put each row back in the good order and make the days positive like they're suposed to be
    for row in sortedRows:  
        rows.append((row[1], -row[0], row[2], row[3], row[4])) 

    return rows

if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
    print(daily_streaks(CHECKINS, "read", TODAY))
    print(freeze_streaks(CHECKINS, "read", TODAY))
    print(weekly_streaks(CHECKINS, "gym", GOALS["gym"], TODAY))
    print(clean_log(RAW_LOG, GOALS, TODAY))
    print(report(RAW_LOG, GOALS, TODAY))

#Yay!
