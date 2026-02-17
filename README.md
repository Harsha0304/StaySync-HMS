# 🏨 StaySync HMS  
### Smart Hotel & Kitchen Management System

StaySync HMS is a complete Hotel Management System built with Django.  
It manages room bookings, customer records, kitchen orders, billing, and full expense tracking in one platform.

---

## 🚀 Features

### 🧑 Customer Management
- Add / Edit / Delete Customers
- Store ID Proof & Contact Details
- Customer Booking History

### 🏨 Room Management
- Room Types (Single, Double, Suite)
- Price Per Day
- Availability Tracking
- Maintenance Status

### 📅 Booking Management
- Check-in / Check-out
- Room Assignment
- Booking Status Tracking
- Stay Duration Calculation

### 🍽 Kitchen Integration
- Menu Management
- Food Orders linked to Room
- Order Status (Pending → Preparing → Served)
- Automatic Food Cost Calculation

### 💰 Billing System
- Room Charges
- Food Charges
- Tax Calculation
- Grand Total
- Invoice Generation

### 📊 Reports & Dashboard
- Daily Revenue
- Occupancy Rate
- Most Ordered Food Items
- Customer History

---

## 🛠 Tech Stack

- Python 3.11+
- Django 5+
- PostgreSQL (Recommended)
- Bootstrap / Tailwind
- Chart.js
- WeasyPrint (PDF Invoices)

---

## 📂 Project Structure

```
staysync_hms/
│
├── accounts/
├── customers/
├── rooms/
├── bookings/
├── kitchen/
├── billing/
├── dashboard/
│
├── templates/
├── static/
└── manage.py
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/staysync-hms.git
cd staysync-hms
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If requirements.txt not created:

```bash
pip install django psycopg2-binary pillow weasyprint
```

---

### 4️⃣ Configure Database

In `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'staysync_db',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Create DB in PostgreSQL:

```sql
CREATE DATABASE staysync_db;
```

---

### 5️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

### 7️⃣ Run Server

```bash
python manage.py runserver
```

Visit:
```
http://127.0.0.1:8000/
```

Admin Panel:
```
http://127.0.0.1:8000/admin
```

---

## 🔐 User Roles

| Role | Access |
|------|--------|
| Admin | Full Control |
| Reception | Booking & Billing |
| Kitchen Staff | Food Orders Only |
| Manager | Reports & Dashboard |

---

## 🧮 Billing Logic

Room Cost = Price Per Day × Total Days  
Food Cost = Sum of All Orders  
Tax = 18%  
Grand Total = Room Cost + Food Cost + Tax  

---

## 📈 Future Improvements

- Online Booking API
- QR Code Room Ordering
- SMS / Email Notifications
- Payment Gateway Integration
- Mobile App Version

---

## 📜 License

MIT License

---

## 👨‍💻 Author

Harsha Seshadri  
Built with ❤️ using Django
