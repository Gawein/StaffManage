staff_list = []

def add_staff(name, department):
    staff_list.append({"name": name, "department": department})
    print(f"Added {name} to {department}")

def remove_staff(name):
    for staff in staff_list:
        if staff["name"] == name:
            staff_list.remove(staff)
            print(f"Removed {name}")
            return
    print(f"{name} not found")

def list_staff():
    if not staff_list:
        print("No staff members.")
        return
    for staff in staff_list:
        print(f"- {staff['name']} ({staff['department']})")

if __name__ == "__main__":
    add_staff("Alice", "Engineering")
    add_staff("Bob", "HR")
    add_staff("Charlie", "Engineering")
    list_staff()
