import json
from datetime import datetime

# ---------------------------------------------------------
admin_path = r"D:\Intership\Project\database\admin.json"
staff_path = r"D:\Intership\Project\database\staff.json"
menu_path = r"D:\Intership\Project\database\menu.json"
customer_path = r"D:\Intership\Project\database\customer.json"
table_path = r"D:\Intership\Project\database\table.json"
# ---------------------------------------------------------

# lists
table = []
customer = []
admin = []
staff = []
menu = []

# Current Date and time
now = datetime.now()


def admin_panel():  # Admin Panel

    # json file load
    try:
        with open(admin_path, "r") as file:
            admin = json.load(file)
        with open(staff_path, "r") as file:
            staff = json.load(file)
        with open(menu_path, "r") as file:
            menu = json.load(file)
        with open(customer_path, "r") as file:
            customer = json.load(file)
        with open(table_path, "r") as file:
            table = json.load(file)
    except FileNotFoundError:
        print("No Admin Data Found")
    # -----------------------------------------------

    # -----------------------------------------------
    admin_status = False
    admin_name = input("Enter Admin Username : ")  # Admin Username
    admin_pwd = input("Enter Admin Password : ")  # Admin Password

    for data in admin:
        if data.get("admin_name") == admin_name and data.get("admin_pwd") == admin_pwd:
            print("\nAdmin Logged in Successfully!")  # Admin Logged in
            admin_status = True
            break
    if not admin_status:
        print("--------------------")
        print("Invalid Credentials!")
        print("--------------------")
        # -----------------------------------------------

    while admin_status:
        print("\n=======================================")
        print("              ADMIN PANEL                ")
        print("=======================================")
        print("1. Manage Staff")
        print("2. Manage Menu")
        print("3. Manage Categories")
        print("4. Manage Orders")
        print("5. View Customers")
        print("6. View Table Booking")
        print("7. Logout")
        print("=======================================")
        try:
            option = int(input('Enter Choice : '))
        except ValueError:
            print("Invalid input! Returning to Admin Menu.")
            continue

        print("=======================================")

        # -----------------------------------------------------------------------------
        # -----------------   Option 1 : MANAGE STAFF   --------------------------------
        # -----------------------------------------------------------------------------
        if option == 1:  # Manage Menu
            print("1.Add Staff")
            print("2.View Staff")
            print("3.Update Staff")
            print("4.Delete Staff")
            print("5.Staff who wants leave")
            print("6.Back")
            try:
                choice = int(input('Enter Choice : '))
            except ValueError:
                print("Invalid Choice!")
                continue

            # ---------------------------
            # 1. ADD STAFF
            # ---------------------------
            if choice == 1:
                staffs = {}
                print("\n=======================================")
                print('             Add Staff                   ')
                print("=======================================")

                staffs["Name"] = input('Enter Staff Name : ')  # Staff Name

                # ---------------------------
                try:
                    staffs["Age"] = int(input('Enter Age : '))  # Staff Age
                except ValueError:
                    staffs["Age"] = 0
                # ---------------------------

                # ---------------------------
                try:
                    staffs["Contact"] = int(input('Enter Mobile Number : '))  # Staff Contact
                except ValueError:
                    staffs["Contact"] = 0
                # ---------------------------

                # ---------------------------
                staffs["Username"] = input('Enter username(not capital) : ').lower()  # Staff Username
                staffs["Password"] = input('Enter password : ')  # Staff Password
                staffs["JoinDate"] = now.strftime("%d/%B/%Y %H:%M:%S %p %A")  # Staff Join Date/Time
                staffs["status"] = "Active"  # Staff Status
                staffs["leave"] = "None"  # Staff Leave Status
                # ---------------------------

                # ---------------------------
                if not staffs["Username"] == "" or not staffs["Password"] == "":
                    staff.append(staffs)  # If not empty then append
                else:
                    print("All fields are compulsory!!!!")
                    continue
                # ---------------------------

                # ---------------------------
                with open(staff_path, "w") as file:  # json data write
                    json.dump(staff, file, indent=4)
                # ---------------------------
                print(f"Staff : {staffs['Name']} registered successfully...")

            # ---------------------------------
            # 2. View Staff
            # ---------------------------------
            elif choice == 2:
                print("\n--- Staff List ---")
                if not staff:
                    print("No staff registered yet.")
                # ---------------------------------
                for number, data in enumerate(staff, start=1):
                    print(f"{number}. {data.get('Username')} ({data.get('Name')})")
                # ---------------------------------

            # ---------------------------------
            # 3. Update Staff
            # ---------------------------------
            elif choice == 3:
                naam = input('Enter Staff Username To Search : ')  # Staff Username
                found = False
                # ---------------------------------
                for data in staff:
                    if data.get("Username") == naam:
                        found = True
                        print("What You want to update?")
                        print("1.Name")
                        print("2.Mobile Number")
                        print("3.Username")
                        print("4.Password")
                        # ---------------------------------

                        # ---------------------------------
                        try:
                            options = int(input('Enter Choice : '))  # Enter Choice
                        except ValueError:
                            print("Invalid Choice!")
                            break
                        # ---------------------------------

                        # ---------------------------------
                        # Staff Name Update
                        # ---------------------------------
                        if options == 1:
                            data["Name"] = input("Enter new name : ")
                            print("Name Updated Successfully")
                        # ---------------------------------

                        # ---------------------------------
                        # Staff Mobile Number Update
                        # ---------------------------------
                        elif options == 2:
                            try:
                                data["Contact"] = int(input('Enter new mobile number : '))
                                print("Mobile Number Updated Successfully")
                            except ValueError:
                                print("Invalid Mobile Number !!!")
                                break
                        # ---------------------------------

                        # ---------------------------------
                        # Staff Username Update
                        # ---------------------------------
                        elif options == 3:
                            data["Username"] = input("Enter new username : ")
                            print("Username Updated Successfully")


                        # ---------------------------------
                        # Staff Password Update
                        # ---------------------------------
                        elif options == 4:
                            data["Password"] = input("Enter new password : ")
                            print("Password Updated Successfully")
                        else:
                            print("Invalid choice !")
                        # ---------------------------------

                        # Json data write
                        # ---------------------------------
                        with open(staff_path, "w") as file:
                            json.dump(staff, file, indent=4)
                        # ---------------------------------
                        break
                        # function stop after json update

                # ERROR:
                # ---------------------------------
                if not found:
                    print("Staff username not found !")
                # ---------------------------------


            # --------------------------
            # Delete Staff
            # --------------------------
            elif choice == 4:
                delete = input('Enter Username to delete : ')
                found = False
                # --------------------------
                for data in staff:
                    if data.get("Username") == delete:
                        found = True
                        staff.remove(data)
                    # --------------------------

                    # -----------------------------------
                    with open(staff_path, "w") as file:
                        json.dump(staff, file, indent=4)
                    # -----------------------------------
                    print("Staff Member Deleted Successfully")
                    # -----------------------------------
                    break

                # ERROR
                # -----------------------------------
                if not found:
                    print("Staff username not found !")
                # -----------------------------------

            # -----------------------------------
            # LEAVE MANAGE
            # -----------------------------------
            elif choice == 5:
                print("\n=================================")
                print("          Leave Manage")
                print("=================================")

                found_pending = False

                # -----------------------------------
                for data in staff:
                    if data.get("leave") == "Pending":
                        found_pending = True

                        print("\n---------------------------------")
                        print("Username :", data.get("Username"))
                        print("Status   :", data.get("status"))
                        print("Leave    :", data.get("leave"))
                        print("---------------------------------")

                        print("1. Approve")
                        print("2. Decline")
                        print("3. Ignore")

                        # -----------------------------------
                        try:
                            option = int(input("Enter Choice : "))
                        except ValueError:
                            print("Invalid Input!")
                            continue
                        # -----------------------------------

                        # If Leave approved
                        # -----------------------------------
                        if option == 1:
                            data["leave"] = "Approved"
                            data["status"] = "Inactive"
                            print(f"Leave Approved for {data.get('Username')}!")
                        # -----------------------------------

                        # If Leave Declined
                        # -----------------------------------
                        elif option == 2:
                            data["leave"] = "Declined"
                            print(f"Leave Declined for {data.get('Username')}!")
                        # -----------------------------------

                        # If Leave Ignored
                        # -----------------------------------
                        elif option == 3:
                            print("Leave Request Ignored.")
                            continue
                        # -----------------------------------

                        # ERROR
                        # -----------------------------------
                        else:
                            print("Invalid Choice!")
                        # -----------------------------------

                        # JSON DATA LOAD
                        # -----------------------------------
                        with open(staff_path, "w") as file:
                            json.dump(staff, file, indent=4)
                        # -----------------------------------

                # ERROR:
                # -----------------------------------
                if not found_pending:
                    print("No Pending Leave Requests!")
            # -----------------------------------

            # -----------------------------------
            # OPTION 6 : Back to menu
            # -----------------------------------
            elif choice == 6:
                continue
            # -----------------------------------

        # -----------------------------------------------------------------------------
        #                       MANAGE STAFF END HERE
        # -----------------------------------------------------------------------------

        # -----------------------------------------------------------------------------
        # --------------                MANAGE MENU           -------------------------
        # -----------------------------------------------------------------------------

        # Option 2
        # ----------------------
        elif option == 2:
            print("\n==============================================")
            print("                    Drinks")
            print("==============================================")

            # Hot category
            # --------------------------------------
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
            # ------------------------------------------

            # Cold Category
            # ------------------------------------------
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
            # ------------------------------------------

            # Dairy Products
            # --------------------------------------

            print("\nDairy")

            dairy_items = [data for data in menu if data.get("category") == "Dairy"]

            if not dairy_items:
                print("Dairy menu is empty!")
            else:
                for number, data in enumerate(dairy_items, start=1):
                    print("--------------------------------------------------")
                    item = data.get("item_name")
                    price = data.get("item_price")
                    print(f"{number}. {item:<25} | {'Price:':<10}{price:<10}")

            # -----------------------------------------

        # --------------------------------------------------------------------
        #                      MANAGE MENU CATEGORIES
        # --------------------------------------------------------------------

        # Option 3
        # ---------------------------------------
        elif option == 3:
            print("Manage Categories")
            print("1. Add Item in menu?")
            print("2. Remove Item in menu?")
            print("3. Back")

            # ----------------------
            try:
                option = int(input("Enter Choice : "))
            except ValueError:
                print("Invalid Choice!")
            # ----------------------

            # Add Items
            # ----------------------
            if option == 1:
                print("Select Category : ")
                print("1. Hot")
                print("2. Cold")
                print("3. Dairy")
                # ----------------------

                # ----------------------
                try:
                    select = int(input("Enter Category : "))
                    print("Note: Write First Letter Capital Of Each Word")
                except ValueError:
                    print("Invalid Input!")
                    continue
                # ----------------------

                # Option 1 For Add Hot Categories
                # ----------------------
                if select == 1:
                    menus = {"category": "Hot", "item_name": input("Enter Item Name : "),
                             "item_price": int(input("Enter Item Price : "))}
                    menu.append(menus)

                    with open(menu_path, "w") as file:
                        json.dump(menu, file, indent=4)
                    print("Menu Updated Successfully")
                # ----------------------

                # Option 2 For Add Cold Categories
                # ----------------------
                elif select == 2:
                    menus = {"category": "Cold", "item_name": input("Enter Item Name : "),
                             "item_price": int(input("Enter Item Price : "))}
                    menu.append(menus)

                    with open(menu_path, "w") as file:
                        json.dump(menu, file, indent=4)
                    print("Menu Updated Successfully")
                # ----------------------

                # Option 3 For Add Dairy Category
                # ----------------------
                elif select == 3:
                    menus = {"category": "Dairy", "item_name": input("Enter Item Name : "),
                             "item_price": int(input("Enter Item Price : "))}
                    menu.append(menus)
                    # ----------------------

                    # Json load
                    # --------------------------------------------
                    with open(menu_path, "w") as file:
                        json.dump(menu, file, indent=4)
                    # --------------------------------------------

                    # --------------------------------------------
                    print("Menu Updated Successfully")
                    # --------------------------------------------

                # ERROR
                # --------------------------------------------
                else:
                    print("Invalid Choice!")
                # --------------------------------------------

            # OPTION 2 : Delete Item from menu
            # ----------------------------------------
            elif option == 2:
                print("Which Category Item You Wants to Delete ?")
                print("1. Hot")
                print("2. Cold")
                print("3. Dairy")

                # ----------------------------------------
                try:
                    option = int(input("Enter Choice : "))
                except ValueError:
                    print("Invalid Choice!")
                    break
                # ----------------------------------------

                # ----------------------------------------
                for data in menu:

                    # Delete Hot items
                    if option == 1:
                        if data.get("category") == "Hot":
                            print(data)
                            remove_item = input("Enter Item Name To Remove : ")
                            if data.get("item_name") == remove_item:
                                menu.remove(data)
                                print("Item Removed Successfully")
                                break
                            else:
                                print("Invalid Item Name!")
                                break
                    # ----------------------------------------

                    # Delete Cold items
                    elif option == 2:
                        if data.get("category") == "Cold":
                            print(data)
                            remove_item = input("Enter Item Name To Remove : ")
                            try:
                                if data.get("item_name") == remove_item:
                                    menu.remove(data)
                            except KeyError:
                                print("Invalid Item Name!")

                            print("Item Removed Successfully")
                    # ----------------------------------------

                    # Option 3 : Delete Dairy Products
                    elif option == 3:
                        if data.get("category") == "Dairy":
                            print(data)
                            remove_item = input("Enter Item Name To Remove : ")
                            try:
                                if data.get("item_name") == remove_item:
                                    menu.remove(data)
                            except KeyError:
                                print("Invalid Item Name!")
                            print("Item Removed Successfully")
                    # ----------------------------------------

        # -----------------------------------------------------------------------------
        #                           MANAGE ORDERS
        # -----------------------------------------------------------------------------
        elif option == 4:
            print("\n=====================================")
            print("             Manage Orders           ")
            print("=====================================")
            print("1. View All Orders")
            print("2. Search Order")
            print("3. Back")

            # -------------------------------------
            try:
                option = int(input("Enter Choice : "))
            except ValueError:
                print("Invalid Choice!")
                break
            # -------------------------------------

            # OPTION 1 : View All Orders
            # -------------------------------------
            if option == 1:
                # -------------------------------------
                try:
                    for data in customer:
                        print(
                            f"Customer Name : {data['Customer_name']} | Customer Bill : {data['Customer_bill']} | Date : {data['Order_time']}")
                    print(
                        "-----------------------------------------------------------------------------------------------")
                except KeyError:
                    print(f"No Data Found ! -------- Something Went Wrong !!!")
                # -------------------------------------

            # OPTION 2 : View Order by Customer Id
            # -------------------------------------
            elif option == 2:
                cust_id = input("Enter Customer ID: ")
                found = False
                # -------------------------------------
                for data in customer:
                    if data["Customer_id"] == cust_id:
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
                        # -------------------------------------
                        break

                # ERROR :
                # -------------------------------------
                if not found:
                    print(f"No Such Id found !")
                # -------------------------------------


            # ---------------------------------
            #               BACK
            # ---------------------------------
            elif option == 3:
                continue
            # ---------------------------------

            # ERROR
            # ---------------------------------
            else:
                print("INVALID CHOICE!")
            # ---------------------------------

        # ---------------------------------------------------------------------------
        #                       VIEW CUSTOMER
        # ---------------------------------------------------------------------------

        # OPTOIN 5 :
        # ------------------------------
        elif option == 5:
            print("\n=====================================")
            print("              Customers              ")
            print("=======================================")
            print("1. View all Customers")
            print("2. View by Customer id")
            print("3. Back")

            # ------------------------------
            try:
                option = int(input("Enter Choice : "))
            except ValueError:
                print("Invalid Input!")
                continue
            # ------------------------------

            # View All Orders
            # ------------------------------
            if option == 1:

                # ------------------------------
                try:
                    print("----------------------------------------------------------------")
                    print(f"{"Customer Id":<15} | {"Customer Name":<16} ")
                    print("----------------------------------------------------------------")
                    for number, data in enumerate(customer, start=1):
                        Id = data["Customer_id"]
                        Naam = data["Customer_name"]
                        print(f"{number}. {Id:<12} | {Naam:<16}")
                except KeyError:
                    print("No Data Found !")
                    break
                # ------------------------------

            # View by customer id
            # ----------------------------------------
            elif option == 2:
                cust_id = input("Enter Customer ID: ")
                found = False

                # ----------------------------------------
                for data in customer:
                    if data["Customer_id"] == cust_id:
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
                        # ----------------------------------------

                # ERROR
                # ----------------------------------------
                if not found:
                    print(f"No Such Id found !")
                # ----------------------------------------

            # BACK
            elif option == 3:
                continue


        # ------------------------------------------------------------------------
        #                           TABLE BOOKING
        # ------------------------------------------------------------------------
        elif option == 6:
            print("=================================")
            print("         Table Booking           ")
            print("=================================")

            print("---- Inactive ----")
            found_inactive = False
            # ------------------
            for data in table:
                if data["status"] == "Inactive":
                    found_inactive = True
                    print(f" Table Number : {data['TableNo']}")
                    print(f" Booked by : {data['Booked by']}")
                    print(f" Date : {data['Date']}")
                    print(f" Timing : {data['Timing']}")
                    print("")

            if not found_inactive:
                print("No Table is booked !!!")
            # ------------------

            print("---- Active ----")
            found_active = False

            # ------------------
            for data in table:
                if data["status"] == "Active":
                    found_active = True
                    print(f" Table Number : {data['TableNo']}")

            if not found_active:
                print("No Active Table Available !!!")
            # ------------------

        # -----------------------------------------------------
        #                   LOGOUT ADMIN
        # -----------------------------------------------------
        elif option == 7:
            print("\n Admin Logged Out !")
            print("")
            return
        # -----------------------------------------------------

        # MAIN MENU ERROR :
        # --------------------------
        else:
            print("INVALID CHOICE!")
        # --------------------------
