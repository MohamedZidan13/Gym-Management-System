import os
import time
class Members :
    def __init__(self, first_name, last_name, ID, status):
        self.first_name = first_name 
        self.last_name = last_name
        self.ID = ID 
        self.status = status
    def __str__(self):
        return (f"""First name: {self.first_name}
Last name: {self.last_name}
ID: {self.ID}
Status: {self.status}""")
def add_member():
    first_name = input("Enter your First name: ").capitalize()
    last_name = input("Enter your Last name: ").capitalize()
    ID = input("Enter your ID: ")
    Status = input("Enter your Status (Active / Inactive) or press Enter to skip: ").upper()
    if Status == "ACTIVE":
        status = "Active"
    else :
        status = "Inactive"
    return Members(first_name, last_name, ID, status )
members = []
ID_list = []
First_name_list = []
Status_Active_list = []
Status_Inactive_list = []
Found_First_name = []
while True :
    print("Welcome to Gym Membership Management\n")
    print("\nChoose an action:")
    print("""1. Add new member
2. Display all members
3. Search for a member
4. Exit\n""")
    choice = input("Enter your choice: ")
    os.system("cls" if os.name == "nt" else "clear")
    if choice == "1":
        new_user = add_member()
        members.append(new_user)
        ID_list.append(new_user.ID)
        First_name_list.append(new_user.first_name)
        if new_user.status == "Active": 
            Status_Active_list.append(new_user)
        else:
            Status_Inactive_list.append(new_user)
        print("\n Member added succefully.........")
        time.sleep(2)
        os.system("cls" if os.name == "nt" else "clear")
    elif choice == "2":
        os.system("cls" if os.name == "nt" else "clear") 
        if members:
            print("Displaying all members.......\n")
            for l in range(len(members)):
                print(str(members[l]))
                print("_________________________\n") 
            time.sleep(5)
            os.system("cls" if os.name == "nt" else "clear")
        else:
            print("No members found to display......")
            time.sleep(2)
            os.system("cls" if os.name == "nt" else "clear")
    elif choice == "3": 

        print("Search by: \n")
        print("""1. Membership ID
2. First name 
3. Membership status""")
        
        search_choice = input("\nEnter your choice: ")
        if search_choice == "1":
            search_ID = input("Enter the membership ID to search: ")
            time.sleep(1)
            if search_ID in ID_list and len(ID_list) > 0:
                print("Member found: ")
                ID_index = ID_list.index(search_ID)
                print(str(members[ID_index]))
                os.system("cls" if os.name == "nt" else "clear")
                time.sleep(5)
                os.system("cls" if os.name == "nt" else "clear")
            else: 
                os.system("cls" if os.name == "nt" else "clear")
                print("Member not found ....")
                time.sleep(2)
                os.system("cls" if os.name == "nt" else "clear")

        elif search_choice == "2":
            search_first_name = input("Enter the first name to search: ").capitalize()
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            if search_first_name in First_name_list:
                print("Member found: \n")
                for q in members:
                    if q.first_name.lower() == search_first_name.lower():
                        Found_First_name.append(q)
                for r in range(len(Found_First_name)) :
                    print(str(Found_First_name[r]))
                    print("_________________________\n") 
                time.sleep(5)
                os.system("cls" if os.name == "nt" else "clear")
            else: 
                print("Member not found ....")
                time.sleep(1)
                os.system("cls" if os.name == "nt" else "clear")
        elif search_choice == "3":
            search_status = input("\nEnter the Membership status to search (Active / Inactive): ").capitalize()
            time.sleep(1)
            os.system("cls" if os.name == "nt" else "clear")
            if search_status == "Active":
                for m in range(len(Status_Active_list)):
                    print(str(Status_Active_list[m]))
                    print("___________________________________")
                time.sleep(5)
                os.system("cls" if os.name == "nt" else "clear")
            elif search_status == "Inactive":
                for n in range(len(Status_Inactive_list)):
                    print(str(Status_Inactive_list[n]))
                    print("___________________________________")
                time.sleep(5)
                os.system("cls" if os.name == "nt" else "clear")
            else:
                print("\nInvalid choice !!!!")
                os.system("cls" if os.name == "nt" else "clear")
    elif choice == "4" :
        print("Exiting......")
        break
    else:
        print("\nInvalid choice !!!!")
        os.system("cls" if os.name == "nt" else "clear")