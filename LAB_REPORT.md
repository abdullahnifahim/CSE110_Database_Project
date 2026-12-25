<div align="center">

# Green University of Bangladesh
### Department of Computer Science and Engineering (CSE)
**Semester:** (Fall, Year: 2026), B.Sc. in CSE (Day)

---

# Courier & Logistics Hub Management System Using Django and SQLite

---

**Course Title:** *[Insert Course Title, e.g., Database System Lab]*  
**Course Code:** *[Insert Course Code]*  
**Section:** *[Insert Section]*  

### Students Details

| Name | ID |
| :---: | :---: |
| *[Student Name 1]* | *[Student ID 1]* |
| *[Student Name 2]* | *[Student ID 2]* |

**Submission Date:** *[Insert Submission Date]*  
**Course Teacher’s Name:** *[Insert Course Teacher’s Name]*  

*\[For teachers use only: Don’t write anything inside this box\]*

| **Lab Project Status** | |
| :--- | :--- |
| **Marks:** | **Signature:** |
| **Comments:** | **Date:** |

</div>

---

## Contents

- **1 Introduction**
  - 1.1 Overview
  - 1.2 Motivation
  - 1.3 Problem Definition
    - 1.3.1 Problem Statement
    - 1.3.2 Complex Engineering Problem
  - 1.4 Design Goals/Objectives
  - 1.5 Application
- **2 Design/Development/Implementation of the Project**
  - 2.1 Introduction
  - 2.2 Project Details
    - 2.2.1 Relational Database Schema & ER Design
    - 2.2.2 Table Specifications
  - 2.3 Implementation
    - 2.3.1 Project Architecture & Workflow
    - 2.3.2 Tools and Libraries
    - 2.3.3 Key Implementation Details
  - 2.4 Algorithms
- **3 Performance Evaluation**
  - 3.1 Simulation Environment / Simulation Procedure
    - 3.1.1 Development & Deployment Environment
    - 3.1.2 Setup, Migration, and Inspection Procedure
  - 3.2 Results Analysis/Testing
    - 3.2.1 Database Verification & Record Summary
    - 3.2.2 Functional View & Filter Testing
    - 3.2.3 Shipment Status Distribution Analysis
  - 3.3 Results Overall Discussion
    - 3.3.1 Complex Engineering Problem Discussion
- **4 Conclusion**
  - 4.1 Discussion
  - 4.2 Limitations
  - 4.3 Scope of Future Work
- **References**

---

# Chapter 1

# Introduction

## 1.1 Overview

The **Courier & Logistics Hub Management System** is a lightweight, full-stack web application built with **Django 6.1.4** and **SQLite (`db.sqlite3`)**. It models the core operational workflow of a multi-hub parcel delivery network: managing regional hubs, assigning delivery riders, booking shipments with delivery fees and Cash-on-Delivery (COD) amounts, filtering shipments by hub or status, and inspecting chronological parcel tracking timelines.

The architecture is intentionally kept minimal, readable, and portable. All relational data is stored inside a single self-contained SQLite database file (`db.sqlite3`) that can be cloned from GitHub, inspected visually using **DB Browser for SQLite**, and run locally on Linux environments such as Kubuntu (KDE Plasma) without configuring an external database server.

## 1.2 Motivation

Small and mid-sized courier operations in developing markets frequently rely on spreadsheets, paper manifests, or disconnected messaging tools to track inter-hub parcels. These manual approaches lead to lost tracking updates, duplicate entries, missing COD reconciliation, and slow customer lookup times.

From an academic perspective, designing a small, normalized relational schema inside a modern web framework (Django) demonstrates practical database engineering principles: primary/foreign key integrity, referential constraints (`PROTECT`, `SET_NULL`, `CASCADE`), atomic transactions (`transaction.atomic()`), unique constraints, and clean separation between data models, business logic, and presentation templates [1][2]. Using SQLite additionally enables zero-configuration portability and direct SQL-level inspection and trigger experimentation in DB Browser for SQLite [3].

## 1.3 Problem Definition

### 1.3.1 Problem Statement

Courier hub operators need a centralized yet lightweight system capable of:
1. Storing regional **Hub** locations and **Rider** contact profiles without duplicate phone numbers.
2. Recording **Shipment** bookings linking origin hub, destination hub, optional assigned rider, delivery fee, COD amount, and current status (`Created`, `In Transit`, `Delivered`) under a unique `tracking_code`.
3. Maintaining an ordered, auditable history of **TrackingEvent** logs per shipment so operators and customers can verify parcel movement across hubs.
4. Providing fast search and multi-criteria filtering (by tracking code, sender, receiver, status, and origin/destination hub) alongside an administrative interface for full CRUD management.

### 1.3.2 Complex Engineering Problem

**Table 1.1: Summary of the attributes touched by the project**

| Name of the P Attributes | Explain how to address |
| :--- | :--- |
| **P1: Depth of knowledge required** | Applied relational database design (3NF normalization, foreign-key referential actions, atomic transactions) and Django's MVT (Model-View-Template) architecture alongside SQLite storage internals. |
| **P2: Range of conflicting requirements** | Balanced **simplicity and portability** (single-file SQLite database committed with sample data, minimal 4-table schema) against **data integrity and auditability** (unique constraints, protected hub deletions, ordered event timelines). |
| **P3: Depth of analysis required** | Analyzed query patterns for shipment listing and tracking timelines, applying `select_related()` joins and `Q` objects to avoid N+1 query overhead while supporting combined search, status, and hub filters. |
| **P4: Familiarity of issues** | Addressed familiar logistics challenges (parcel tracking, hub routing, rider assignment, COD tracking) using a clean, extensible web implementation suitable for demonstration and custom SQL trigger integration. |
| **P5: Extent of applicable codes** | Followed Django framework conventions, Python PEP 8 style guidelines, relational integrity constraints, CSRF protection, and clean Git repository hygiene (`.gitignore`, `requirements.txt`). |
| **P6: Extent of stakeholder involvement and conflicting requirements** | Considered three stakeholder groups: **Hub Administrators** (need full CRUD and filterable views), **Booking Operators** (need fast, atomic shipment entry), and **End Customers** (need clear, chronological tracking timelines). |
| **P7: Interdependence** | Models, URLs, forms, views, admin panels, and templates are tightly coordinated: changes to `Shipment` fields propagate through `ShipmentForm`, `ShipmentAdmin`, `shipment_list`, `tracking_timeline`, and `db.sqlite3`. |

## 1.4 Design Goals/Objectives

- **Minimal 4-Table Schema:** Implement exactly four Django-managed tables (`Hub`, `Rider`, `Shipment`, `TrackingEvent`) with no `managed = False` workarounds.
- **Data Integrity & Atomicity:** Enforce unique constraints on `Rider.phone` and `Shipment.tracking_code`, explicit `on_delete` policies (`PROTECT`, `SET_NULL`, `CASCADE`), and wrap booking writes in `transaction.atomic()`.
- **Clean MVT Web Interface:** Deliver a responsive shipment list with search/status/hub filters, an inline booking form, and a dedicated tracking timeline view using only two clean HTML templates.
- **Administrative Control:** Register all four models in Django Admin with useful `list_display`, `list_filter`, and `search_fields`.
- **Cross-Platform Portability & Direct DB Access:** Keep `db.sqlite3` tracked in Git alongside `requirements.txt` and `.gitignore` so the entire project and sample dataset can be cloned and inspected via DB Browser for SQLite on Kubuntu or any Linux machine.

## 1.5 Application

Real-world applications of this system include:
- **Local Courier & E-commerce Delivery Startups:** Tracking inter-district parcels across hubs with Cash-on-Delivery (COD) visibility.
- **University / Campus Mailrooms:** Managing incoming and outgoing parcels across departmental collection points.
- **Database Systems Laboratory Demonstration:** Serving as a clean, runnable sandbox where students can inspect normalized tables in DB Browser for SQLite and write custom SQL queries, views, or `AFTER INSERT` / `AFTER UPDATE` triggers directly on `db.sqlite3`.

---

# Chapter 2

# Design/Development/Implementation of the Project

## 2.1 Introduction

The project follows Django’s **Model-View-Template (MVT)** architectural pattern [1], backed by **SQLite 3** as the relational engine [3]. Business data is defined declaratively in `logistics/models.py`, translated into SQLite tables through Django migrations (`0001_initial.py`), exposed through function-based views in `logistics/views.py`, and rendered via server-side HTML templates. Django’s built-in admin interface provides structured backend management for all entities.

## 2.2 Project Details

### 2.2.1 Relational Database Schema & ER Design

```mermaid
erDiagram
    HUB ||--o{ RIDER : "employs (PROTECT)"
    HUB ||--o{ SHIPMENT : "origin_hub / sent_shipments (PROTECT)"
    HUB ||--o{ SHIPMENT : "dest_hub / received_shipments (PROTECT)"
    RIDER ||--o{ SHIPMENT : "assigned to (SET_NULL)"
    SHIPMENT ||--o{ TRACKING_EVENT : "events (CASCADE)"
    HUB ||--o{ TRACKING_EVENT : "recorded at (PROTECT)"

    HUB {
        int id PK
        varchar name
        varchar city
    }
    RIDER {
        int id PK
        varchar name
        varchar phone UK
        int hub_id FK
    }
    SHIPMENT {
        int id PK
        varchar tracking_code UK
        varchar sender_name
        varchar receiver_name
        int origin_hub_id FK
        int dest_hub_id FK
        int rider_id FK "nullable"
        decimal delivery_fee
        decimal cod_amount
        varchar status
        datetime created_at
    }
    TRACKING_EVENT {
        int id PK
        int shipment_id FK
        int hub_id FK
        varchar note
        datetime created_at
    }
```

*Figure 2.1: Entity-Relationship (ER) diagram of the four normalized tables in the `logistics` application.*

### 2.2.2 Table Specifications

| SQLite Table | Django Model | Key Fields & Constraints | Referential Policy |
| :--- | :--- | :--- | :--- |
| `logistics_hub` | `Hub` | `id` (PK), `name` (`CharField(100)`), `city` (`CharField(100)`) | Referenced by `Rider`, `Shipment`, `TrackingEvent` |
| `logistics_rider` | `Rider` | `id` (PK), `name` (`CharField(100)`), `phone` (`CharField(20)`, **UNIQUE**), `hub_id` (FK) | `on_delete=PROTECT` on `hub` |
| `logistics_shipment` | `Shipment` | `id` (PK), `tracking_code` (`CharField(32)`, **UNIQUE**), `sender_name`, `receiver_name`, `origin_hub_id` (FK), `dest_hub_id` (FK), `rider_id` (FK, **NULLABLE**), `delivery_fee` (`Decimal(10,2)`), `cod_amount` (`Decimal(10,2)`), `status` (`Created`/`In Transit`/`Delivered`), `created_at` | `PROTECT` on hubs; `SET_NULL` on `rider` |
| `logistics_trackingevent` | `TrackingEvent` | `id` (PK), `shipment_id` (FK), `hub_id` (FK), `note` (`CharField(255)`), `created_at` | `CASCADE` on `shipment`; `PROTECT` on `hub` |

> **Note on Triggers:** An earlier `AFTER INSERT` SQLite trigger migration (`0002_shipment_insert_trigger.py`) was intentionally rolled back and removed so that the database remains free of pre-installed triggers (`triggers: []`). This allows students/operators to author and attach custom SQLite triggers manually via DB Browser for SQLite or Django migrations as desired.

## 2.3 Implementation

### 2.3.1 Project Architecture & Workflow

```text
courier_hub/
├── config/
│   ├── __init__.py          # Kept empty (native SQLite, no PyMySQL hacks)
│   ├── settings.py          # SQLite DB config, 'logistics' in INSTALLED_APPS
│   ├── urls.py              # Routes /admin/ and includes logistics.urls at /
│   ├── asgi.py
│   └── wsgi.py
├── logistics/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py  # Creates all 4 logistics_* tables
│   ├── templates/logistics/
│   │   ├── shipment_list.html
│   │   └── tracking_timeline.html
│   ├── admin.py             # Admin registrations with list_display/filter/search
│   ├── forms.py             # ShipmentForm (ModelForm)
│   ├── models.py            # Hub, Rider, Shipment, TrackingEvent
│   ├── urls.py              # Routes / and /track/<tracking_code>/
│   └── views.py             # shipment_list, tracking_timeline
├── db.sqlite3               # Portable SQLite database (tracked in Git)
├── manage.py
├── requirements.txt         # Django==6.1.4
└── .gitignore               # Ignores .venv/, __pycache__/, SQLite temp files
```

**Request Workflow:**
1. User navigates to `/` → `shipment_list` fetches filtered `Shipment` rows using `select_related('origin_hub', 'dest_hub', 'rider')` and renders `shipment_list.html`.
2. Submitting the booking form sends `POST /` → validated via `ShipmentForm` → saved inside `transaction.atomic()` → redirects to `/track/<tracking_code>/`.
3. Clicking any tracking code opens `/track/<tracking_code>/` → `tracking_timeline` fetches the `Shipment` and its ordered `events` (`order_by('created_at', 'id')`) and renders `tracking_timeline.html`.
4. Administrators manage `Hub`, `Rider`, `Shipment`, and `TrackingEvent` records at `/admin/`.

### 2.3.2 Tools and Libraries

| Tool / Library | Version / Role |
| :--- | :--- |
| **Python** | 3.14.10 — Runtime language [4] |
| **Django** | 6.1.4 — Web framework, ORM, Admin, Migrations [1] |
| **SQLite 3** | Built-in Python `sqlite3` driver — Embedded RDBMS (`db.sqlite3`) [3] |
| **DB Browser for SQLite** | Visual GUI tool for browsing tables and writing SQL/triggers [5] |
| **Git & GitHub** | Version control & cross-machine syncing (including `db.sqlite3`) |
| **HTML5 / CSS3** | Minimal server-rendered responsive templates (no external JS bloat) |

### 2.3.3 Key Implementation Details

- **Database Configuration (`config/settings.py`):** Configured with `django.db.backends.sqlite3` pointing to `BASE_DIR / 'db.sqlite3'`, with `'logistics'` registered in `INSTALLED_APPS`.
- **Atomic Booking (`logistics/views.py`):**
  ```python
  if request.method == 'POST':
      form = ShipmentForm(request.POST)
      if form.is_valid():
          with transaction.atomic():
              shipment = form.save()
          messages.success(
              request,
              f'Shipment {shipment.tracking_code} booked successfully.',
          )
          return redirect('tracking_timeline', tracking_code=shipment.tracking_code)
  ```
- **Multi-Criteria Search & Filtering (`logistics/views.py`):**
  ```python
  if query:
      shipments = shipments.filter(
          Q(tracking_code__icontains=query)
          | Q(sender_name__icontains=query)
          | Q(receiver_name__icontains=query)
      )
  if status_filter:
      shipments = shipments.filter(status=status_filter)
  if hub_filter.isdigit():
      hub_id = int(hub_filter)
      shipments = shipments.filter(Q(origin_hub_id=hub_id) | Q(dest_hub_id=hub_id))
  ```
- **Admin Registration (`logistics/admin.py`):** All four models (`Hub`, `Rider`, `Shipment`, `TrackingEvent`) are registered with tailored `list_display`, `list_filter`, and `search_fields`.

## 2.4 Algorithms

### Algorithm 1: Atomic Shipment Booking and Multi-Criteria Listing

```text
Input:  HTTP request (method, POST form data or GET params q, status, hub)
Output: Redirect to tracking timeline (on valid POST) OR rendered shipment list

1  if request.method == "POST" then
2      form ← ShipmentForm(request.POST)
3      if form.is_valid() then
4          BEGIN TRANSACTION (atomic)
5              shipment ← form.save()
6          COMMIT TRANSACTION
7          add success flash message with shipment.tracking_code
8          return REDIRECT("/track/" + shipment.tracking_code + "/")
9  else
10     form ← empty ShipmentForm()
11 shipments ← Shipment.SELECT_RELATED(origin_hub, dest_hub, rider)
12 if q is non-empty then
13     filter shipments where tracking_code, sender_name, or receiver_name LIKE %q%
14 if status is non-empty then
15     filter shipments where shipments.status == status
16 if hub is numeric ID then
17     filter shipments where origin_hub_id == hub OR dest_hub_id == hub
18 return RENDER("logistics/shipment_list.html", shipments, form, hubs, statuses)
```

### Algorithm 2: Chronological Tracking Timeline Retrieval

```text
Input:  tracking_code (string URL parameter)
Output: Rendered tracking timeline page OR HTTP 404

1  shipment ← GET Shipment with origin_hub, dest_hub, rider WHERE tracking_code == input
2  if shipment does not exist then
3      return HTTP 404 Not Found
4  events ← shipment.events.SELECT_RELATED(hub).ORDER_BY(created_at ASC, id ASC)
5  return RENDER("logistics/tracking_timeline.html", shipment, events)
```

---

# Chapter 3

# Performance Evaluation

## 3.1 Simulation Environment / Simulation Procedure

### 3.1.1 Development & Deployment Environment

| Component | Specification |
| :--- | :--- |
| **Operating System** | Linux (target re-run OS: Kubuntu KDE Plasma) |
| **Python Environment** | Python 3.14.10 inside isolated `.venv/` |
| **Framework** | Django 6.1.4 (`pip install -r requirements.txt`) |
| **Database Engine** | SQLite 3 (`db.sqlite3`, tracked in Git) |
| **Database GUI Tool** | DB Browser for SQLite (`sqlitebrowser`) |
| **Web Server** | Django Development Server (`127.0.0.1:8000`) |

### 3.1.2 Setup, Migration, and Inspection Procedure

To clone and run the exact project (including existing data in `db.sqlite3`) on a Kubuntu KDE Plasma machine:

```bash
# 1. Install system prerequisites
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip sqlite3 sqlitebrowser

# 2. Clone repository and enter project directory
git clone <YOUR_GITHUB_REPO_URL>
cd courier_hub

# 3. Create virtual environment and install dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 4. Run development server (data in db.sqlite3 is already included)
python manage.py runserver

# 5. Inspect database tables directly via DB Browser for SQLite
sqlitebrowser db.sqlite3
```

## 3.2 Results Analysis/Testing

### 3.2.1 Database Verification & Record Summary

Using Django’s ORM checks, `manage.py check`, and direct `sqlite_master` inspection, the database schema and seeded sample data were verified:

- **`python manage.py check`:** `System check identified no issues (0 silenced).`
- **SQLite Tables (`logistics_*`):** Exactly 4 tables confirmed (`logistics_hub`, `logistics_rider`, `logistics_shipment`, `logistics_trackingevent`).
- **Active SQLite Triggers:** `[]` (all triggers cleanly removed so the user can author custom triggers manually).

| Table Name | Total Records | Purpose in Demo Dataset |
| :--- | :---: | :--- |
| `logistics_hub` | **7** | Regional courier hubs (Dhaka Central Hub, Uttara Hub, Chattogram Port Hub, Sylhet City Hub, Rajshahi Main Hub, plus initial user-entered hubs) |
| `logistics_rider` | **7** | Delivery riders with unique phone numbers mapped to hubs |
| `logistics_shipment` | **10** | Parcels spanning `Created`, `In Transit`, and `Delivered` statuses |
| `logistics_trackingevent` | **25** | Ordered timeline events linked to shipments and hubs |

### 3.2.2 Functional View & Filter Testing

All core routes and behaviors were validated end-to-end:

| Test Case | Endpoint / Action | Expected Result | Status |
| :--- | :--- | :--- | :---: |
| Load shipment list & form | `GET /` | HTTP 200; renders booking form, filter controls, and shipment table | Passed |
| Filter by query, status, & hub | `GET /?q=Alice&status=Created&hub=<id>` | Returns only matching shipment rows | Passed |
| Atomic shipment booking | `POST /` (valid `ShipmentForm`) | HTTP 302 redirect to `/track/<tracking_code>/`; persists row atomically | Passed |
| View tracking timeline | `GET /track/<tracking_code>/` | HTTP 200; displays shipment metadata and chronologically ordered `TrackingEvent` rows | Passed |
| Admin interface check | `GET /admin/` | All 4 models registered with `list_display`, `list_filter`, and `search_fields` | Passed |
| Trigger removal verification | `SELECT name FROM sqlite_master WHERE type='trigger'` | Returns empty list `[]` | Passed |

*Note: Place screenshots of your live browser pages (`/` Shipment List, `/track/TRK-1001/` Tracking Timeline, `/admin/` Django Admin, and DB Browser for SQLite `Browse Data` tab) here when submitting the final printed/PDF report.*

### 3.2.3 Shipment Status Distribution Analysis

Aggregating the 10 shipments currently stored in `db.sqlite3` by status yields:

| Status | Shipment Count | Total Delivery Fee (BDT) | Total COD Amount (BDT) |
| :--- | :---: | :---: | :---: |
| `Created` | 4 | 643.00 | 4,603.00 |
| `In Transit` | 3 | 430.00 | 7,850.00 |
| `Delivered` | 3 | 292.00 | 2,980.00 |
| **Total** | **10** | **1,365.00** | **15,433.00** |

```mermaid
xychart-beta
    title "Current Shipments in db.sqlite3 by Status"
    x-axis ["Created", "In Transit", "Delivered"]
    y-axis "Number of Shipments" 0 --> 5
    bar [4, 3, 3]
```

*Figure 3.1: Bar chart showing the distribution of the 10 shipments currently stored in `db.sqlite3` across the three lifecycle statuses.*

The chart and summary table show a balanced distribution across all lifecycle stages (`Created`: 4, `In Transit`: 3, `Delivered`: 3), making the dataset well-suited for demonstrating search filters, hub-level counts, and COD totals.

## 3.3 Results Overall Discussion

The implemented system satisfies all functional and structural goals while remaining compact enough to read and modify in minutes. Using `select_related()` on list and detail queries keeps SQL execution minimal, while wrapping booking writes in `transaction.atomic()` preserves database consistency. Tracking `db.sqlite3` inside Git (while ignoring `.venv/`, `__pycache__/`, and SQLite journal/WAL files) ensures reproducible demonstrations across machines with zero external database setup.

### 3.3.1 Complex Engineering Problem Discussion

Addressing the P1–P7 attributes summarized in **Table 1.1**, the project demonstrates how a small academic system still requires deliberate engineering trade-offs. Selecting SQLite over a client-server RDBMS (MySQL/PostgreSQL) reduces operational complexity and enables direct table inspection in DB Browser for SQLite, while Django’s ORM and migration engine preserve schema discipline and referential safety (`PROTECT` prevents accidental deletion of hubs with active shipments or riders, while `CASCADE` ensures tracking events do not become orphaned if a shipment is deleted).

---

# Chapter 4

# Conclusion

## 4.1 Discussion

In this project, a clean, small-scale **Courier & Logistics Hub Management System** was designed and implemented using **Django 6.1.4** and **SQLite (`db.sqlite3`)**. The database consists of exactly four normalized, Django-managed tables (`Hub`, `Rider`, `Shipment`, and `TrackingEvent`) supporting atomic shipment booking, multi-criteria filtering and search, chronological parcel tracking timelines, and full administrative management. The live database contains 7 hubs, 7 riders, 10 shipments, and 25 tracking events, verified through both Django system checks and direct `sqlite_master` queries, and is packaged with `.gitignore` and `requirements.txt` for effortless cross-platform deployment via GitHub.

## 4.2 Limitations

- **Single-Writer Concurrency:** SQLite is ideal for small-scale demos and local deployment, but high-concurrency multi-user production environments require a client-server RDBMS such as PostgreSQL.
- **Manual Tracking Updates:** Because pre-built database triggers were removed per user preference, inserting a new `Shipment` does not currently auto-generate an initial `TrackingEvent` until a custom SQLite trigger is added.
- **No Built-in Authentication on Public Views:** While `/admin/` is protected by Django authentication, the `/` booking and listing page is publicly accessible for easy demonstration.
- **Minimal UI Styling:** Templates intentionally use lightweight inline CSS without JavaScript frameworks, pagination, or interactive charts.

## 4.3 Scope of Future Work

- **Custom SQLite Triggers:** Add `AFTER INSERT` and `AFTER UPDATE` triggers directly in `db.sqlite3` (or via Django `RunSQL` migrations) to automatically log initial bookings, rider assignments, and status transitions into `logistics_trackingevent`.
- **Role-Based Access Control (RBAC):** Introduce separate login portals for hub managers, dispatch operators, and delivery riders.
- **REST API & Mobile App Integration:** Expose endpoints with Django REST Framework (DRF) so riders can update delivery status from a mobile app.
- **PDF Labels & COD Reporting:** Generate printable shipping labels/receipts and automated daily hub-wise Cash-on-Delivery (COD) settlement summaries.
- **Production Database Migration:** Migrate from SQLite to PostgreSQL if scaling beyond local or small-team usage.

---

# References

[1] Django Software Foundation. *Django 6.1 Documentation*. Available at: https://docs.djangoproject.com/en/6.1/ (Accessed: December 2026).

[2] Abraham Silberschatz, Henry F. Korth, and S. Sudarshan. *Database System Concepts*, 7th Edition. McGraw-Hill Education, 2019.

[3] SQLite Consortium. *SQLite Documentation: Appropriate Uses for SQLite & Triggers*. Available at: https://www.sqlite.org/docs.html (Accessed: December 2026).

[4] Python Software Foundation. *Python 3.14 Documentation — `sqlite3` DB-API 2.0 Interface*. Available at: https://docs.python.org/3/library/sqlite3.html (Accessed: December 2026).

[5] DB Browser for SQLite Project. *DB Browser for SQLite (sqlitebrowser)*. Available at: https://sqlitebrowser.org/ (Accessed: December 2026).
