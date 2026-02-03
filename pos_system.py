"""
Studio AF: Root Access - POS System Core Module
Handles all POS operations including sales, inventory, and management
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from database import Database
from models import Sale, Service, Product, Staff, Client

class POSSystem:
    """Main POS System class"""
    
    def __init__(self):
        """Initialize POS System"""
        self.db = Database()
        self.current_sale = None
        
    def new_sale(self):
        """Process a new sale transaction"""
        print("\n" + "="*60)
        print("  NEW SALE")
        print("="*60)
        
        # Select client
        client = self._select_client()
        if not client:
            return
            
        # Select staff member
        staff = self._select_staff()
        if not staff:
            return
        
        # Initialize sale
        sale_items = []
        total = 0.0
        
        while True:
            print("\n--- Add Items to Sale ---")
            print("1. Add Service")
            print("2. Add Product")
            print("3. View Current Sale")
            print("4. Complete Sale")
            print("5. Cancel Sale")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                service = self._select_service()
                if service:
                    sale_items.append({
                        'type': 'service',
                        'item': service,
                        'price': service['price']
                    })
                    total += service['price']
                    print(f"\n✓ Added: {service['name']} - ${service['price']:.2f}")
                    
            elif choice == '2':
                product = self._select_product()
                if product:
                    qty = int(input("Quantity: ").strip() or "1")
                    item_total = product['price'] * qty
                    sale_items.append({
                        'type': 'product',
                        'item': product,
                        'quantity': qty,
                        'price': item_total
                    })
                    total += item_total
                    print(f"\n✓ Added: {product['name']} x{qty} - ${item_total:.2f}")
                    
            elif choice == '3':
                self._display_current_sale(sale_items, total)
                
            elif choice == '4':
                if not sale_items:
                    print("\n✗ No items in sale!")
                    continue
                self._complete_sale(client, staff, sale_items, total)
                break
                
            elif choice == '5':
                print("\n✗ Sale cancelled")
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _select_client(self) -> Optional[Dict]:
        """Select or create a client"""
        print("\n--- Select Client ---")
        print("1. Existing Client")
        print("2. New Client")
        print("3. Walk-in (No client record)")
        
        choice = input("\nSelect option: ").strip()
        
        if choice == '1':
            clients = self.db.get_all_clients()
            if not clients:
                print("\n✗ No clients found. Please add a client first.")
                return None
            
            print("\n--- Clients ---")
            for i, client in enumerate(clients, 1):
                print(f"{i}. {client['name']} - {client['phone']}")
            
            try:
                idx = int(input("\nSelect client number: ").strip()) - 1
                return clients[idx]
            except (ValueError, IndexError):
                print("\n✗ Invalid selection")
                return None
                
        elif choice == '2':
            return self._create_client()
            
        elif choice == '3':
            return {'id': 'walk-in', 'name': 'Walk-in Customer', 'phone': 'N/A', 'email': 'N/A'}
        
        return None
    
    def _select_staff(self) -> Optional[Dict]:
        """Select staff member"""
        staff_list = self.db.get_all_staff()
        if not staff_list:
            print("\n✗ No staff members found. Please add staff first.")
            return None
        
        print("\n--- Select Staff Member ---")
        for i, staff in enumerate(staff_list, 1):
            print(f"{i}. {staff['name']} - {staff['role']}")
        
        try:
            idx = int(input("\nSelect staff number: ").strip()) - 1
            return staff_list[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return None
    
    def _select_service(self) -> Optional[Dict]:
        """Select a service"""
        services = self.db.get_all_services()
        if not services:
            print("\n✗ No services found")
            return None
        
        print("\n--- Available Services ---")
        for i, service in enumerate(services, 1):
            print(f"{i}. {service['name']} - ${service['price']:.2f} ({service['duration']} min)")
        
        try:
            idx = int(input("\nSelect service number: ").strip()) - 1
            return services[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return None
    
    def _select_product(self) -> Optional[Dict]:
        """Select a product"""
        products = self.db.get_all_products()
        if not products:
            print("\n✗ No products found")
            return None
        
        print("\n--- Available Products ---")
        for i, product in enumerate(products, 1):
            stock_info = f"(Stock: {product['stock']})" if product['stock'] > 0 else "(OUT OF STOCK)"
            print(f"{i}. {product['name']} - ${product['price']:.2f} {stock_info}")
        
        try:
            idx = int(input("\nSelect product number: ").strip()) - 1
            product = products[idx]
            if product['stock'] <= 0:
                print("\n✗ Product out of stock!")
                return None
            return product
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return None
    
    def _display_current_sale(self, items: List[Dict], total: float):
        """Display current sale items"""
        print("\n" + "="*60)
        print("  CURRENT SALE")
        print("="*60)
        
        if not items:
            print("  No items added yet")
        else:
            for i, item in enumerate(items, 1):
                if item['type'] == 'service':
                    print(f"{i}. SERVICE: {item['item']['name']} - ${item['price']:.2f}")
                else:
                    print(f"{i}. PRODUCT: {item['item']['name']} x{item['quantity']} - ${item['price']:.2f}")
        
        print("-"*60)
        print(f"  TOTAL: ${total:.2f}")
        print("="*60)
    
    def _complete_sale(self, client: Dict, staff: Dict, items: List[Dict], total: float):
        """Complete and save the sale"""
        print("\n" + "="*60)
        print("  COMPLETE SALE")
        print("="*60)
        
        # Display sale summary
        self._display_current_sale(items, total)
        
        # Payment method
        print("\n--- Payment Method ---")
        print("1. Cash")
        print("2. Credit Card")
        print("3. Debit Card")
        print("4. Other")
        
        payment_methods = {
            '1': 'Cash',
            '2': 'Credit Card',
            '3': 'Debit Card',
            '4': 'Other'
        }
        
        payment_choice = input("\nSelect payment method: ").strip()
        payment_method = payment_methods.get(payment_choice, 'Cash')
        
        # Add tip
        tip = 0.0
        add_tip = input("\nAdd tip? (y/n): ").strip().lower()
        if add_tip == 'y':
            try:
                tip = float(input("Tip amount: $").strip())
            except ValueError:
                tip = 0.0
        
        final_total = total + tip
        
        # Confirm sale
        print(f"\n--- Final Total: ${final_total:.2f} ---")
        confirm = input("Confirm sale? (y/n): ").strip().lower()
        
        if confirm == 'y':
            # Save sale to database
            sale_data = {
                'id': self.db.generate_id(),
                'date': datetime.now().isoformat(),
                'client': client,
                'staff': staff,
                'items': items,
                'subtotal': total,
                'tip': tip,
                'total': final_total,
                'payment_method': payment_method
            }
            
            self.db.add_sale(sale_data)
            
            # Update product stock
            for item in items:
                if item['type'] == 'product':
                    self.db.update_product_stock(
                        item['item']['id'],
                        item['item']['stock'] - item['quantity']
                    )
            
            # Print receipt
            self._print_receipt(sale_data)
            
            print("\n✓ Sale completed successfully!")
            print(f"  Sale ID: {sale_data['id']}")
        else:
            print("\n✗ Sale cancelled")
        
        input("\nPress Enter to continue...")
    
    def _print_receipt(self, sale: Dict):
        """Print sale receipt"""
        print("\n" + "="*60)
        print("  STUDIO AF: ROOT ACCESS")
        print("  RECEIPT")
        print("="*60)
        print(f"  Date: {datetime.fromisoformat(sale['date']).strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Sale ID: {sale['id']}")
        print(f"  Client: {sale['client']['name']}")
        print(f"  Staff: {sale['staff']['name']}")
        print("="*60)
        
        for item in sale['items']:
            if item['type'] == 'service':
                print(f"  {item['item']['name']:<40} ${item['price']:>8.2f}")
            else:
                print(f"  {item['item']['name']} x{item['quantity']:<36} ${item['price']:>8.2f}")
        
        print("-"*60)
        print(f"  {'Subtotal:':<40} ${sale['subtotal']:>8.2f}")
        if sale['tip'] > 0:
            print(f"  {'Tip:':<40} ${sale['tip']:>8.2f}")
        print(f"  {'TOTAL:':<40} ${sale['total']:>8.2f}")
        print(f"  Payment: {sale['payment_method']}")
        print("="*60)
        print("  Thank you for your business!")
        print("="*60 + "\n")
    
    def view_sales_history(self):
        """View sales history"""
        print("\n" + "="*60)
        print("  SALES HISTORY")
        print("="*60)
        
        sales = self.db.get_all_sales()
        
        if not sales:
            print("\n  No sales recorded yet.")
        else:
            # Show recent sales
            print(f"\n  Total Sales: {len(sales)}")
            print("\n  Recent Sales:")
            print("-"*60)
            
            for sale in sales[-10:]:  # Show last 10 sales
                date = datetime.fromisoformat(sale['date']).strftime('%Y-%m-%d %H:%M')
                print(f"  {sale['id']} | {date} | {sale['client']['name']:<20} | ${sale['total']:>8.2f}")
        
        input("\nPress Enter to continue...")
    
    def manage_services(self):
        """Manage salon services"""
        while True:
            print("\n" + "="*60)
            print("  MANAGE SERVICES")
            print("="*60)
            print("1. View All Services")
            print("2. Add New Service")
            print("3. Edit Service")
            print("4. Delete Service")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._view_services()
            elif choice == '2':
                self._add_service()
            elif choice == '3':
                self._edit_service()
            elif choice == '4':
                self._delete_service()
            elif choice == '5':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _view_services(self):
        """View all services"""
        services = self.db.get_all_services()
        
        if not services:
            print("\n  No services found.")
        else:
            print("\n--- Services ---")
            for i, service in enumerate(services, 1):
                print(f"{i}. {service['name']}")
                print(f"   Price: ${service['price']:.2f}")
                print(f"   Duration: {service['duration']} minutes")
                print(f"   Description: {service['description']}")
                print()
    
    def _add_service(self):
        """Add a new service"""
        print("\n--- Add New Service ---")
        
        name = input("Service name: ").strip()
        if not name:
            print("\n✗ Service name required")
            return
        
        try:
            price = float(input("Price: $").strip())
            duration = int(input("Duration (minutes): ").strip())
        except ValueError:
            print("\n✗ Invalid price or duration")
            return
        
        description = input("Description: ").strip()
        
        service = {
            'id': self.db.generate_id(),
            'name': name,
            'price': price,
            'duration': duration,
            'description': description
        }
        
        self.db.add_service(service)
        print(f"\n✓ Service '{name}' added successfully!")
    
    def _edit_service(self):
        """Edit an existing service"""
        services = self.db.get_all_services()
        if not services:
            print("\n✗ No services to edit")
            return
        
        print("\n--- Select Service to Edit ---")
        for i, service in enumerate(services, 1):
            print(f"{i}. {service['name']} - ${service['price']:.2f}")
        
        try:
            idx = int(input("\nSelect service number: ").strip()) - 1
            service = services[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        print(f"\nEditing: {service['name']}")
        print("(Press Enter to keep current value)")
        
        name = input(f"Name [{service['name']}]: ").strip() or service['name']
        price_input = input(f"Price [${service['price']:.2f}]: ").strip()
        price = float(price_input) if price_input else service['price']
        duration_input = input(f"Duration [{service['duration']} min]: ").strip()
        duration = int(duration_input) if duration_input else service['duration']
        description = input(f"Description [{service['description']}]: ").strip() or service['description']
        
        service.update({
            'name': name,
            'price': price,
            'duration': duration,
            'description': description
        })
        
        self.db.update_service(service)
        print("\n✓ Service updated successfully!")
    
    def _delete_service(self):
        """Delete a service"""
        services = self.db.get_all_services()
        if not services:
            print("\n✗ No services to delete")
            return
        
        print("\n--- Select Service to Delete ---")
        for i, service in enumerate(services, 1):
            print(f"{i}. {service['name']}")
        
        try:
            idx = int(input("\nSelect service number: ").strip()) - 1
            service = services[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        confirm = input(f"\nDelete '{service['name']}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.db.delete_service(service['id'])
            print("\n✓ Service deleted successfully!")
        else:
            print("\n✗ Deletion cancelled")
    
    def manage_products(self):
        """Manage salon products"""
        while True:
            print("\n" + "="*60)
            print("  MANAGE PRODUCTS")
            print("="*60)
            print("1. View All Products")
            print("2. Add New Product")
            print("3. Edit Product")
            print("4. Update Stock")
            print("5. Delete Product")
            print("6. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._view_products()
            elif choice == '2':
                self._add_product()
            elif choice == '3':
                self._edit_product()
            elif choice == '4':
                self._update_stock()
            elif choice == '5':
                self._delete_product()
            elif choice == '6':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _view_products(self):
        """View all products"""
        products = self.db.get_all_products()
        
        if not products:
            print("\n  No products found.")
        else:
            print("\n--- Products ---")
            for i, product in enumerate(products, 1):
                stock_status = "IN STOCK" if product['stock'] > 0 else "OUT OF STOCK"
                print(f"{i}. {product['name']}")
                print(f"   Price: ${product['price']:.2f}")
                print(f"   Stock: {product['stock']} - {stock_status}")
                print(f"   Category: {product['category']}")
                print()
    
    def _add_product(self):
        """Add a new product"""
        print("\n--- Add New Product ---")
        
        name = input("Product name: ").strip()
        if not name:
            print("\n✗ Product name required")
            return
        
        try:
            price = float(input("Price: $").strip())
            stock = int(input("Initial stock: ").strip())
        except ValueError:
            print("\n✗ Invalid price or stock")
            return
        
        category = input("Category: ").strip()
        
        product = {
            'id': self.db.generate_id(),
            'name': name,
            'price': price,
            'stock': stock,
            'category': category
        }
        
        self.db.add_product(product)
        print(f"\n✓ Product '{name}' added successfully!")
    
    def _edit_product(self):
        """Edit an existing product"""
        products = self.db.get_all_products()
        if not products:
            print("\n✗ No products to edit")
            return
        
        print("\n--- Select Product to Edit ---")
        for i, product in enumerate(products, 1):
            print(f"{i}. {product['name']} - ${product['price']:.2f}")
        
        try:
            idx = int(input("\nSelect product number: ").strip()) - 1
            product = products[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        print(f"\nEditing: {product['name']}")
        print("(Press Enter to keep current value)")
        
        name = input(f"Name [{product['name']}]: ").strip() or product['name']
        price_input = input(f"Price [${product['price']:.2f}]: ").strip()
        price = float(price_input) if price_input else product['price']
        category = input(f"Category [{product['category']}]: ").strip() or product['category']
        
        product.update({
            'name': name,
            'price': price,
            'category': category
        })
        
        self.db.update_product(product)
        print("\n✓ Product updated successfully!")
    
    def _update_stock(self):
        """Update product stock"""
        products = self.db.get_all_products()
        if not products:
            print("\n✗ No products found")
            return
        
        print("\n--- Select Product to Update Stock ---")
        for i, product in enumerate(products, 1):
            print(f"{i}. {product['name']} - Current Stock: {product['stock']}")
        
        try:
            idx = int(input("\nSelect product number: ").strip()) - 1
            product = products[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        print(f"\nCurrent stock: {product['stock']}")
        try:
            new_stock = int(input("New stock quantity: ").strip())
            self.db.update_product_stock(product['id'], new_stock)
            print(f"\n✓ Stock updated: {product['stock']} → {new_stock}")
        except ValueError:
            print("\n✗ Invalid stock quantity")
    
    def _delete_product(self):
        """Delete a product"""
        products = self.db.get_all_products()
        if not products:
            print("\n✗ No products to delete")
            return
        
        print("\n--- Select Product to Delete ---")
        for i, product in enumerate(products, 1):
            print(f"{i}. {product['name']}")
        
        try:
            idx = int(input("\nSelect product number: ").strip()) - 1
            product = products[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        confirm = input(f"\nDelete '{product['name']}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.db.delete_product(product['id'])
            print("\n✓ Product deleted successfully!")
        else:
            print("\n✗ Deletion cancelled")
    
    def manage_staff(self):
        """Manage staff members"""
        while True:
            print("\n" + "="*60)
            print("  MANAGE STAFF")
            print("="*60)
            print("1. View All Staff")
            print("2. Add New Staff Member")
            print("3. Edit Staff Member")
            print("4. Delete Staff Member")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._view_staff()
            elif choice == '2':
                self._add_staff()
            elif choice == '3':
                self._edit_staff()
            elif choice == '4':
                self._delete_staff()
            elif choice == '5':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _view_staff(self):
        """View all staff members"""
        staff_list = self.db.get_all_staff()
        
        if not staff_list:
            print("\n  No staff members found.")
        else:
            print("\n--- Staff Members ---")
            for i, staff in enumerate(staff_list, 1):
                print(f"{i}. {staff['name']}")
                print(f"   Role: {staff['role']}")
                print(f"   Phone: {staff['phone']}")
                print(f"   Email: {staff['email']}")
                print()
    
    def _add_staff(self):
        """Add a new staff member"""
        print("\n--- Add New Staff Member ---")
        
        name = input("Name: ").strip()
        if not name:
            print("\n✗ Name required")
            return
        
        role = input("Role (e.g., Stylist, Colorist, Manager): ").strip()
        phone = input("Phone: ").strip()
        email = input("Email: ").strip()
        
        staff = {
            'id': self.db.generate_id(),
            'name': name,
            'role': role,
            'phone': phone,
            'email': email
        }
        
        self.db.add_staff(staff)
        print(f"\n✓ Staff member '{name}' added successfully!")
    
    def _edit_staff(self):
        """Edit a staff member"""
        staff_list = self.db.get_all_staff()
        if not staff_list:
            print("\n✗ No staff members to edit")
            return
        
        print("\n--- Select Staff Member to Edit ---")
        for i, staff in enumerate(staff_list, 1):
            print(f"{i}. {staff['name']} - {staff['role']}")
        
        try:
            idx = int(input("\nSelect staff number: ").strip()) - 1
            staff = staff_list[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        print(f"\nEditing: {staff['name']}")
        print("(Press Enter to keep current value)")
        
        name = input(f"Name [{staff['name']}]: ").strip() or staff['name']
        role = input(f"Role [{staff['role']}]: ").strip() or staff['role']
        phone = input(f"Phone [{staff['phone']}]: ").strip() or staff['phone']
        email = input(f"Email [{staff['email']}]: ").strip() or staff['email']
        
        staff.update({
            'name': name,
            'role': role,
            'phone': phone,
            'email': email
        })
        
        self.db.update_staff(staff)
        print("\n✓ Staff member updated successfully!")
    
    def _delete_staff(self):
        """Delete a staff member"""
        staff_list = self.db.get_all_staff()
        if not staff_list:
            print("\n✗ No staff members to delete")
            return
        
        print("\n--- Select Staff Member to Delete ---")
        for i, staff in enumerate(staff_list, 1):
            print(f"{i}. {staff['name']}")
        
        try:
            idx = int(input("\nSelect staff number: ").strip()) - 1
            staff = staff_list[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        confirm = input(f"\nDelete '{staff['name']}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.db.delete_staff(staff['id'])
            print("\n✓ Staff member deleted successfully!")
        else:
            print("\n✗ Deletion cancelled")
    
    def manage_clients(self):
        """Manage clients"""
        while True:
            print("\n" + "="*60)
            print("  MANAGE CLIENTS")
            print("="*60)
            print("1. View All Clients")
            print("2. Add New Client")
            print("3. Edit Client")
            print("4. Delete Client")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._view_clients()
            elif choice == '2':
                self._create_client()
            elif choice == '3':
                self._edit_client()
            elif choice == '4':
                self._delete_client()
            elif choice == '5':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _view_clients(self):
        """View all clients"""
        clients = self.db.get_all_clients()
        
        if not clients:
            print("\n  No clients found.")
        else:
            print("\n--- Clients ---")
            for i, client in enumerate(clients, 1):
                print(f"{i}. {client['name']}")
                print(f"   Phone: {client['phone']}")
                print(f"   Email: {client['email']}")
                print()
    
    def _create_client(self):
        """Create a new client"""
        print("\n--- Add New Client ---")
        
        name = input("Name: ").strip()
        if not name:
            print("\n✗ Name required")
            return None
        
        phone = input("Phone: ").strip()
        email = input("Email: ").strip()
        notes = input("Notes (optional): ").strip()
        
        client = {
            'id': self.db.generate_id(),
            'name': name,
            'phone': phone,
            'email': email,
            'notes': notes
        }
        
        self.db.add_client(client)
        print(f"\n✓ Client '{name}' added successfully!")
        return client
    
    def _edit_client(self):
        """Edit a client"""
        clients = self.db.get_all_clients()
        if not clients:
            print("\n✗ No clients to edit")
            return
        
        print("\n--- Select Client to Edit ---")
        for i, client in enumerate(clients, 1):
            print(f"{i}. {client['name']} - {client['phone']}")
        
        try:
            idx = int(input("\nSelect client number: ").strip()) - 1
            client = clients[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        print(f"\nEditing: {client['name']}")
        print("(Press Enter to keep current value)")
        
        name = input(f"Name [{client['name']}]: ").strip() or client['name']
        phone = input(f"Phone [{client['phone']}]: ").strip() or client['phone']
        email = input(f"Email [{client['email']}]: ").strip() or client['email']
        notes = input(f"Notes [{client.get('notes', '')}]: ").strip() or client.get('notes', '')
        
        client.update({
            'name': name,
            'phone': phone,
            'email': email,
            'notes': notes
        })
        
        self.db.update_client(client)
        print("\n✓ Client updated successfully!")
    
    def _delete_client(self):
        """Delete a client"""
        clients = self.db.get_all_clients()
        if not clients:
            print("\n✗ No clients to delete")
            return
        
        print("\n--- Select Client to Delete ---")
        for i, client in enumerate(clients, 1):
            print(f"{i}. {client['name']}")
        
        try:
            idx = int(input("\nSelect client number: ").strip()) - 1
            client = clients[idx]
        except (ValueError, IndexError):
            print("\n✗ Invalid selection")
            return
        
        confirm = input(f"\nDelete '{client['name']}'? (y/n): ").strip().lower()
        if confirm == 'y':
            self.db.delete_client(client['id'])
            print("\n✓ Client deleted successfully!")
        else:
            print("\n✗ Deletion cancelled")
    
    def generate_reports(self):
        """Generate various reports"""
        while True:
            print("\n" + "="*60)
            print("  REPORTS")
            print("="*60)
            print("1. Daily Sales Report")
            print("2. Monthly Sales Report")
            print("3. Staff Performance")
            print("4. Product Sales")
            print("5. Service Sales")
            print("6. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._daily_sales_report()
            elif choice == '2':
                self._monthly_sales_report()
            elif choice == '3':
                self._staff_performance_report()
            elif choice == '4':
                self._product_sales_report()
            elif choice == '5':
                self._service_sales_report()
            elif choice == '6':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _daily_sales_report(self):
        """Generate daily sales report"""
        print("\n" + "="*60)
        print("  DAILY SALES REPORT")
        print("="*60)
        
        today = datetime.now().date()
        sales = self.db.get_sales_by_date(today)
        
        if not sales:
            print(f"\n  No sales for {today}")
        else:
            total_sales = sum(sale['total'] for sale in sales)
            total_tips = sum(sale['tip'] for sale in sales)
            
            print(f"\n  Date: {today}")
            print(f"  Number of Sales: {len(sales)}")
            print(f"  Total Sales: ${total_sales:.2f}")
            print(f"  Total Tips: ${total_tips:.2f}")
            print(f"  Grand Total: ${total_sales:.2f}")
    
    def _monthly_sales_report(self):
        """Generate monthly sales report"""
        print("\n" + "="*60)
        print("  MONTHLY SALES REPORT")
        print("="*60)
        
        year = datetime.now().year
        month = datetime.now().month
        sales = self.db.get_sales_by_month(year, month)
        
        if not sales:
            print(f"\n  No sales for {year}-{month:02d}")
        else:
            total_sales = sum(sale['total'] for sale in sales)
            total_tips = sum(sale['tip'] for sale in sales)
            
            print(f"\n  Month: {year}-{month:02d}")
            print(f"  Number of Sales: {len(sales)}")
            print(f"  Total Sales: ${total_sales:.2f}")
            print(f"  Total Tips: ${total_tips:.2f}")
            print(f"  Grand Total: ${total_sales:.2f}")
    
    def _staff_performance_report(self):
        """Generate staff performance report"""
        print("\n" + "="*60)
        print("  STAFF PERFORMANCE REPORT")
        print("="*60)
        
        sales = self.db.get_all_sales()
        staff_stats = {}
        
        for sale in sales:
            staff_id = sale['staff']['id']
            if staff_id not in staff_stats:
                staff_stats[staff_id] = {
                    'name': sale['staff']['name'],
                    'sales_count': 0,
                    'total_revenue': 0.0,
                    'total_tips': 0.0
                }
            
            staff_stats[staff_id]['sales_count'] += 1
            staff_stats[staff_id]['total_revenue'] += sale['total']
            staff_stats[staff_id]['total_tips'] += sale['tip']
        
        if not staff_stats:
            print("\n  No sales data available")
        else:
            print("\n--- Staff Performance ---")
            for staff_id, stats in staff_stats.items():
                print(f"\n{stats['name']}:")
                print(f"  Sales: {stats['sales_count']}")
                print(f"  Revenue: ${stats['total_revenue']:.2f}")
                print(f"  Tips: ${stats['total_tips']:.2f}")
    
    def _product_sales_report(self):
        """Generate product sales report"""
        print("\n" + "="*60)
        print("  PRODUCT SALES REPORT")
        print("="*60)
        
        sales = self.db.get_all_sales()
        product_stats = {}
        
        for sale in sales:
            for item in sale['items']:
                if item['type'] == 'product':
                    product_id = item['item']['id']
                    if product_id not in product_stats:
                        product_stats[product_id] = {
                            'name': item['item']['name'],
                            'quantity_sold': 0,
                            'total_revenue': 0.0
                        }
                    
                    product_stats[product_id]['quantity_sold'] += item['quantity']
                    product_stats[product_id]['total_revenue'] += item['price']
        
        if not product_stats:
            print("\n  No product sales data available")
        else:
            print("\n--- Product Sales ---")
            for product_id, stats in product_stats.items():
                print(f"\n{stats['name']}:")
                print(f"  Quantity Sold: {stats['quantity_sold']}")
                print(f"  Revenue: ${stats['total_revenue']:.2f}")
    
    def _service_sales_report(self):
        """Generate service sales report"""
        print("\n" + "="*60)
        print("  SERVICE SALES REPORT")
        print("="*60)
        
        sales = self.db.get_all_sales()
        service_stats = {}
        
        for sale in sales:
            for item in sale['items']:
                if item['type'] == 'service':
                    service_id = item['item']['id']
                    if service_id not in service_stats:
                        service_stats[service_id] = {
                            'name': item['item']['name'],
                            'count': 0,
                            'total_revenue': 0.0
                        }
                    
                    service_stats[service_id]['count'] += 1
                    service_stats[service_id]['total_revenue'] += item['price']
        
        if not service_stats:
            print("\n  No service sales data available")
        else:
            print("\n--- Service Sales ---")
            for service_id, stats in service_stats.items():
                print(f"\n{stats['name']}:")
                print(f"  Times Performed: {stats['count']}")
                print(f"  Revenue: ${stats['total_revenue']:.2f}")
    
    def settings(self):
        """System settings"""
        while True:
            print("\n" + "="*60)
            print("  SETTINGS")
            print("="*60)
            print("1. Backup Data")
            print("2. View System Info")
            print("3. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self._backup_data()
            elif choice == '2':
                self._view_system_info()
            elif choice == '3':
                break
            else:
                print("\n✗ Invalid option")
            
            input("\nPress Enter to continue...")
    
    def _backup_data(self):
        """Backup all data"""
        print("\n--- Backup Data ---")
        
        backup_file = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            self.db.backup_data(backup_file)
            print(f"\n✓ Data backed up to: {backup_file}")
        except Exception as e:
            print(f"\n✗ Backup failed: {e}")
    
    def _view_system_info(self):
        """View system information"""
        print("\n" + "="*60)
        print("  SYSTEM INFORMATION")
        print("="*60)
        
        stats = self.db.get_statistics()
        
        print(f"\n  Total Sales: {stats['total_sales']}")
        print(f"  Total Services: {stats['total_services']}")
        print(f"  Total Products: {stats['total_products']}")
        print(f"  Total Staff: {stats['total_staff']}")
        print(f"  Total Clients: {stats['total_clients']}")
        print(f"\n  Database Location: {self.db.data_dir}")
