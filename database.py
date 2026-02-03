"""
Studio AF: Root Access - Database Module
Handles all data persistence using JSON files
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import uuid

class Database:
    """Database handler for POS system"""
    
    def __init__(self, data_dir: str = "data"):
        """Initialize database"""
        self.data_dir = data_dir
        self._ensure_data_directory()
        self._initialize_data_files()
    
    def _ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _initialize_data_files(self):
        """Initialize all data files with default structure"""
        files = {
            'sales.json': [],
            'services.json': self._get_default_services(),
            'products.json': self._get_default_products(),
            'staff.json': self._get_default_staff(),
            'clients.json': []
        }
        
        for filename, default_data in files.items():
            filepath = os.path.join(self.data_dir, filename)
            if not os.path.exists(filepath):
                self._save_json(filepath, default_data)
    
    def _get_default_services(self) -> List[Dict]:
        """Get default salon services"""
        return [
            {
                'id': self.generate_id(),
                'name': 'Haircut - Women',
                'price': 45.00,
                'duration': 45,
                'description': 'Professional haircut and styling for women'
            },
            {
                'id': self.generate_id(),
                'name': 'Haircut - Men',
                'price': 30.00,
                'duration': 30,
                'description': 'Professional haircut for men'
            },
            {
                'id': self.generate_id(),
                'name': 'Color - Full',
                'price': 120.00,
                'duration': 120,
                'description': 'Full hair coloring service'
            },
            {
                'id': self.generate_id(),
                'name': 'Color - Highlights',
                'price': 95.00,
                'duration': 90,
                'description': 'Partial highlights'
            },
            {
                'id': self.generate_id(),
                'name': 'Blowout',
                'price': 35.00,
                'duration': 30,
                'description': 'Professional blow dry and styling'
            },
            {
                'id': self.generate_id(),
                'name': 'Deep Conditioning Treatment',
                'price': 40.00,
                'duration': 45,
                'description': 'Intensive hair conditioning treatment'
            },
            {
                'id': self.generate_id(),
                'name': 'Balayage',
                'price': 150.00,
                'duration': 150,
                'description': 'Hand-painted highlights technique'
            },
            {
                'id': self.generate_id(),
                'name': 'Keratin Treatment',
                'price': 200.00,
                'duration': 180,
                'description': 'Smoothing keratin treatment'
            }
        ]
    
    def _get_default_products(self) -> List[Dict]:
        """Get default salon products"""
        return [
            {
                'id': self.generate_id(),
                'name': 'Professional Shampoo',
                'price': 28.00,
                'stock': 15,
                'category': 'Hair Care'
            },
            {
                'id': self.generate_id(),
                'name': 'Professional Conditioner',
                'price': 30.00,
                'stock': 12,
                'category': 'Hair Care'
            },
            {
                'id': self.generate_id(),
                'name': 'Hair Serum',
                'price': 35.00,
                'stock': 8,
                'category': 'Styling'
            },
            {
                'id': self.generate_id(),
                'name': 'Heat Protection Spray',
                'price': 25.00,
                'stock': 10,
                'category': 'Styling'
            },
            {
                'id': self.generate_id(),
                'name': 'Hair Mask',
                'price': 40.00,
                'stock': 6,
                'category': 'Treatment'
            },
            {
                'id': self.generate_id(),
                'name': 'Styling Gel',
                'price': 22.00,
                'stock': 9,
                'category': 'Styling'
            },
            {
                'id': self.generate_id(),
                'name': 'Hair Spray',
                'price': 20.00,
                'stock': 14,
                'category': 'Styling'
            },
            {
                'id': self.generate_id(),
                'name': 'Leave-in Conditioner',
                'price': 32.00,
                'stock': 7,
                'category': 'Hair Care'
            }
        ]
    
    def _get_default_staff(self) -> List[Dict]:
        """Get default staff members"""
        return [
            {
                'id': self.generate_id(),
                'name': 'Admin User',
                'role': 'Manager',
                'phone': '555-0100',
                'email': 'admin@studioaf.com'
            }
        ]
    
    def _load_json(self, filepath: str) -> any:
        """Load data from JSON file"""
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def _save_json(self, filepath: str, data: any):
        """Save data to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def generate_id(self) -> str:
        """Generate unique ID"""
        return str(uuid.uuid4())[:8]
    
    # Sales operations
    def add_sale(self, sale: Dict):
        """Add a new sale"""
        filepath = os.path.join(self.data_dir, 'sales.json')
        sales = self._load_json(filepath)
        sales.append(sale)
        self._save_json(filepath, sales)
    
    def get_all_sales(self) -> List[Dict]:
        """Get all sales"""
        filepath = os.path.join(self.data_dir, 'sales.json')
        return self._load_json(filepath)
    
    def get_sales_by_date(self, date) -> List[Dict]:
        """Get sales for a specific date"""
        sales = self.get_all_sales()
        return [
            sale for sale in sales
            if datetime.fromisoformat(sale['date']).date() == date
        ]
    
    def get_sales_by_month(self, year: int, month: int) -> List[Dict]:
        """Get sales for a specific month"""
        sales = self.get_all_sales()
        return [
            sale for sale in sales
            if datetime.fromisoformat(sale['date']).year == year
            and datetime.fromisoformat(sale['date']).month == month
        ]
    
    # Service operations
    def add_service(self, service: Dict):
        """Add a new service"""
        filepath = os.path.join(self.data_dir, 'services.json')
        services = self._load_json(filepath)
        services.append(service)
        self._save_json(filepath, services)
    
    def get_all_services(self) -> List[Dict]:
        """Get all services"""
        filepath = os.path.join(self.data_dir, 'services.json')
        return self._load_json(filepath)
    
    def update_service(self, service: Dict):
        """Update a service"""
        filepath = os.path.join(self.data_dir, 'services.json')
        services = self._load_json(filepath)
        
        for i, s in enumerate(services):
            if s['id'] == service['id']:
                services[i] = service
                break
        
        self._save_json(filepath, services)
    
    def delete_service(self, service_id: str):
        """Delete a service"""
        filepath = os.path.join(self.data_dir, 'services.json')
        services = self._load_json(filepath)
        services = [s for s in services if s['id'] != service_id]
        self._save_json(filepath, services)
    
    # Product operations
    def add_product(self, product: Dict):
        """Add a new product"""
        filepath = os.path.join(self.data_dir, 'products.json')
        products = self._load_json(filepath)
        products.append(product)
        self._save_json(filepath, products)
    
    def get_all_products(self) -> List[Dict]:
        """Get all products"""
        filepath = os.path.join(self.data_dir, 'products.json')
        return self._load_json(filepath)
    
    def update_product(self, product: Dict):
        """Update a product"""
        filepath = os.path.join(self.data_dir, 'products.json')
        products = self._load_json(filepath)
        
        for i, p in enumerate(products):
            if p['id'] == product['id']:
                products[i] = product
                break
        
        self._save_json(filepath, products)
    
    def update_product_stock(self, product_id: str, new_stock: int):
        """Update product stock"""
        filepath = os.path.join(self.data_dir, 'products.json')
        products = self._load_json(filepath)
        
        for product in products:
            if product['id'] == product_id:
                product['stock'] = new_stock
                break
        
        self._save_json(filepath, products)
    
    def delete_product(self, product_id: str):
        """Delete a product"""
        filepath = os.path.join(self.data_dir, 'products.json')
        products = self._load_json(filepath)
        products = [p for p in products if p['id'] != product_id]
        self._save_json(filepath, products)
    
    # Staff operations
    def add_staff(self, staff: Dict):
        """Add a new staff member"""
        filepath = os.path.join(self.data_dir, 'staff.json')
        staff_list = self._load_json(filepath)
        staff_list.append(staff)
        self._save_json(filepath, staff_list)
    
    def get_all_staff(self) -> List[Dict]:
        """Get all staff members"""
        filepath = os.path.join(self.data_dir, 'staff.json')
        return self._load_json(filepath)
    
    def update_staff(self, staff: Dict):
        """Update a staff member"""
        filepath = os.path.join(self.data_dir, 'staff.json')
        staff_list = self._load_json(filepath)
        
        for i, s in enumerate(staff_list):
            if s['id'] == staff['id']:
                staff_list[i] = staff
                break
        
        self._save_json(filepath, staff_list)
    
    def delete_staff(self, staff_id: str):
        """Delete a staff member"""
        filepath = os.path.join(self.data_dir, 'staff.json')
        staff_list = self._load_json(filepath)
        staff_list = [s for s in staff_list if s['id'] != staff_id]
        self._save_json(filepath, staff_list)
    
    # Client operations
    def add_client(self, client: Dict):
        """Add a new client"""
        filepath = os.path.join(self.data_dir, 'clients.json')
        clients = self._load_json(filepath)
        clients.append(client)
        self._save_json(filepath, clients)
    
    def get_all_clients(self) -> List[Dict]:
        """Get all clients"""
        filepath = os.path.join(self.data_dir, 'clients.json')
        return self._load_json(filepath)
    
    def update_client(self, client: Dict):
        """Update a client"""
        filepath = os.path.join(self.data_dir, 'clients.json')
        clients = self._load_json(filepath)
        
        for i, c in enumerate(clients):
            if c['id'] == client['id']:
                clients[i] = client
                break
        
        self._save_json(filepath, clients)
    
    def delete_client(self, client_id: str):
        """Delete a client"""
        filepath = os.path.join(self.data_dir, 'clients.json')
        clients = self._load_json(filepath)
        clients = [c for c in clients if c['id'] != client_id]
        self._save_json(filepath, clients)
    
    # Utility operations
    def backup_data(self, backup_file: str):
        """Backup all data to a single file"""
        backup_data = {
            'sales': self.get_all_sales(),
            'services': self.get_all_services(),
            'products': self.get_all_products(),
            'staff': self.get_all_staff(),
            'clients': self.get_all_clients(),
            'backup_date': datetime.now().isoformat()
        }
        
        with open(backup_file, 'w') as f:
            json.dump(backup_data, f, indent=2)
    
    def get_statistics(self) -> Dict:
        """Get system statistics"""
        return {
            'total_sales': len(self.get_all_sales()),
            'total_services': len(self.get_all_services()),
            'total_products': len(self.get_all_products()),
            'total_staff': len(self.get_all_staff()),
            'total_clients': len(self.get_all_clients())
        }
