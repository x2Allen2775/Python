# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1.try, 2.except, 3.finally
# we can divide the code in to the above categoruies of try except and finally

#for eg


try:
    number=int(input("Enter a no.: "))
    print(1/number)
#now this code is considered dangerous as user can enter anything zero or a character other than a number
#hence we will put this in try section
except ZeroDivisionError:
    print("Enter other than 0")
    #now all the type of error that can happer we should put in except means agar 0 se divide wala error hoga to ye wala code karna etc
except ValueError:
    print("Enter only numbers pls.")
#we can also directly use ((((((((((except Exception:))))) which will combine all the error ans will be a broad set of errors inspite we shoukld address each error individually and also this is considered a bad practise
#now finally wala block this will run even when no error and its like a clean up0
finally:
    print("Do some clean up")
    