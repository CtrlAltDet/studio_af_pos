# Quick Start Guide - Studio AF: Root Access POS

## Getting Started in 3 Steps

### Step 1: Navigate to the System
```bash
cd studio_af_pos
```

### Step 2: Run the System
```bash
python3 main.py
```

### Step 3: Start Using!

## First Time Setup

When you first run the system, it will automatically:
- ✓ Create the `data/` directory
- ✓ Load default services (haircuts, coloring, treatments)
- ✓ Load default products (shampoos, conditioners, styling products)
- ✓ Create an admin user

## Your First Sale

1. From the main menu, select **1** (New Sale)
2. Select **3** for Walk-in customer (or add a new client)
3. Select a staff member (Admin User will be available)
4. Select **1** to add a service
5. Choose a service from the list
6. Select **4** to complete the sale
7. Choose payment method
8. Add tip if applicable
9. Confirm the sale

**That's it!** Your first sale is recorded.

## Common Tasks

### Add a New Staff Member
- Main Menu → **5** (Manage Staff)
- Select **2** (Add New Staff Member)
- Enter name, role, phone, and email

### Add a New Client
- Main Menu → **6** (Manage Clients)
- Select **2** (Add New Client)
- Enter client details

### Check Today's Sales
- Main Menu → **7** (Reports)
- Select **1** (Daily Sales Report)

### Update Product Stock
- Main Menu → **4** (Manage Products)
- Select **4** (Update Stock)
- Choose product and enter new quantity

### Create a Backup
- Main Menu → **8** (Settings)
- Select **1** (Backup Data)
- Backup file will be created with timestamp

## Tips

💡 **Walk-in Customers**: Use the walk-in option for customers without records  
💡 **Tips**: Always ask if customer wants to add a tip  
💡 **Stock**: Products automatically decrease stock when sold  
💡 **Reports**: Check daily reports at end of each day  
💡 **Backups**: Create backups weekly or before major changes  

## Need Help?

See the full [`README.md`](README.md) for detailed documentation.

## System Requirements

- Python 3.7 or higher
- No additional packages needed!
- Works on Linux, macOS, and Windows

---

**Ready to go!** Run `python3 main.py` to start.
