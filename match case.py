#match case statement (switch): an alternative to using many 'elif' statements
#execute some code if a vlue matches a 'case'
#benefits:cleaner and syntax is more readable

# seedhi baat no bakwaas is if and elif ki jagah case no.: and else ki jagah case_:
# for example
def dayofweek(day):
    match day:
      case 1:
        return "sunday"
    match day:
      case 2:
        return "monday"
    match day:
      case 3:
        return "tuesday"
    match day:
      case 4:
        return "wednesday"
    match day:
      case 5:
        return "thursday"
    match day:
      case 6:
        return "friday"
    match day :
      case 7:
        return "saturday"
    match day:
      case _:
        return "invalid"

print(dayofweek(1))

#yaha case no ki jaha case "" bhi hosakta hai kyuki agar ham strg ko equate karre ho kisi text se jise ki boolean nikle etc

# agar match case me hame or use karna ho to uske liye or ki jagah vertical line use karni hogi |
# for example
def is_weekend(day):
    match day:
        case "Saturday" | "Sunday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return False
        case _:
            return False

print(is_weekend("Monday"))
