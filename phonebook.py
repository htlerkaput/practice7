from connect import get_connection
import csv

def import_from_csv():
    conn = get_connection()
    cur = conn.cursor()

    with open('contacts.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute(
                "INSERT INTO phonebook (name, phone) VALUES (%s, %s) ON CONFLICT DO NOTHING",
                (row['name'], row['phone'])
            )

    conn.commit()
    cur.close()
    conn.close()
    print("CSV imported!")


def find_by_name():
    name = input("Enter name: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM phonebook WHERE name ILIKE %s", ('%' + name + '%',))

    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()

    
def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO phonebook (name, phone) VALUES (%s, %s)", (name, phone))
    conn.commit()
    cur.close()
    conn.close()

def show_contacts():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM phonebook")
    for row in cur.fetchall():
        print(row)
    cur.close()
    conn.close()

def update_contact():
    name = input("Enter name to update: ")
    new_phone = input("New phone: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE phonebook SET phone=%s WHERE name=%s", (new_phone, name))
    conn.commit()
    cur.close()
    conn.close()

def delete_contact():
    phone = input("Enter phone to delete: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM phonebook WHERE phone=%s", (phone,))
    conn.commit()
    cur.close()
    conn.close()


def find_by_prefix():
    prefix = input("Enter phone prefix: ")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM phonebook WHERE phone LIKE %s", (prefix + '%',))

    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()

def menu():
    while True:
        print("""
1 - Import CSV
2 - Add contact
3 - Show contacts
4 - Update contact
5 - Delete contact
6 - Exit
        """)

        choice = input("Choose: ")

        if choice == '1':
            import_from_csv()
        elif choice == '2':
            add_contact()
        elif choice == '3':
            show_contacts()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            break
        elif choice == '7':
            find_by_name()
        elif choice == '8':
            find_by_prefix()

menu()