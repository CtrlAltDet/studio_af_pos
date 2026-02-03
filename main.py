#!/usr/bin/env python3
"""
Studio AF: Root Access - Hair Salon POS System
Main application entry point
"""

import sys
from datetime import datetime
from pos_system import POSSystem

def print_header():
    """Print the application header"""
    print("\n" + "="*60)
    print("  STUDIO AF: ROOT ACCESS - HAIR SALON POS SYSTEM")
    print("="*60)
    print(f"  Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")

def main_menu():
    """Display main menu and get user choice"""
    print("\n--- MAIN MENU ---")
    print("1. New Sale")
    print("2. View Sales History")
    print("3. Manage Services")
    print("4. Manage Products")
    print("5. Manage Staff")
    print("6. Manage Clients")
    print("7. Reports")
    print("8. Settings")
    print("9. Exit")
    print("-" * 40)
    return input("Select option (1-9): ").strip()

def main():
    """Main application loop"""
    pos = POSSystem()
    
    while True:
        print_header()
        choice = main_menu()
        
        if choice == '1':
            pos.new_sale()
        elif choice == '2':
            pos.view_sales_history()
        elif choice == '3':
            pos.manage_services()
        elif choice == '4':
            pos.manage_products()
        elif choice == '5':
            pos.manage_staff()
        elif choice == '6':
            pos.manage_clients()
        elif choice == '7':
            pos.generate_reports()
        elif choice == '8':
            pos.settings()
        elif choice == '9':
            print("\n✓ Thank you for using Studio AF POS System!")
            print("  Goodbye!\n")
            sys.exit(0)
        else:
            print("\n✗ Invalid option. Please try again.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ System shutdown requested. Goodbye!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ An error occurred: {e}")
        sys.exit(1)
