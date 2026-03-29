from contact import Contact
from storage import load, save


def add_contact():
    print("\n--- Add Contact ---")
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    if not name or not phone or not email:
        print("⚠️  All fields are required!")
        return

    data = load()

    # Duplicate phone check
    for c in data:
        if c['phone'] == phone:
            print("⚠️  A contact with this phone number already exists!")
            return

    c = Contact(name, phone, email)
    data.append(c.to_dict())
    save(data)
    print(f"✅ Contact '{name}' added successfully!")


def view_contacts():
    print("\n--- All Contacts ---")
    data = load()
    if not data:
        print("📭 No contacts found!")
        return
    # Sort alphabetically
    data = sorted(data, key=lambda x: x['name'].lower())
    for i, c in enumerate(data, 1):
        print(f"{i}. {c['name']:<20} | {c['phone']:<15} | {c['email']}")


def search_contact():
    print("\n--- Search Contact ---")
    query = input("Enter name to search: ").strip().lower()
    data = load()
    results = [c for c in data if query in c['name'].lower()]
    if results:
        print(f"\n🔍 Found {len(results)} result(s):")
        for c in results:
            print(f"  Name  : {c['name']}")
            print(f"  Phone : {c['phone']}")
            print(f"  Email : {c['email']}")
            print()
    else:
        print("❌ No contact found!")


def update_contact():
    print("\n--- Update Contact ---")
    name = input("Enter name of contact to update: ").strip().lower()
    data = load()
    for c in data:
        if c['name'].lower() == name:
            print(f"Updating: {c['name']} | {c['phone']} | {c['email']}")
            new_phone = input("New Phone (press Enter to keep current): ").strip()
            new_email = input("New Email (press Enter to keep current): ").strip()
            if new_phone:
                c['phone'] = new_phone
            if new_email:
                c['email'] = new_email
            save(data)
            print("✅ Contact updated!")
            return
    print("❌ Contact not found!")


def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter name to delete: ").strip().lower()
    data = load()
    new_data = [c for c in data if c['name'].lower() != name]
    if len(new_data) == len(data):
        print("❌ Contact not found!")
    else:
        save(new_data)
        print("🗑️  Contact deleted successfully!")


def main():
    print("=" * 35)
    print("      Welcome to Contact Book")
    print("=" * 35)

    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("========================")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\n👋 Goodbye!")
            break
        else:
            print("⚠️  Invalid choice! Please enter 1-6.")


if __name__ == "__main__":
    main()