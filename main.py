from database import *
from monitor import *


while True:

    print("\n====== SUPPORT TOOL ======")
    print("1. Check System Health")
    print("2. Create Ticket")
    print("3. View Tickets")
    print("4. Search Ticket")
    print("5. Update Ticket Status")
    print("6. Delete Ticket")
    print("7. Exit")

    choice = input("\nEnter Choice: ")

    if choice == '1':
        system_health()

    elif choice == '2':
        issue = input("Enter Issue: ")
        priority = input("Priority (Low/Medium/High): ")

        create_ticket(issue, priority)

        print("Ticket Created Successfully")

    elif choice == '3':

        tickets = view_tickets()

        print("\n===== TICKETS =====")

        for t in tickets:
            print(
                f"ID:{t[0]} | Issue:{t[1]} | Priority:{t[2]} | Status:{t[3]}"
            )

    elif choice == '4':

        keyword = input("Search Issue: ")

        result = search_ticket(keyword)

        for r in result:
            print(r)

    elif choice == '5':

        tid = int(input("Ticket ID: "))
        status = input("New Status: ")

        update_status(tid, status)

        print("Updated Successfully")

    elif choice == '6':

        tid = int(input("Ticket ID: "))

        delete_ticket(tid)

        print("Deleted Successfully")

    elif choice == '7':

        print("Exiting...")

        break

    else:
        print("Invalid Choice")
