from archive_manager import ArchiveManager
from utils import get_int_input

def menu():
    print("\n===== ASSESSMENT ARCHIVE MANAGER =====")
    print("1. Add Assessment")
    print("2. Archive Completed Assessments")
    print("3. View Archived Assessments")
    print("4. Search Archived Assessments")
    print("5. Generate Archive Report")
    print("6. Exit")

def main():
    manager = ArchiveManager()

    while True:
        menu()
        choice = get_int_input("Enter choice: ")

        if choice == 1:
            name = input("Enter assessment name: ")
            score = get_int_input("Enter score: ")
            manager.add_assessment(name, score)

        elif choice == 2:
            manager.archive_completed()

        elif choice == 3:
            manager.view_archived()

        elif choice == 4:
            keyword = input("Enter name to search: ")
            manager.search_archived(keyword)

        elif choice == 5:
            manager.generate_report()

        elif choice == 6:
            print("Exiting system...")
            break

        else:
            print("⚠ Invalid choice")

if __name__ == "__main__":
    main()