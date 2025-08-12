def format_name(fist_name,last_name):
    if fist_name=="" or last_name=="":
        return "You did not provide valid inputs"
    formated_fist_name=fist_name.title()
    formated_last_name=last_name.title()
    return f"Result:{formated_fist_name}{formated_last_name}"
print(format_name(input("What is your First Name"),
input("What is your Last Name:")))