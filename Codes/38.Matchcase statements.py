# matchcase statements(switch) = An alternative to using many "elif" statements
#                                Execte some code is a value matches a 'case'
#                                Benefits : cleaner and syntac is more readable



def week(day):
    match day:
        case 1:
            return"It is Sunday"
        case 2:
            return"It is Monday"
        case 3:
            return"It is Tuesday"
        case 4:
            return"It is Wednesday"
        case 5:
            return"It is Thursday"
        case 6:
            return"It is Friday"
        case 7:
            return"It is Saturday"
        case _:
            return"Invalid day"
print(week(3))

def week_end(day):
    match day:
        case "Sunday"| "Saturday":
            return "It is a weekend"
    
        case "Monday"|"Tuesday"|"Wednesday"|"Thursday"|"Friday":
            return "It is a weekday"
print(week_end("Monday"))

# matchcase statements(switch) = An alternative to using many "elif" statements and "|" is the symbol used for or