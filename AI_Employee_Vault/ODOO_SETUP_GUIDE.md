# 📦 ODOO COMMUNITY SETUP GUIDE

**Deploy Odoo Community for Gold Tier AI Employee**

---

## 🎯 WHAT IS ODOO?

**Odoo Community** = Free, open-source business management software

**For AI Employee:**
- Professional accounting system
- Invoice creation and tracking
- Payment management
- Revenue reporting
- Client/vendor database

---

## 🚀 QUICK START (5 Minutes)

### **Option 1: Local Docker (Recommended for Testing)**

```bash
# 1. Install Docker Desktop (if not installed)
# Download from: https://www.docker.com/products/docker-desktop

# 2. Run Odoo Community
docker run -d \
  -p 8069:8069 \
  --name odoo \
  -v odoo-data:/var/lib/odoo \
  odoo:19.0

# 3. Access Odoo
# Open browser: http://localhost:8069

# 4. Create database
# - Database name: odoo_db
# - Email: your-email@example.com
# - Password: choose-password

# 5. Install Accounting app
# - Click "Accounting" → Install
```

### **Option 2: Docker Compose (Persistent)**

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  odoo:
    image: odoo:19.0
    container_name: odoo
    ports:
      - "8069:8069"
    volumes:
      - odoo-data:/var/lib/odoo
    environment:
      - ODOO_DB=odoo_db
      - ODOO_ADMIN=admin
    depends_on:
      - db

  db:
    image: postgres:15
    container_name: odoo-db
    environment:
      - POSTGRES_DB=odoo_db
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=odoo_password
    volumes:
      - db-data:/var/lib/postgresql/data

volumes:
  odoo-data:
  db-data:
```

Run:
```bash
docker-compose up -d
```

### **Option 3: Cloud VM (Production)**

For Platinum Tier - deploy on Oracle/AWS cloud VM with HTTPS.

---

## 🔧 CONFIGURE AI EMPLOYEE

### **Step 1: Create Credentials File**

```bash
# Navigate to credentials folder
cd credentials

# Create odoo_config.json
echo {} > odoo_config.json
```

Edit `odoo_config.json`:

```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "your-admin-password"
}
```

### **Step 2: Add to .env File**

Edit `.env` in project root:

```bash
# Odoo Configuration
ODOO_URL=http://localhost:8069
ODOO_DB=odoo_db
ODOO_USERNAME=admin
ODOO_PASSWORD=your-admin-password
```

### **Step 3: Test Connection**

```bash
cd AI_Employee_Vault/scripts

# Test Odoo connection
python odoo_integration.py --test-connection

# Expected output:
# ✅ Connected to Odoo!
```

---

## 📚 FIRST STEPS IN ODOO

### **1. Install Accounting App**

1. Login to http://localhost:8069
2. Click "Apps" in top menu
3. Search "Accounting"
4. Click "Install" on "Invoicing" (free module)

### **2. Configure Company**

1. Go to Settings → Users & Companies → Companies
2. Edit "Your Company"
3. Add:
   - Company name
   - Address
   - Tax ID
   - Bank account

### **3. Create First Product**

1. Go to Accounting → Products → Products
2. Click "Create"
3. Fill in:
   - Product name: "Consulting Services"
   - Sales price: $100
   - Tax: As per your location

### **4. Create First Invoice (Manual Test)**

1. Go to Accounting → Customers → Invoices
2. Click "Create"
3. Select customer (or create new)
4. Add product line
5. Click "Post"
6. Click "Send & Print" to email

---

## 🤖 AI EMPLOYEE INTEGRATION

### **How AI Uses Odoo:**

```
Scenario: Client emails "Send invoice for Project X"

1. Gmail Watcher detects email
2. Qwen Reasoning creates plan:
   - Create invoice in Odoo
   - Send via email
   - Log transaction
3. Odoo Integration:
   - Calls: create_invoice("Client", "email", 2000, "Project X")
   - Odoo creates invoice #INV/2026/001
   - Returns invoice data
4. Approval Workflow:
   - Creates approval file
   - You approve
   - Sends invoice via Gmail
5. Audit Logging:
   - Logs: invoice_created, Odoo, $2000
6. CEO Briefing:
   - Next Monday: Includes "$2000 revenue from Client"
```

### **Commands:**

```bash
# Create invoice via AI
python odoo_integration.py --create-invoice "John Doe" "john@example.com" 2000

# Generate revenue report
python odoo_integration.py --revenue-report

# Check outstanding invoices
python odoo_integration.py --outstanding
```

---

## 📊 ODOO DATA IN CEO BRIEFING

**CEO Briefing automatically includes Odoo data:**

```markdown
## Revenue & Financials (from Odoo)

| Metric | Value | Target |
|--------|-------|--------|
| Total Revenue | $8,500 | $10,000 |
| Target Progress | 85% | 100% |
| Invoices Sent | 5 | - |
| Invoices Paid | 3 | - |
| Outstanding | $2,500 | - |

### Recent Invoices (from Odoo)
- INV/2026/001: $2,000 - Paid ✅
- INV/2026/002: $1,500 - Paid ✅
- INV/2026/003: $3,000 - Pending ⏳
- INV/2026/004: $2,000 - Pending ⏳
```

---

## 🔍 TROUBLESHOOTING

### **"Connection refused"**

```bash
# Check if Odoo is running
docker ps | grep odoo

# If not running, start it
docker start odoo

# Check logs
docker logs odoo
```

### **"Database does not exist"**

```bash
# Access Odoo in browser
# http://localhost:8069

# Create new database
# Follow database creation wizard
```

### **"Authentication failed"**

```bash
# Check credentials in odoo_config.json
# Verify username/password in Odoo
# Reset password: Settings → Users → Edit → Change password
```

### **"Accounting app not installed"**

```bash
# Login to Odoo
# Apps → Search "Invoicing" → Install
# (Invoicing is free, full Accounting is Enterprise)
```

---

## 📁 ODOO WORKFLOWS

### **Workflow 1: Create Invoice from Email**

```
Email: "Please send invoice for Project X"
↓
AI creates: Needs_Action/email/EMAIL_invoice_request.md
↓
Qwen creates: Plans/PLAN_invoice_project_x.md
↓
Odoo Integration:
  - create_invoice("Client Name", "email", amount, "Project X")
  - Returns: {number: "INV/2026/001", amount: 2000}
↓
Approval: Pending_Approval/INVOICE_001.md
↓
You approve → Send via Gmail
↓
Done: Done/email/EMAIL_*.md
↓
Odoo: Invoice marked as sent
```

### **Workflow 2: Track Payment**

```
Client pays invoice
↓
Email notification from bank/PayPal
↓
AI detects: "Payment received"
↓
Odoo Integration:
  - mark_invoice_paid(invoice_id, amount)
↓
Odoo: Invoice marked as paid
↓
CEO Briefing: Revenue updated
```

### **Workflow 3: Follow Up on Overdue Invoice**

```
Odoo: Invoice overdue (payment_state = 'not_paid')
↓
Odoo Integration checks daily:
  - get_outstanding_invoices()
  - Filters: invoice_date_due < today
↓
AI creates: Needs_Action/email/OVERDUE_INV_001.md
↓
Qwen suggests: "Friendly payment reminder"
↓
You approve → Send reminder email
```

---

## 🎯 ODOO MODULES FOR AI EMPLOYEE

### **Core Modules (Required):**

| Module | Purpose | AI Integration |
|--------|---------|----------------|
| Invoicing | Create/send invoices | ✅ Full integration |
| Contacts | Client/vendor database | ✅ Auto-create contacts |
| Accounting | Financial reports | ✅ Revenue tracking |

### **Optional Modules:**

| Module | Purpose | Future Integration |
|--------|---------|-------------------|
| CRM | Lead tracking | Platinum Tier |
| Project | Project management | Platinum Tier |
| Inventory | Product tracking | Platinum Tier |
| POS | Point of sale | Platinum Tier |
| eCommerce | Online store | Platinum Tier |

---

## 📈 ODOO API REFERENCE

### **create_invoice(partner_name, partner_email, amount, description, due_days=30)**

```python
# Example
invoice = odoo.create_invoice(
    partner_name="Acme Corp",
    partner_email="billing@acme.com",
    amount=2500.00,
    description="Web Development - Phase 1",
    due_days=30
)

# Returns:
{
    'id': 123,
    'number': 'INV/2026/001',
    'amount': 2500.00,
    'partner': 'Acme Corp',
    'state': 'draft'
}
```

### **mark_invoice_paid(invoice_id, amount=None)**

```python
# Example
success = odoo.mark_invoice_paid(123, 2500.00)

# Returns: True/False
```

### **get_revenue_this_month()**

```python
# Example
revenue = odoo.get_revenue_this_month()

# Returns:
{
    'period': 'March 2026',
    'total_revenue': 8500.00,
    'invoice_count': 5,
    'invoices': [...]
}
```

### **get_outstanding_invoices()**

```python
# Example
outstanding = odoo.get_outstanding_invoices()

# Returns: List of unpaid invoices
[
    {
        'name': 'INV/2026/001',
        'partner_id': 456,
        'amount_total': 2000.00,
        'invoice_date_due': '2026-03-15'
    },
    ...
]
```

---

## 🏆 PRODUCTION DEPLOYMENT (Platinum Tier)

### **Cloud VM Setup:**

```bash
# 1. Create Oracle Cloud VM (Free Tier)
# - Ubuntu 22.04
# - 4 CPU, 24GB RAM

# 2. Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# 3. Run Odoo with HTTPS
docker run -d \
  -p 443:8069 \
  --name odoo \
  -v odoo-data:/var/lib/odoo \
  -v /path/to/ssl:/etc/ssl \
  odoo:19.0

# 4. Configure reverse proxy (Nginx)
# 5. Set up automatic backups
# 6. Configure monitoring
```

### **Security:**

```bash
# Change admin password
# Enable 2FA
# Restrict IP access
# Regular backups
# SSL/TLS certificate
```

---

## ✅ ODOO CHECKLIST

**Setup:**
- [ ] Docker installed
- [ ] Odoo container running
- [ ] Database created
- [ ] Accounting app installed
- [ ] Company configured
- [ ] Credentials file created
- [ ] Connection tested

**First Use:**
- [ ] Create test invoice
- [ ] Send test invoice
- [ ] Record test payment
- [ ] Generate revenue report
- [ ] Check CEO Briefing includes Odoo data

**Production:**
- [ ] Real company data entered
- [ ] Bank accounts configured
- [ ] Tax rules set up
- [ ] Invoice templates customized
- [ ] Payment terms configured

---

**Odoo Ready!** 🎉

*Your AI Employee now has professional accounting capabilities!*

---

*Odoo Community Setup Guide*  
*Gold Tier AI Employee - Hackathon 0*
