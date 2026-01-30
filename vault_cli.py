
import security_core
import sys

def print_banner():
    """Display application banner"""
    print("\n" + "="*60)
    print("  QUANTUM-RESISTANT SECURE RECORD VAULT")
    print("  Rural Digital Records Protection System")
    print("  Hackathon Prototype Demo")
    print("="*60 + "\n")

def print_menu():
    """Display main menu"""
    print("\n" + "-"*60)
    print("MAIN MENU")
    print("-"*60)
    print("1. Create New Record")
    print("2. Encrypt Record (Quantum-Safe)")
    print("3. View Encrypted Data")
    print("4. Attempt Unauthorized Decryption")
    print("5. Authorized Decryption")
    print("6. Exit")
    print("-"*60)

def create_record_ui():
    """Interactive record creation"""
    print("\n📝 CREATE NEW RURAL LAND RECORD")
    print("-"*60)

    owner_name = input("Enter Owner Name: ").strip()
    land_id = input("Enter Land ID/Survey Number: ").strip()
    village = input("Enter Village Name: ").strip()
    area = input("Enter Area (in acres): ").strip()

    if not all([owner_name, land_id, village, area]):
        print("\n✗ All fields are required")
        return

    record_data = {
        "owner_name": owner_name,
        "land_id": land_id,
        "village": village,
        "area": area
    }

    print()
    security_core.create_record(record_data)

def encrypt_record_ui():
    """Encrypt the current record"""
    print("\n🔐 QUANTUM-SAFE ENCRYPTION")
    print("-"*60)
    security_core.encrypt_record()

def view_encrypted_ui():
    """View encrypted data"""
    print("\n📦 VIEW ENCRYPTED DATA")
    print("-"*60)
    data = security_core.view_encrypted_data()
    if data:
        print("\nNote: This encrypted data is unreadable without the decryption key")
        print("      which is securely stored in the backend vault.")

def unauthorized_decrypt_ui():
    """Demonstrate unauthorized access attempt"""
    print("\n⚠️  SIMULATING UNAUTHORIZED ACCESS ATTEMPT")
    print("-"*60)
    print("Scenario: Attacker tries to decrypt without proper credentials")
    print()
    security_core.decrypt_record(authorized=False)

def authorized_decrypt_ui():
    """Demonstrate authorized decryption"""
    print("\n✓ AUTHORIZED DECRYPTION")
    print("-"*60)
    print("Scenario: Legitimate user with proper authorization")
    print()
    security_core.decrypt_record(authorized=True)

def main():
    """Main CLI loop"""
    print_banner()

    while True:
        print_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == '1':
            create_record_ui()
        elif choice == '2':
            encrypt_record_ui()
        elif choice == '3':
            view_encrypted_ui()
        elif choice == '4':
            unauthorized_decrypt_ui()
        elif choice == '5':
            authorized_decrypt_ui()
        elif choice == '6':
            print("\n👋 Exiting Secure Record Vault")
            print("Thank you for using our system!\n")
            sys.exit(0)
        else:
            print("\n✗ Invalid choice. Please enter 1-6.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user\n")
        sys.exit(0)