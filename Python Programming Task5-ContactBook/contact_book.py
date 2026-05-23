import json
import os
import re

DATA_FILE = "contacts.json"

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        """Converts object instance data to dictionary format for JSON compilation."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

class AdvancedContactBook:
    def __init__(self):
        self.contacts = []
        self.load_database_file()

    def load_database_file(self):
        """Initializes database extraction from flat local storage file."""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r') as file:
                    data_list = json.load(file)
                    self.contacts = [Contact(**item) for item in data_list]
            except Exception:
                print("⚠️ Alert: Database parsing conflict. Initializing fresh workspace...")
                self.contacts = []

    def save_database_file(self):
        """Saves current memory buffer instantly down to disk array."""
        try:
            with open(DATA_FILE, 'w') as file:
                json.dump([c.to_dict() for c in self.contacts], file, indent=4)
        except Exception as e:
            print(f"❌ Storage write error: {e}")

    def validate_phone(self, phone):
        """Enforces numeric integrity constraints for telecommunication lines."""
        pattern = r'^\+?[0-9\s\-]{7,15}$'
        return bool(re.match(pattern, phone))

    def validate_email(self, email):
        """Validates syntax mapping criteria for standard email addresses."""
        if not email: return True # Optional field allowance
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return bool(re.match(pattern, email))

    def add_contact(self):
        print("\n" + "─"*50)
        print("📝 SYSTEM INTAKE: ARCHIVING NEW CARD ENTRY")
        print("─"*50)
        
        name = input("👤 Enter Name: ").strip()
        if not name:
            print("❌ Invalid: Primary Identifier Name cannot be null.")
            return

        while True:
            phone = input("📞 Enter Phone Number: ").strip()
            if self.validate_phone(phone): break
            print("❌ Syntax Error: Invalid telecommunication sequence structure.")

        while True:
            email = input("📧 Enter Email Address (Optional): ").strip()
            if self.validate_email(email): break
            print("❌ Syntax Error: Standard format tracking requirement violation (e.g. name@domain.com).")

        address = input("🏠 Enter Residence Address: ").strip()

        # Commit directly to dynamic list array and save
        self.contacts.append(Contact(name, phone, email, address))
        self.save_database_file()
        print(f"\n🎉 Verification Success: Securely wrote record metadata for '{name}'.")

    def view_contacts(self):
        print("\n" + "█"*65)
        print("                 🗃️ COMPLETE SECURE DIRECTORY DISPLAY                 ")
        print("█"*65)
        
        if not self.contacts:
            print("🔍 Directory feedback: [Empty Storage Buffer]")
            print("█"*65)
            return

        # Formal administrative grid tracking layout headers
        print(f"{'INDEX':<6} | {'NAME':<22} | {'TELEPHONE':<15} | {'EMAIL':<18}")
        print("─"*65)
        
        for idx, contact in enumerate(self.contacts, 1):
            name_disp = contact.name if len(contact.name) <= 22 else contact.name[:19] + "..."
            email_disp = contact.email if len(contact.email) <= 18 else contact.email[:15] + "..."
            print(f"{idx:<6} | {name_disp:<22} | {contact.phone:<15} | {email_disp:<18}")
        print("█"*65)

    def search_contact(self):
        print("\n🔎 SEARCH DIRECTORY RUNNING...")
        query = input("👉 Enter Name or Phone snippet parameter: ").strip().lower()
        results = [c for c in self.contacts if query in c.name.lower() or query in c.phone]

        if not results:
            print("❌ Query returned 0 entries matching criteria.")
            return

        print(f"\n🔍 FOUND {len(results)} MATCHES:")
        for c in results:
            print("─" * 45)
            print(f" ▪️ Name    : {c.name}")
            print(f" ▪️ Phone   : {c.phone}")
            print(f" ▪️ Email   : {c.email if c.email else 'N/A'}")
            print(f" ▪️ Address : {c.address if c.address else 'N/A'}")
        print("─" * 45)

    def update_contact(self):
        print("\n⚙️ INITIALIZING ADMINISTRATIVE RECORD REWRITE")
        name_to_find = input("👉 Enter the exact name matching targets: ").strip().lower()

        for contact in self.contacts:
            if contact.name.lower() == name_to_find:
                print(f"\nTarget validation match. Blank entries pass default parameters safely.")
                
                new_name = input(f"👤 Update Name [{contact.name}]: ").strip()
                
                while True:
                    new_phone = input(f"📞 Update Phone [{contact.phone}]: ").strip()
                    if not new_phone or self.validate_phone(new_phone): break
                    print("❌ Check Syntax: Phone number structural conflict.")
                
                while True:
                    new_email = input(f"📧 Update Email [{contact.email}]: ").strip()
                    if not new_email or self.validate_email(new_email): break
                    print("❌ Check Syntax: Email structure profile validation fail.")
                
                new_address = input(f"🏠 Update Address [{contact.address}]: ").strip()

                if new_name: contact.name = new_name
                if new_phone: contact.phone = new_phone
                if new_email: contact.email = new_email
                if new_address: contact.address = new_address

                self.save_database_file()
                print("✅ Core state updated and written successfully down to persistence matrix.")
                return

        print("❌ Search target error: Specified record not matching stored arrays.")

    def delete_contact(self):
        print("\n⚠️ PURGING ACTION COMMENCING")
        name_to_find = input("👉 Enter the exact matching record identifier to drop: ").strip().lower()

        for contact in self.contacts:
            if contact.name.lower() == name_to_find:
                self.contacts.remove(contact)
                self.save_database_file()
                print(f"🗑️ Deletion array completely executed for target '{contact.name}'.")
                return

        print("❌ Drop failure: Target record was not verified in memory blocks.")

def main():
    engine = AdvancedContactBook()
    
    while True:
        print("\n" + "═"*50)
        print("      🎛️ CODSUB ENTERPRISE DIRECTORY PORTAL v2.0     ")
        print("═"*50)
        print(" [1] Append New Account Contact File")
        print(" [2] Display System Registry Logs")
        print(" [3] Query Search Parameter Database")
        print(" [4] Modify/Rewrite Specified Record Array")
        print(" [5] Wipe/Purge Selected Target Index")
        print(" [6] Exit and Flush Memory Stack")
        print("═"*50)
        
        choice = input("📡 System Prompt | Input Operational Option (1-6): ").strip()
        
        if choice == '1':
            engine.add_contact()
        elif choice == '2':
            engine.view_contacts()
        elif choice == '3':
            engine.search_contact()
        elif choice == '4':
            engine.update_contact()
        elif choice == '5':
            engine.delete_contact()
        elif choice == '6':
            print("\n⚙️ Memory banks flushed safely. System terminal detached. Goodbye.")
            break
        else:
            print("❌ Input parsing exception. Choose standard numerical identifiers 1-6.")

if __name__ == "__main__":
    main()