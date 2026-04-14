class AgeLowError(Exception):
    pass
class AgeTooHighError(Exception):
    pass

try :
    age = int(input("enter a age : "))
    if age < 10 :
        raise AgeLowError("your age is not valid for licence")
    elif age > 75:
        raise AgeTooHighError("your age is 75 to much ")
    else :
        ("you are eligible for pune RTO licence")

except AgeLowError as e:
    print(" error", e)

except AgeTooHighError as e:
    print("error", e)

except ValueError:
    print(" Invalid input. Please enter a number")

finally:
    print("successfull!!")