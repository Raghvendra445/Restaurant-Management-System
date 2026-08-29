# import models
from models import *

while True:
    print("=======================================")
    print("      Restaurant Management System     ")
    print("=======================================")
    print("1. Staff")
    print("2. Admin")
    print("3. Exit")

    # -----------------------------------
    try:
        option = int(input("Enter Option : "))
    except ValueError:
        print("Invalid Choice")
        continue
    # -----------------------------------

    if option == 1:
        staff_panel()
    elif option == 2:
        admin_panel()
    elif option == 3:
        print('Thank you for visiting')
        exit()

    # ERROR :
    else:
        print('Invalid Choice')
    # -----------------------------------






















