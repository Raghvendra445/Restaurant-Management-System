import json
import random
import string
from datetime import datetime, timedelta

# json path
# -------------------------------------------------------
bookings_path = r"D:\Intership\Project\database\bookings.json"
staff_path = r"D:\Intership\Project\database\staff.json"
menu_path = r"D:\Intership\Project\database\menu.json"
customer_path = r"D:\Intership\Project\database\customer.json"
table_path = r"D:\Intership\Project\database\table.json"
# -------------------------------------------------------

bookings = []
table = []
customer = []
staff = []
menu = []

now = datetime.now()


# Staff Panel
def staff_panel():
    # ----------------------------------------
    try:
        with open(bookings_path, "r") as file:
            bookings = json.load(file)
        with open(staff_path, "r") as file:
            staff = json.load(file)
        with open(menu_path, "r") as file:
            menu = json.load(file)
        with open(customer_path, "r") as file:
            customer = json.load(file)
        with open(table_path, "r") as file:
            table = json.load(file)

    except FileNotFoundError:
        print("Staff Panel not found")
    # ----------------------------------------

    # --------------------
    staff_status = False
    staff_username = input("Enter staff username: ")
    staff_password = input("Enter staff password: ")

    # --------------------
    for data in staff:
        if data.get("Username") == staff_username and data.get("Password") == staff_password:
            staff_status = True
            print("\nStaffed Logged in Successfully")
            username = data.get("Username")
            break

    # ERROR
    if not staff_status:
        print("Staff Panel not found!")
    # --------------------

    while staff_status:
        print("\n==========================================")
        print("                Staff Panel                ")
        print("===========================================")
        print("1. View Menu")
        print("2. Create Order")
        print("3. View Orders")
        print("4. Table Booking")
        print("5. Table Manage")
        print("6. Leave Manage")
        print("7. Logout")

        # ------------------------------------
        try:
            option = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid Input!")
            continue
        # ------------------------------------

        if option == 1:
            print("\n==============================================")
            print("                    Drinks                   ")
            print("==============================================")

            print("\nHot")

            hot_items = [data for data in menu if data.get("category") == "Hot"]

            if not hot_items:
                print("Hot menu is empty!")
            else:
                for number, data in enumerate(hot_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            print("\nCold")

            cold_items = [data for data in menu if data.get("category") == "Cold"]

            if not cold_items:
                print("Cold menu is empty!")
            else:
                for number, data in enumerate(cold_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            print("\nDairy")

            alcoholic_items = [data for data in menu if data.get("category") == "Dairy"]

            if not alcoholic_items:
                print("Dairy menu is empty!")
            else:
                for number, data in enumerate(alcoholic_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")


        elif option == 2:

            print("\nHot")

            hot_items = [data for data in menu if data.get("category") == "Hot"]

            if not hot_items:
                print("Hot menu is empty!")
            else:
                for number, data in enumerate(hot_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            print("\nCold")

            cold_items = [data for data in menu if data.get("category") == "Cold"]

            if not cold_items:
                print("Cold menu is empty!")
            else:
                for number, data in enumerate(cold_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            print("\nDairy")

            alcoholic_items = [data for data in menu if data.get("category") == "Dairy"]

            if not alcoholic_items:
                print("Dairy menu is empty!")
            else:
                for number, data in enumerate(alcoholic_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            customers = {}

            customers["Customer_id"] = (
                ''.join(random.choices(string.ascii_letters + string.digits, k=5))
            )
            print("-----------------------------------------------------")
            customers["Customer_name"] = input("Enter Customer Name: ")
            if not customers["Customer_name"] == "":
                customers["Customer_bill"] = 0
                customers["Customer_order"] = []
                customers["Order_time"] = now.strftime("%d/%m/%Y %H:%M:%S")
            else:
                print("Enter Customer Name !")
                continue

            while True:
                cus_data = {}

                cus_data["c_order"] = input("Enter Order : ").title()
                if not cus_data["c_order"] == "":
                    try:
                        cus_data["quantity"] = int(input("Enter Quantity : "))
                    except:
                        print("Invalid Input!")
                        continue
                else:
                    print("First you have to add item!")
                    continue

                found = False

                for orders in menu:

                    if orders["item_name"] == cus_data["c_order"]:
                        cus_data["Item Price"] = orders["item_price"]
                        cus_data["Total"] = orders["item_price"] * cus_data["quantity"]

                        customers["Customer_order"].append(cus_data)

                        found = True

                        print("Item added Successfully!")

                        print(f"Item price : {orders['item_price']}")

                        customers["Customer_bill"] += cus_data["Total"]

                        break

                if not found:
                    print("This item is not available!")

                more_order = input("Want more order?(yes/no)").lower()

                if more_order == "no":
                    break

            customer.append(customers)
            print("---------------------------------------------")
            print("Ordered Successfully")
            print(f"Customer Id: {customers['Customer_id']}")
            print(f"Total Bill: ₹{customers['Customer_bill']}")
            print("---------------------------------------------")

            with open(customer_path, "w") as file:
                json.dump(customer, file, indent=4)

        elif option == 3:
            print("\n----- View Orders ------")
            print("1. View All Orders")
            print("2. View by Customer ID")
            print("3. Back")

            try:
                option = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input!")
                continue

            if option == 1:
                try:
                    for data in customer:
                        print(
                            f"Customer Id : {data['Customer_id']} | Customer Name : {data['Customer_name']} | Customer Bill : {data['Customer_bill']}")
                    print("------------------------------------------------------------------------")
                except KeyError:
                    print(f"No Data Found ! -------- Something Went Wrong !!!")

            elif option == 2:
                customersid_ = input("Enter Customer ID: ")
                found = False
                for data in customer:
                    if data["Customer_id"] == customersid_:
                        found = True
                        print("-------------------------------------------")
                        print("Details : ")
                        print(f"Customer Id : {data["Customer_id"]}")
                        print(f"Customer Name : {data["Customer_name"]}")
                        print(f"Customer Bill : {data["Customer_bill"]}")
                        print("Customer Order : ")
                        for item in data["Customer_order"]:
                            print(f"    Item : {item['c_order']}")
                            print(f"    Quantity : {item['quantity']}")
                            print(f"    Item Price : ₹{item['Item Price']}")
                            print(f"    Total : ₹{item['Total']}")
                            print("--------- x ----------")
                        print(f"Order Date/Time : {data["Order_time"]}")
                        break
                if not found:
                    print(f"No Such Id found !")

            elif option == 3:
                pass
            else:
                print("Invalid Option!")




        elif option == 4:

            print("=================================")
            print("         Table Booking           ")
            print("=================================")


            # =====================================================
            # CURRENTLY BOOKED TABLES
            # =====================================================

            print("---- Currently Booked ----")

            found_current = False
            for booking in bookings:
                try:
                    booking_start = datetime.strptime(
                        f"{booking['Date']} {booking['StartTime']}",
                        "%d/%m/%Y %I:%M %p"
                    )
                    booking_end = datetime.strptime(
                        f"{booking['Date']} {booking['EndTime']}",
                        "%d/%m/%Y %I:%M %p"
                    )

                    # Check whether booking is currently active
                    if booking_start <= now < booking_end:
                        found_current = True

                        print(f" Table Number : {booking['TableNo']}")

                        print(f" Booked by : {booking['CustomerName']}")

                        print(f" Date : {booking['Date']}")

                        print(

                            f" Timing : {booking['StartTime']} "

                            f"to {booking['EndTime']}"

                        )

                        print("")

                except (ValueError, KeyError, TypeError) as e:
                    print("Booking data error:", e)
                    continue

            if not found_current:
                print("No Table is currently booked !!!")

            # =====================================================
            # ALL FUTURE BOOKINGS
            # =====================================================

            print("\n---- All Future Bookings ----")

            found_future = False

            for booking in bookings:
                try:
                    booking_start = datetime.strptime(
                        f"{booking['Date']} {booking['StartTime']}",
                        "%d/%m/%Y %I:%M %p"
                    )

                    if booking_start >= now:
                        found_future = True
                        print(f" Table Number : {booking['TableNo']}")
                        print(f" Booked by : {booking['CustomerName']}")
                        print(f" Date : {booking['Date']}")
                        print(
                            f" Timing : {booking['StartTime']} "
                            f"to {booking['EndTime']}"
                        )
                        print("")

                except (ValueError, KeyError, TypeError):

                    continue

            if not found_future:
                print("No Future Booking !!!")

            # =====================================================
            # SHOW TABLES
            # =====================================================
            print("---- Available Tables ----")

            found_active = False

            for data in table:

                if data["status"] == "Active":
                    found_active = True

                    print(f" Table Number : {data['TableNo']}")

            if not found_active:
                print("No Active Table Available !!!")


            # =====================================================
            # SELECT TABLE
            # =====================================================

            try:
                table_number = int(
                    input("Enter Table Number : ")
                )

            except ValueError:
                print("Invalid Table Number !")
                continue

            # Check table exists
            table_found = False
            for data in table:
                if data["TableNo"] == table_number:
                    table_found = True
                    break
            if not table_found:
                print("No Such Table Found !")
                continue

            # =====================================================
            # CUSTOMER NAME
            # =====================================================

            customer_name = input(
                "Enter Customer Name : "
            )

            # =====================================================
            # CUSTOMER MOBILE
            # =====================================================

            try:
                customer_number = int(
                    input("Enter Customer Mobile Number : ")
                )

            except ValueError:
                print("Invalid Mobile Number!")
                continue

            # =====================================================
            # DATE
            # =====================================================

            booking_date = input(
                "Enter Date (DD/MM/YYYY) : "
            ).strip()

            try:
                booking_date_obj = datetime.strptime(
                    booking_date,
                    "%d/%m/%Y"
                ).date()


            except ValueError:
                print("Invalid Date Format!")
                print("Please use DD/MM/YYYY")
                continue

            # =====================================================
            # PAST DATE CHECK
            # =====================================================

            today = datetime.now().date()
            if booking_date_obj < today:
                print(
                    "You cannot book a table for a past date!"
                )
                continue

            # =====================================================
            # TIME
            # =====================================================

            start_time = input(
                "Enter Table Time (HH:MM AM/PM) : "
            ).strip().upper()

            try:
                start_time_obj = datetime.strptime(
                    start_time,
                    "%I:%M %p"
                ).time()

            except ValueError:
                print("Invalid Time Format!")
                print("Example: 04:00 PM")
                continue

            # =====================================================
            # COMBINE DATE + TIME
            # =====================================================
            booking_start = datetime.combine(
                booking_date_obj,
                start_time_obj
            )

            # =====================================================
            # PAST TIME CHECK
            # =====================================================

            if booking_start < now:
                print(
                    "This booking time has already passed!"
                )
                continue

            # =====================================================
            # BOOKING = 1 HOUR
            # =====================================================
            booking_end = booking_start + timedelta(hours=1)

            # Store AM/PM format
            start_time_saved = booking_start.strftime(
                "%I:%M %p"
            )

            end_time_saved = booking_end.strftime(
                "%I:%M %p"
            )

            # =====================================================
            # CHECK OVERLAPPING BOOKINGS
            # =====================================================

            overlap = False
            for booking in bookings:
                # Different table → no conflict
                if booking["TableNo"] != table_number:
                    continue
                # Different date → no conflict
                if booking["Date"] != booking_date:
                    continue

                try:
                    existing_start = datetime.strptime(
                        f"{booking['Date']} {booking['StartTime']}",
                        "%d/%m/%Y %I:%M %p"
                    )

                    existing_end = datetime.strptime(
                        f"{booking['Date']} {booking['EndTime']}",
                        "%d/%m/%Y %I:%M %p"
                    )


                except (ValueError, KeyError, TypeError) as e:
                    print("Existing booking data error:", e)
                    continue

                # =================================================
                # OVERLAP CONDITION
                # =================================================

                if (
                        booking_start < existing_end
                        and booking_end > existing_start
                ):
                    overlap = True
                    print("")
                    print("=================================")
                    print("       TABLE ALREADY BOOKED      ")
                    print("=================================")

                    print(f"Table Number : {table_number}")
                    print(f"Booked By : {booking['CustomerName']}")
                    print(f"Date : {booking['Date']}")
                    print(
                        f"Timing : {booking['StartTime']} "
                        f"to {booking['EndTime']}"
                    )
                    print("=================================")
                    break

            # =====================================================
            # STOP IF OVERLAPPING
            # =====================================================

            if overlap:
                print(
                    "Please select another time or table."
                )
                continue

            # =====================================================
            # CREATE BOOKING
            # =====================================================

            new_booking = {

                "TableNo": table_number,

                "CustomerName": customer_name,

                "CustomerNumber": customer_number,

                "Date": booking_date,

                "StartTime": start_time_saved,

                "EndTime": end_time_saved

            }

            # Add booking
            bookings.append(new_booking)

            # =====================================================
            # SAVE
            # =====================================================

            with open(bookings_path, "w") as file:
                json.dump(bookings,file,indent=4)

            # =====================================================
            # SUCCESS
            # =====================================================

            print("")

            print("=================================")
            print("       Booking Successful        ")
            print("=================================")

            print(f"Table Number : {table_number}")

            print(f"Customer : {customer_name}")

            print(f"Date : {booking_date}")

            print(

                f"Timing : {start_time_saved} "

                f"to {end_time_saved}"

            )

            print("=================================")
        elif option == 5:
            print("=================================")
            print("           Table Manage         ")
            print("=================================")
            print("1. Update Status")
            print("2. Back")
            try:
                option = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input!")
                continue

            if option == 1:
                print("---- Booked Tables ----")
                found_inactive = False
                for data in table:
                    if data["status"] == "Inactive":
                        found_inactive = True
                        print(f" Table Number : {data['TableNo']}")
                        print("")

                if not found_inactive:
                    print("No Table is booked !!!")

                print("---- Active Tables ----")
                found_active = False
                for data in table:
                    if data["status"] == "Active":
                        found_active = True
                        print(f" Table Number : {data['TableNo']}")
                if not found_active:
                    print("No Active Table Available !!!")

                try:
                    tab_num = int(input("Enter Table Number : "))
                except ValueError:
                    print("Invalid Input!")
                    continue

                table_found = False
                for data in table:
                    if data["TableNo"] == tab_num:
                        table_found = True
                        if data["status"] == "Inactive":
                            data["status"] = "Active"
                            data["Booked by"] = None
                            data["Timing"] = None
                            data["Date"] = None
                            print("Table Status Updated Successfully!!")
                            break
                        else:
                            print("Table is already Active !")
                            break
                if not table_found:
                    print("No Such Table Found !")
                    break

                with open(table_path, "w") as file:
                    json.dump(table, file, indent=4)
            elif option == 2:
                continue
            else:
                print("Invalid Option!")
        elif option == 6:
            print("\n----- Leave Manage ------")
            print("1. Want Leave")
            print("2. Change Leave Status")
            print("3. Back")

            try:
                option = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input!")
                continue

            if option == 1:
                found_staff = False
                for data in staff:
                    if data.get("Username") == username:
                        found_staff = True

                        if data.get("leave") == "Approved":
                            print("Your Leave is already Approved!")
                            continue

                        elif data.get("leave") == "Pending":
                            print("Your Leave Request is already Pending!")
                            continue

                        elif data.get("leave") == "Declined":
                            print("Your Leave Request is Declined!")
                            data["leave"] = "none"
                            continue

                        elif data.get("status") == "Active":

                            try:
                                days = int(input("How many days leave do you want? : "))

                                if days <= 0:
                                    print("Days must be greater than 0!")
                                    break

                                data["leave"] = "Pending"
                                data["leave_days"] = days

                                print("Leave request sent to Admin!")

                            except ValueError:
                                print("Wrong Input!")

                        else:
                            print("You cannot request leave because your account is inactive.")

                        break

                if not found_staff:
                    print("Staff not found!")

                with open(staff_path, "w") as file:
                    json.dump(staff, file, indent=4)

            elif option == 2:

                for data in staff:

                    if data.get("Username") == username:

                        if data.get("leave") == "Approved":
                            print("Your Leave is Approved!")
                            change = input("Do you want to change status (yes/no)").lower()

                            if change == "yes":
                                data["leave"] = "None"
                                print("Leave status updated successfully!")
                            else:
                                continue

                        elif data.get("leave") == "Declined":
                            data["leave"] = "None"
                            print("Your Leave was Declined!")

                        elif data.get("leave") == "Pending":
                            print("Your Leave is still Pending!")

                        else:
                            print("You have not requested any leave.")

                        break
                    with open(staff_path, "w") as file:
                        json.dump(staff, file, indent=4)

                else:
                    print("Staff not found!")

                with open(staff_path, "w") as file:
                    json.dump(staff, file, indent=4)

            elif option == 3:
                break

            else:
                print("Invalid Choice!")
        elif option == 7:
            print("\n Staffed Logged out Successfully")
            print("")
            return
        else:
            print("Invalid Option!")
