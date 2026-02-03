# Studio AF: Root Access - Hair Salon POS System

A comprehensive Point of Sale (POS) system designed specifically for hair salons, built with Python.

## Features

### 💰 Sales Management
- Process new sales with services and products
- Support for multiple payment methods (Cash, Credit Card, Debit Card)
- Tip tracking and management
- Automatic receipt generation
- Complete sales history

### ✂️ Service Management
- Pre-loaded with common salon services:
  - Haircuts (Women/Men)
  - Hair Coloring (Full/Highlights)
  - Blowouts
  - Deep Conditioning Treatments
  - Balayage
  - Keratin Treatments
- Add, edit, and delete services
- Track service duration and pricing

### 🛍️ Product Management
- Inventory tracking for salon products
- Pre-loaded with common hair care products:
  - Shampoos & Conditioners
  - Hair Serums & Masks
  - Styling Products
  - Heat Protection Sprays
- Automatic stock updates on sales
- Low stock alerts

### 👥 Staff Management
- Track staff members and their roles
- Assign staff to sales transactions
- Staff performance reports
- Contact information management

### 👤 Client Management
- Client database with contact information
- Client history tracking
- Walk-in customer support
- Client notes and preferences

### 📊 Reporting
- Daily sales reports
- Monthly sales reports
- Staff performance analytics
- Product sales analysis
- Service popularity tracking

### ⚙️ System Features
- Data backup functionality
- JSON-based data storage
- Easy-to-use terminal interface
- System statistics dashboard

## Installation

1. **Clone or download the system:**
   ```bash
   cd studio_af_pos
   ```

2. **Ensure Python 3.7+ is installed:**
   ```bash
   python3 --version
   ```

3. **No additional dependencies required** - uses only Python standard library!

## Usage

### Starting the System

Run the main application:
```bash
python3 main.py
```

Or make it executable:
```bash
chmod +x main.py
./main.py
```

### Main Menu Options

1. **New Sale** - Process a customer transaction
2. **View Sales History** - Review past sales
3. **Manage Services** - Add/edit/delete services
4. **Manage Products** - Add/edit/delete products and manage inventory
5. **Manage Staff** - Add/edit/delete staff members
6. **Manage Clients** - Add/edit/delete client records
7. **Reports** - Generate various business reports
8. **Settings** - System configuration and backup
9. **Exit** - Close the application

### Processing a Sale

1. Select "New Sale" from main menu
2. Choose or add a client
3. Select the staff member performing the service
4. Add services and/or products to the sale
5. Review the sale total
6. Select payment method
7. Add tip (optional)
8. Confirm and complete the sale
9. Receipt is automatically generated

### Managing Inventory

- Products automatically update stock levels when sold
- Manually update stock through "Manage Products" → "Update Stock"
- View current stock levels in product listings

### Generating Reports

Access comprehensive reports including:
- **Daily Sales**: Today's revenue and transaction count
- **Monthly Sales**: Current month's performance
- **Staff Performance**: Individual staff member statistics
- **Product Sales**: Best-selling products
- **Service Sales**: Most popular services

## Data Storage

All data is stored in JSON format in the `data/` directory:

```
studio_af_pos/
├── main.py              # Application entry point
├── pos_system.py        # Core POS logic
├── database.py          # Data persistence layer
├── models.py            # Data models
├── README.md            # This file
└── data/                # Data directory (auto-created)
    ├── sales.json       # Sales transactions
    ├── services.json    # Service catalog
    ├── products.json    # Product inventory
    ├── staff.json       # Staff members
    └── clients.json     # Client database
```

## Backup and Recovery

### Creating a Backup

1. Go to Settings → Backup Data
2. Backup file will be created with timestamp: `backup_YYYYMMDD_HHMMSS.json`

### Restoring from Backup

To restore data, replace the individual JSON files in the `data/` directory with the contents from your backup file.

## Default Data

The system comes pre-loaded with:

### Services
- Haircut - Women ($45, 45 min)
- Haircut - Men ($30, 30 min)
- Color - Full ($120, 120 min)
- Color - Highlights ($95, 90 min)
- Blowout ($35, 30 min)
- Deep Conditioning Treatment ($40, 45 min)
- Balayage ($150, 150 min)
- Keratin Treatment ($200, 180 min)

### Products
- Professional Shampoo ($28)
- Professional Conditioner ($30)
- Hair Serum ($35)
- Heat Protection Spray ($25)
- Hair Mask ($40)
- Styling Gel ($22)
- Hair Spray ($20)
- Leave-in Conditioner ($32)

### Staff
- Admin User (Manager)

## Customization

### Adding Your Own Services

1. Navigate to "Manage Services"
2. Select "Add New Service"
3. Enter service details:
   - Name
   - Price
   - Duration (in minutes)
   - Description

### Adding Your Own Products

1. Navigate to "Manage Products"
2. Select "Add New Product"
3. Enter product details:
   - Name
   - Price
   - Initial stock quantity
   - Category

### Adding Staff Members

1. Navigate to "Manage Staff"
2. Select "Add New Staff Member"
3. Enter staff details:
   - Name
   - Role (e.g., Stylist, Colorist, Manager)
   - Phone
   - Email

## Tips for Best Use

1. **Regular Backups**: Create backups regularly, especially before major changes
2. **Stock Management**: Update product stock levels when receiving new inventory
3. **Client Records**: Maintain client records for better service and marketing
4. **Staff Assignment**: Always assign the correct staff member to sales for accurate performance tracking
5. **Review Reports**: Check reports regularly to understand business trends

## Troubleshooting

### Data Directory Not Found
- The system automatically creates the `data/` directory on first run
- Ensure you have write permissions in the application directory

### Invalid Input Errors
- Follow the prompts carefully
- Enter numeric values for prices and quantities
- Use the exact format requested for dates and times

### Sales Not Appearing in Reports
- Ensure sales are being completed (not cancelled)
- Check that the date range is correct for the report

## Security Notes

- This system stores data in plain JSON files
- For production use, consider:
  - Adding user authentication
  - Encrypting sensitive data
  - Implementing access controls
  - Regular automated backups
  - Database migration for larger operations

## Future Enhancements

Potential features for future versions:
- Appointment scheduling
- SMS/Email notifications
- Multi-location support
- Advanced analytics and charts
- Integration with payment processors
- Customer loyalty programs
- Online booking integration
- Barcode scanning for products

## Support

For issues or questions about Studio AF: Root Access POS System, please refer to this documentation or contact your system administrator.

## License

This POS system is provided as-is for use by Studio AF: Root Access.

---

**Studio AF: Root Access**  
*Professional Hair Salon POS System*  
Version 1.0
