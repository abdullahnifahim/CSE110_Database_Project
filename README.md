# Courier & Logistics Hub Management System

A clean, lightweight **Django 6.1.4 + SQLite** web application for managing regional courier hubs, delivery riders, shipment bookings, Cash-on-Delivery (COD) amounts, and parcel tracking timelines.

> **Database Included:** `db.sqlite3` is **not** ignored by Git — it is tracked directly in this repository with pre-seeded sample data so you can clone and run the project immediately, and inspect every table visually with **DB Browser for SQLite**.

---

## Features

- **4-Table Normalized Schema (`logistics` app):**
  - `Hub` (`logistics_hub`): `name`, `city`
  - `Rider` (`logistics_rider`): `name`, `phone` (unique), `hub` (FK → `Hub`, `PROTECT`)
  - `Shipment` (`logistics_shipment`): `tracking_code` (unique), `sender_name`, `receiver_name`, `origin_hub` (FK → `Hub`), `dest_hub` (FK → `Hub`), `rider` (FK → `Rider`, nullable), `delivery_fee`, `cod_amount`, `status` (`Created`, `In Transit`, `Delivered`), `created_at`
  - `TrackingEvent` (`logistics_trackingevent`): `shipment` (FK → `Shipment`, `CASCADE`), `hub` (FK → `Hub`, `PROTECT`), `note`, `created_at`
- **Web Interface:**
  - Shipment list (`/`) with search (`tracking_code`, `sender_name`, `receiver_name`), `status` filter, and `hub` filter (origin or destination)
  - Inline shipment booking form wrapped in `transaction.atomic()`
  - Chronological tracking timeline view (`/track/<tracking_code>/`)
- **Admin Panel (`/admin/`):** All four models registered with `list_display`, `list_filter`, and `search_fields`.
- **Clean SQLite Setup:** No PyMySQL/MariaDB hacks (`config/__init__.py` is empty), and no pre-installed database triggers (`triggers: []`) so custom SQLite triggers can be added manually if needed.
- **Lab Report:** Includes `LAB_REPORT.pdf` (print-ready A4) and `LAB_REPORT.md`.

---

## Included Sample Data (`db.sqlite3`)

| Table | Row Count |
| :--- | :---: |
| `logistics_hub` | 7 |
| `logistics_rider` | 7 |
| `logistics_shipment` | 10 |
| `logistics_trackingevent` | 25 |

---

## Project Structure

```text
CSE110_Database_Project/
├── config/
│   ├── __init__.py          # Empty (native SQLite)
│   ├── settings.py          # SQLite DB config, 'logistics' registered
│   └── urls.py              # Routes /admin/ and logistics.urls
├── logistics/
│   ├── migrations/
│   │   └── 0001_initial.py  # Creates the 4 logistics_* tables
│   ├── templates/logistics/
│   │   ├── shipment_list.html
│   │   └── tracking_timeline.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3               # Tracked SQLite database with sample data
├── LAB_REPORT.pdf           # Print-ready A4 Lab Report
├── LAB_REPORT.md            # Markdown source of Lab Report
├── manage.py
├── requirements.txt         # Django==6.1.4
└── .gitignore               # Ignores .venv/, __pycache__/, SQLite temp files
```

---

## A-to-Z Setup & Run Guide (All Operating Systems)

### 1. Ubuntu / Kubuntu (KDE Plasma) / Debian Linux

```bash
# Install prerequisites
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip sqlite3 sqlitebrowser

# Clone the repository
git clone https://github.com/abdullahnifahim/CSE110_Database_Project.git
cd CSE110_Database_Project

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server (db.sqlite3 with data is already included)
python manage.py runserver
```

### 2. Arch Linux / Manjaro / EndeavourOS

```bash
# Install prerequisites
sudo pacman -S --needed git python python-pip sqlite sqlitebrowser

# Clone, setup venv, install, and run
git clone https://github.com/abdullahnifahim/CSE110_Database_Project.git
cd CSE110_Database_Project
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

### 3. Fedora / RHEL-based Linux

```bash
# Install prerequisites
sudo dnf install -y git python3 python3-pip sqlite sqlitebrowser

# Clone, setup venv, install, and run
git clone https://github.com/abdullahnifahim/CSE110_Database_Project.git
cd CSE110_Database_Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

### 4. Windows 10 / 11 (PowerShell)

1. Install **Python 3.12+** (check **"Add python.exe to PATH"**) and **Git for Windows**.
2. Optionally install **DB Browser for SQLite** from https://sqlitebrowser.org/.
3. Run in PowerShell:

```powershell
git clone https://github.com/abdullahnifahim/CSE110_Database_Project.git
cd CSE110_Database_Project

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
python manage.py runserver
```

> If PowerShell blocks script activation, run once:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### 5. macOS (Homebrew)

```bash
# Install prerequisites
brew install git python sqlite
brew install --cask db-browser-for-sqlite

# Clone, setup venv, install, and run
git clone https://github.com/abdullahnifahim/CSE110_Database_Project.git
cd CSE110_Database_Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

---

## Using the Application

Once `python manage.py runserver` is running, open:

- **Shipment List & Booking:** http://127.0.0.1:8000/
- **Tracking Timeline (example):** http://127.0.0.1:8000/track/TRK-1001/
- **Django Admin Panel:** http://127.0.0.1:8000/admin/

### Create an Admin Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Apply Any New Migrations (Optional — keeps existing data safe)

```bash
python manage.py migrate
```

---

## Viewing & Editing Data with DB Browser for SQLite

- **Linux / macOS:**
  ```bash
  sqlitebrowser db.sqlite3
  ```
- **Windows:** Open **DB Browser for SQLite** → **Open Database** → select `db.sqlite3`.

Inside DB Browser:
- **Database Structure:** View all 4 `logistics_*` tables and any custom triggers you add.
- **Browse Data:** Inspect or edit rows directly in table view.
- **Execute SQL:** Run custom SQL queries or `CREATE TRIGGER` statements.

> **Git Tip:** Always click **Write Changes** and close DB Browser for SQLite before running `git add db.sqlite3` and `git commit`, so no temporary `-wal`/`-shm` or lock files remain uncommitted.
