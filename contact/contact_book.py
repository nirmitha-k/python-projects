#class is a user-defined blueprint or template used to create objects
#encapsulates data (attributes) and functions (methods) that operate on that data

#Decorators exist to add behavior to functions without modifying their code

from dataclasses import dataclass,asdict
import json

@dataclass      #autogenerates __init__ ,__repr__ , __eq__
class Contact:          #data
    name : str
    phone : str
    email : str

class AddressBook:      #behaviour
    def __init__(self):
        self.contacts = []

    def add_contact(self,contact):
        self.contacts.append(contact)

    def find_contact(self,name):
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                return contact
            return None

    def remove_contact(self,name):
        contact = self.find_contact(name)
        if contact != None:
            self.contacts.remove(contact)
            print(f"{name} is removed")
        else:
            print("contact was not found")

    def save_to_file(self,filename):        #contact obj to dict  (list of contact obj to list of dict)
        new = [asdict(c) for c in self.contacts]
        with open(filename,"w") as f:
            json.dump(new,f,indent=4)

    def load_from_file(self,filename):                  # Contact(**item): Uses the unpacking operator (**) to convert each dictionary item into keyword arguments for the Contact class constructor.
        try:
            with open(filename,"r") as f:
                data = json.load(f)
                self.contacts = [Contact(**item) for item in data]
        except FileNotFoundError:
            print("no saved contacts")
            

def main():
    book = AddressBook()
    book.load_from_file("contacts.json")

    while True:
        print("\n 1. Add Contact \n 2. view All \n 3. Find \n 4. Remove \n 5. Save & Exit")
        choice = input("choose an option:")

        if choice == "1":
            name = input("enter name:")
            phone = input("enter phone:")
            email = input("enter email:")

            c = Contact(name,phone,email)
            book.add_contact(c)

        elif choice == "2":
            for c in book.contacts:
                print(c)
        
        elif choice == "3":
            name = input("enter name")
            print(book.find_contact(name))

        elif choice == "4":
            name = input("enter name")
            book.remove_contact(name)

        elif choice == "5":
            book.save_to_file("contacts.json")
            print("saved")
            break
        else:
            print("invalid choice")

if __name__ == "__main__":
    main()