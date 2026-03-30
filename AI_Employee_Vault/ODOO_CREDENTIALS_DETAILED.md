# 📦 ODOO SETUP - ULTRA DETAILED GUIDE

**Step-by-Step with Screenshots Description**

---

## 🎯 OVERVIEW

**What is Odoo?**
- Business management software (ERP)
- We use it for **Accounting/Invoicing**
- Tracks revenue, expenses, clients, invoices
- AI creates invoices automatically

**Deployment Options:**
1. **Local (This Guide)** - Free, for testing
2. **Cloud (Platinum Tier)** - Paid, for production

**Time Required:** 30-45 minutes

---

## 📋 PREREQUISITES

**You Need:**
- [x] Windows 10/11
- [x] 4GB+ free disk space
- [x] Internet connection
- [ ] Docker Desktop (we'll install)

---

## 🚀 STEP-BY-STEP: ODOO LOCAL DEPLOYMENT

### **STEP 1: Download Docker Desktop**

**Action:**
1. Open browser
2. Go to: **https://www.docker.com/products/docker-desktop/**

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop                                     │
│                                                     │
│  Docker Desktop for individuals                     │
│                                                     │
│  Design, build and deliver anything with Docker    │
│                                                     │
│  [Download for Windows] ← CLICK THIS               │
│                                                     │
│  System Requirements:                               │
│  - Windows 10 64-bit: Pro, Enterprise, or Education │
│  - Virtualization enabled                           │
│  - 4GB RAM                                          │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **"Download for Windows"**
2. Download starts: `Docker Desktop Installer.exe`

**If You See Error:**
```
WSL 2 is not installed
```

**Fix:**
1. Click the link in error message
2. Follow WSL 2 installation instructions
3. Come back after WSL 2 installed

---

### **STEP 2: Install Docker Desktop**

**Action:**
1. Find downloaded file: `Docker Desktop Installer.exe`
2. Double-click to run

**What You Should See (Installer):**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop Setup                              │
│                                                     │
│  This will install Docker Desktop on your computer │
│                                                     │
│  [OK] [Cancel]                                     │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **"OK"**
2. Installation starts (5-10 minutes)

**What You Should See (During Install):**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop Setup                              │
│                                                     │
│  Installing...                                     │
│  ████████████████░░░░░░░░ 60%                      │
│                                                     │
│  Please wait...                                    │
└─────────────────────────────────────────────────────┘
```

**After Installation:**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop Setup                              │
│                                                     │
│  Installation Complete!                            │
│                                                     │
│  [Finish]                                          │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **"Finish"**
2. Docker Desktop starts automatically

---

### **STEP 3: Start Docker Desktop**

**What You Should See (First Launch):**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop                                     │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  Starting Docker Desktop...                  │  │
│  │  ████████████████░░░░░░░░                    │  │
│  │                                              │  │
│  │  This may take a few minutes                 │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**After Startup:**
```
┌─────────────────────────────────────────────────────┐
│  Docker Desktop                          [🐳]       │
│                                                     │
│  Docker is running                                  │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  Quick Start                                 │  │
│  │  > docker run hello-world                    │  │
│  │                                              │  │
│  │  [Run]                                       │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Settings [⚙]                                      │
└─────────────────────────────────────────────────────┘
```

**✅ DOCKER IS RUNNING!**

**Check System Tray:**
- Look for 🐳 (whale icon) in system tray (bottom right)
- If whale is animated: Docker is starting
- If whale is still: Docker is running

---

### **STEP 4: Verify Docker Installation**

**Action:**
1. Open PowerShell
2. Type this command:

```powershell
docker --version
```

**What You Should See:**
```
Docker version 24.0.7, build afdd53b
```

**Also Run:**
```powershell
docker ps
```

**What You Should See:**
```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```

**✅ If you see this:** Docker is working correctly!

---

### **STEP 5: Download Odoo Docker Image**

**Action:**
1. In PowerShell, run this command:

```powershell
docker pull odoo:19.0
```

**What You Should See:**
```
19.0: Pulling from library/odoo
59bf1c3509f3: Pull complete
2c6938b06e6a: Pull complete
a3c731ffd1a3: Pull complete
...
Digest: sha256:abc123...
Status: Downloaded newer image for odoo:19.0
odoo:19.0
```

**This Takes:** 5-10 minutes (depends on internet speed)

**What's Happening:**
- Docker downloads Odoo software
- ~500MB download
- All dependencies included

---

### **STEP 6: Run Odoo Container**

**Action:**
1. In PowerShell, run this command:

```powershell
docker run -d -p 8069:8069 --name odoo -v odoo-data:/var/lib/odoo odoo:19.0
```

**Command Breakdown:**
```
docker run          # Create and start container
  -d                # Run in background (detached)
  -p 8069:8069      # Map port 8069 (host) to 8069 (container)
  --name odoo       # Name the container "odoo"
  -v odoo-data:...  # Create persistent storage volume
  odoo:19.0         # Use odoo version 19.0 image
```

**What You Should See:**
```
a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0
```

**That Long String:** Container ID (yours will be different)

**Verify Container is Running:**
```powershell
docker ps
```

**What You Should See:**
```
CONTAINER ID   IMAGE      COMMAND                  CREATED          STATUS          PORTS                    NAMES
a1b2c3d4e5f6   odoo:19.0  "/entrypoint.sh 'odoo"   10 seconds ago   Up 9 seconds    0.0.0.0:8069->8069/tcp   odoo
```

**✅ ODOO IS RUNNING!**

---

### **STEP 7: Access Odoo in Browser**

**Action:**
1. Open browser (Chrome, Edge, Firefox)
2. Go to: **http://localhost:8069**

**What You Should See (First Load):**
```
┌─────────────────────────────────────────────────────┐
│  Odoo                                              │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  Configure Odoo                              │  │
│  │                                              │  │
│  │  Master password:                            │  │
│  │  ┌────────────────────────────────────────┐  │  │
│  │  │ ●●●●●●●●●●                            │  │  │ ← CHOOSE PASSWORD
│  │  └────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │  Database name:                              │  │
│  │  ┌────────────────────────────────────────┐  │  │
│  │  │ odoo_db                                │  │  │ ← TYPE THIS
│  │  └────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │  Email:                                      │  │
│  │  ┌────────────────────────────────────────┐  │  │
│  │  │ your-email@gmail.com                   │  │  │ ← YOUR EMAIL
│  │  └────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │  Password:                                   │  │
│  │  ┌────────────────────────────────────────┐  │  │
│  │  │ ●●●●●●●●●●                            │  │  │ ← CHOOSE PASSWORD
│  │  └────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │  [Create Database] ← CLICK                   │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. **Master password:** Choose any password (example: `admin123`)
   - This is for database management
   - **WRITE IT DOWN!** You'll need it later
2. **Database name:** Type `odoo_db`
3. **Email:** Enter your email
4. **Password:** Choose password for Odoo admin (example: `OdooAdmin123`)
5. Click **"Create Database"**

**What You Should See (Creating):**
```
┌─────────────────────────────────────────────────────┐
│  Odoo                                              │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  Creating database...                        │  │
│  │  ████████████████░░░░░░░░                    │  │
│  │                                              │  │
│  │  This may take a minute                      │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Takes:** 1-2 minutes

---

### **STEP 8: Odoo Loads - Select Apps**

**What You Should See (After Database Created):**
```
┌─────────────────────────────────────────────────────┐
│  Odoo                                              │
│                                                     │
│  Welcome to Odoo!                                  │
│                                                     │
│  Select the apps you want to use:                  │
│                                                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐ │
│  │  💰         │  │  👥         │  │  📊         │ │
│  │  Invoicing  │  │  CRM        │  │  Project    │ │
│  │  [Install]  │  │  [Install]  │  │  [Install]  │ │
│  └─────────────┘  └─────────────┘  └─────────────┘ │
│                                                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐ │
│  │  🛒         │  │  ⚙️         │  │  📁         │ │
│  │  Sales      │  │  Settings   │  │  Accounting │ │
│  │  [Install]  │  │  [Install]  │  │  [Install]  │ │
│  └─────────────┘  └─────────────┘  └─────────────┘ │
│                                                     │
│  [Skip]                                            │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **[Install]** on **"Invoicing"** app
   - This is free accounting
   - What we need for AI Employee

**What You Should See (Installing):**
```
┌─────────────────────────────────────────────────────┐
│  Odoo                                              │
│                                                     │
│  Installing Invoicing...                           │
│  ████████████████░░░░░░░░                          │
│                                                     │
│  Please wait...                                    │
└─────────────────────────────────────────────────────┘
```

**Takes:** 30-60 seconds

**After Installation:**
```
┌─────────────────────────────────────────────────────┐
│  Odoo                                    [⚙] [👤]   │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  INVOICING                                   │  │
│  │  ─────────────────────────────────────────   │  │
│  │  [Dashboard] [Customers] [Invoices]          │  │
│  │  [Reports] [Configuration]                   │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Welcome to Invoicing!                             │
│  Let's create your first invoice.                  │
│                                                     │
│  [Create Invoice]                                  │
└─────────────────────────────────────────────────────┘
```

**✅ ODOO IS READY!**

---

### **STEP 9: Create Test Customer**

**Action:**
1. Click **"Customers"** in top menu
2. Click **"Create"** button

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Customers / New Customer                           │
│                                                     │
│  Company Name:                                      │
│  ┌──────────────────────────────────────────────┐  │
│  │ Test Client                                  │  │ ← TYPE
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Email:                                             │
│  ┌──────────────────────────────────────────────┐  │
│  │ test@example.com                             │  │ ← TYPE
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Phone:                                             │
│  ┌──────────────────────────────────────────────┐  │
│  │ +1234567890                                  │  │ ← OPTIONAL
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Save]                                            │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. **Company Name:** `Test Client`
2. **Email:** `test@example.com`
3. Click **"Save"**

**What You Should See:**
```
✓ Customer created successfully
```

---

### **STEP 10: Create Test Invoice**

**Action:**
1. Click **"Invoices"** in top menu
2. Click **"Create"** button

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Invoices / New Invoice                             │
│                                                     │
│  Customer:                                          │
│  ┌──────────────────────────────────────────────┐  │
│  │ Test Client ▼                                │  │ ← SELECT
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Invoice Date:                                      │
│  ┌──────────────────────────────────────────────┐  │
│  │ 03/12/2026                                   │  │ ← TODAY
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Invoice Lines:                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │ Label              | Qty | Price | Amount    │  │
│  │ ───────────────────────────────────────────  │  │
│  │ AI Services        |  1   | 100.00 | 100.00  │  │ ← ADD ONE
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Total: $100.00                                     │
│                                                     │
│  [Save] [Confirm]                                   │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. **Customer:** Select "Test Client"
2. **Invoice Date:** Today's date
3. Click **"Add a line"**
4. **Label:** `AI Services`
5. **Quantity:** `1`
6. **Price:** `100.00`
7. Click **"Save"**
8. Click **"Confirm"**

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Invoice INV/2026/0001                              │
│                                                     │
│  Status: Posted ✓                                   │
│  Customer: Test Client                              │
│  Amount: $100.00                                    │
│                                                     │
│  [Send by Email] [Print] [Register Payment]         │
└─────────────────────────────────────────────────────┘
```

**✅ INVOICE CREATED!**

**Note the Invoice Number:** `INV/2026/0001` (yours will be different)

---

### **STEP 11: Create Credentials File**

**Action:**
1. Open Notepad
2. Copy this template:

```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "YOUR_ADMIN_PASSWORD"
}
```

3. Replace with YOUR values:

**What You Need:**
- **url:** `http://localhost:8069` (always this for local)
- **database:** `odoo_db` (what you typed in Step 7)
- **username:** `admin` (default admin user)
- **password:** The **Odoo admin password** you chose in Step 7

**Example:**
```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "OdooAdmin123"
}
```

4. Save as: `credentials/odoo_config.json`

**Full Path:**
```
C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\credentials\odoo_config.json
```

---

### **STEP 12: Test Odoo Connection**

**Action:**
1. Open PowerShell
2. Navigate to scripts folder:

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
```

3. Run test command:

```powershell
python odoo_integration.py --test-connection
```

**What You Should See (Success):**
```
Odoo Integration - Connection Test
============================================================
[✓] Connected to Odoo!
    URL: http://localhost:8069
    Database: odoo_db
    User ID: 2
    Username: admin
[✓] Odoo is ready for AI Employee
============================================================
```

**✅ ODOO IS CONNECTED!**

---

### **STEP 13: Test Invoice Creation via AI**

**Action:**
1. In PowerShell (scripts folder), run:

```powershell
python odoo_integration.py --create-invoice "New Client" "client@example.com" 500 "AI Services"
```

**What You Should See:**
```
Odoo Integration - Create Invoice
============================================================
[✓] Creating customer: New Client
[✓] Customer created: ID 15
[✓] Creating invoice for $500.00
[✓] Invoice created: INV/2026/0002
[✓] Amount: $500.00
[✓] Status: Posted
============================================================
```

**Verify in Odoo:**
1. Open browser: http://localhost:8069
2. Login with admin password
3. Click **"Invoicing"** app
4. Click **"Invoices"**
5. See your new invoice: `INV/2026/0002`

**✅ AI CAN CREATE INVOICES!**

---

### **STEP 14: Test Revenue Report**

**Action:**
1. In PowerShell, run:

```powershell
python odoo_integration.py --revenue-report
```

**What You Should See:**
```
Odoo Integration - Revenue Report
============================================================
Revenue Report (Last 30 Days)
-----------------------------
Total Revenue: $600.00
Invoices Created: 2
Average Invoice: $300.00

Top Customers:
1. Test Client: $100.00
2. New Client: $500.00
============================================================
Report saved to: Briefings/revenue_report_2026-03-12.md
```

**Check Report:**
```powershell
cd ..
type Briefings\revenue_report_2026-03-12.md
```

**What You Should See:**
```markdown
# Revenue Report - March 12, 2026

## Summary
- Total Revenue: $600.00
- Invoices: 2
- Average: $300.00

## Top Customers
1. Test Client: $100.00
2. New Client: $500.00
```

**✅ REVENUE REPORTS WORK!**

---

## 📋 VERIFICATION CHECKLIST

**Did Everything Work?**

- [ ] Docker Desktop installed
- [ ] Docker is running (whale icon in system tray)
- [ ] Odoo container running (`docker ps` shows it)
- [ ] Can access http://localhost:8069
- [ ] Logged into Odoo
- [ ] Invoicing app installed
- [ ] Created test customer
- [ ] Created test invoice
- [ ] Created `credentials/odoo_config.json`
- [ ] Connection test passed
- [ ] AI can create invoices
- [ ] Revenue reports generated

**If all checked:** 🎉 **ODOO COMPLETE!**

---

## 🔧 COMMON COMMANDS

### **Check if Odoo is Running:**
```powershell
docker ps | grep odoo
```

**Expected:**
```
a1b2c3d4e5f6   odoo:19.0   "...odoo"   2 hours ago   Up 2 hours   odoo
```

### **Stop Odoo:**
```powershell
docker stop odoo
```

**Expected:**
```
odoo
```

### **Start Odoo:**
```powershell
docker start odoo
```

**Expected:**
```
odoo
```

### **View Odoo Logs:**
```powershell
docker logs odoo
```

**Expected:**
```
2026-03-12 10:30:00,123 INFO ? odoo: Odoo version 19.0
2026-03-12 10:30:01,456 INFO ? odoo: Database: odoo_db
...
```

### **Restart Odoo:**
```powershell
docker restart odoo
```

---

## 🐛 TROUBLESHOOTING

### **Problem: Docker won't install**

**Error:** "WSL 2 is required"

**Solution:**
1. Open PowerShell as Administrator
2. Run:
```powershell
wsl --install
```
3. Restart computer
4. Try Docker install again

### **Problem: Port 8069 already in use**

**Error:** "Bind for 0.0.0.0:8069 failed: port is already allocated"

**Solution:**
1. Find what's using port 8069:
```powershell
netstat -ano | findstr :8069
```
2. Kill the process or use different port:
```powershell
docker run -d -p 8070:8069 --name odoo odoo:19.0
```
3. Access at: http://localhost:8070

### **Problem: Can't access http://localhost:8069**

**Check if Odoo is running:**
```powershell
docker ps
```

**If not running:**
```powershell
docker start odoo
```

**Wait 30 seconds**, then try again.

### **Problem: Forgot admin password**

**Solution:**
1. Stop Odoo:
```powershell
docker stop odoo
```
2. Delete database volume:
```powershell
docker volume rm odoo-data
```
3. Start fresh:
```powershell
docker run -d -p 8069:8069 --name odoo odoo:19.0
```

**⚠️ WARNING:** This deletes all data!

### **Problem: Connection test fails**

**Error:** "Connection refused"

**Solution:**
1. Check Odoo is running:
```powershell
docker ps
```
2. Check credentials file:
```powershell
type ..\credentials\odoo_config.json
```
3. Verify password is correct
4. Try accessing http://localhost:8069 in browser

---

## 📊 WHAT YOU CAN DO NOW

**With Odoo connected:**

1. **Create Invoices Automatically:**
   - AI creates invoice when client requests
   - Sends to Pending_Approval/
   - You approve → Invoice sent

2. **Track Revenue:**
   - AI monitors all invoices
   - Calculates MTD revenue
   - Reports in CEO Briefing

3. **Manage Customers:**
   - AI creates new customers
   - Tracks payment history
   - Sends follow-ups

4. **Generate Reports:**
   - Weekly revenue reports
   - Customer summaries
   - Invoice status tracking

---

## 🎉 YOU'RE DONE!

**Odoo is set up and connected!**

**Next Steps:**
1. ✅ Leave Odoo running (`docker start odoo`)
2. ✅ Test with: `python odoo_integration.py --test-connection`
3. ✅ Run Gold Tier: `python gold_tier_orchestrator.py --start`

**Odoo will now:**
- Track all invoices
- Monitor revenue
- Generate reports for CEO Briefing
- Integrate with AI Employee workflows

---

*Odoo Ultra-Detailed Guide*  
*Hackathon 0 - Gold Tier AI Employee*  
*Step-by-Step with Visual Descriptions*
