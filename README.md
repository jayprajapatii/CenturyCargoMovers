# Century Cargo Movers – Transport and Shipment Management System

A web-based Transport and Shipment Management System developed using Python and Django. The platform is designed to manage transportation requests, customer information, quotations, bookings, shipment details, and delivery tracking.

The project is developed as part of the BrainyBeam Info-Tech internship assignment.

---

## 1. Project Overview

**Project Name:** Century Cargo Movers – Transport and Shipment Management System

**Technology:** Python with Django

**Frontend:** HTML5, CSS3, JavaScript, Bootstrap

**Backend:** Python 3.x, Django Framework

**Database:** SQLite

**Development Environment:** Visual Studio Code

**Version Control:** Git and GitHub

### Project Description

Century Cargo Movers is a web-based transport management platform developed using Python Django.

The system allows customers to submit transportation requests by providing pickup locations, delivery addresses, cargo descriptions, weight, and other required information.

Transport staff can manage transportation requests, quotations, bookings, shipment information, and delivery updates.

Administrators can manage customers, staff members, transport requests, quotations, bookings, and shipment activities.

The main objective is to provide an organized platform for managing transportation services and monitoring shipment progress.

---

## 2. Project Objectives

- Develop a responsive and user-friendly transport management website.
- Provide information about company transportation services.
- Allow visitors to submit transportation and quotation requests.
- Manage customer and staff information.
- Organize transportation requests and quotation records.
- Manage bookings and shipment activities.
- Provide shipment progress and delivery information.
- Maintain organized records using a database.
- Implement secure authentication and role-based access as the project progresses.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| Django | Backend web framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| JavaScript | Frontend interactions |
| Bootstrap 5 | Responsive user interface |
| SQLite | Development database |
| Django ORM | Database operations |
| Django Admin | Administrative management |
| Git | Version control |
| GitHub | Source code repository |

---

# 4. Project Modules

The project is divided into the following Django applications.

### 1. Core

Responsible for public website pages and common website functionality.

- Home page
- About Us
- Transport Services
- Service Areas
- Contact Us
- Common website layout

### 2. Accounts

Responsible for user authentication and account management.

- User registration
- User login
- User logout
- Authentication management

### 3. Customers

Responsible for customer-related information.

- Customer records
- Customer profile management
- Customer information

### 4. Transport Requests

Responsible for transportation requests.

- Submit transport requests
- Pickup details
- Delivery details
- Cargo information
- Request management

### 5. Quotations

Responsible for quotation management.

- View quotation requests
- Manage quotation information
- Update quotation status
- Quotation records

### 6. Bookings

Responsible for transportation booking management.

- Manage bookings
- Booking information
- Booking status

### 7. Shipments

Responsible for shipment management.

- Shipment information
- Shipment tracking
- Delivery status
- Shipment progress updates

### 8. Administration

Responsible for administrative functionality.

- Manage customers
- Manage staff
- Manage transportation activities
- Manage system records

---

# 5. Week 1 – Project Initialization and Django Setup

**Task:** Project Setup, Testing and GitHub Configuration

### Objective

To initialize the Century Cargo Movers Django project, create the required applications, configure the development environment, establish database connectivity, and prepare the common project structure.

### 5.1 Django Project Creation

Created the Django project:

`CenturyCargoMovers`

Configured the main project settings and URL routing.

### 5.2 Django Application Creation

Created the following eight Django applications:

1. core
2. accounts
3. customers
4. transport_requests
5. quotations
6. bookings
7. shipments
8. administration

Registered the required applications in the Django `INSTALLED_APPS` configuration.

### 5.3 Folder Structure Preparation

Prepared the following directories:

- `templates/` – HTML templates.
- `static/` – CSS, JavaScript and images.
- `media/` – Uploaded media files.
- `config/` – Main Django project configuration.

### 5.4 Django Settings Configuration

Configured:

- Installed applications.
- Template directories.
- Static file settings.
- Media file settings.
- SQLite database.
- Main URL configuration.
- Django template context processors.

### 5.5 Database Configuration

Configured SQLite as the development database.

Database migration operations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Verified database connectivity and migration status.

### 5.6 Common Base Template

Prepared a reusable base template:

`templates/base.html`

Configured common website elements:

- HTML document structure.
- Navigation integration.
- Footer integration.
- CSS integration.
- JavaScript integration.
- Reusable content blocks.

### 5.7 Week 1 Testing

Performed development and configuration checks:

```bash
python manage.py check
python manage.py showmigrations
python manage.py makemigrations --check
python manage.py test
```

Verified application registration, database configuration, project structure, URL routing, and template configuration.

### 5.8 Week 1 GitHub Submission

Prepared the project for version control and GitHub submission.

Example commit message:

`Fix Week 1 Django project setup and configuration`

**Week 1 Deliverables:**

- Django project initialized.
- Eight required applications created.
- Application registration configured.
- Templates, static and media directories prepared.
- SQLite database configured.
- Database migrations verified.
- URL routing configured.
- Common base template prepared.
- Project configuration tested.
- Updated source code pushed to GitHub.

---

# 6. Week 2 – Public Website and Transport Service Information

**Task:** Public Website Development, Testing and GitHub Submission

### Objective

To develop a responsive public-facing website that provides company information, transportation services, service areas, contact information, and quotation request functionality.

### 6.1 Public Website Layout

Developed a common website layout using Django template inheritance.

Website components:

- Company header.
- Navigation menu.
- Main content section.
- Footer.
- Responsive layout.
- Common CSS and JavaScript.

### 6.2 Home Page

Developed the home page to introduce the transportation company.

Features:

- Company introduction.
- Hero section.
- Transportation service highlights.
- Service information.
- Request a Quote button.
- Navigation to other website pages.

### 6.3 About Us Page

Created an About Us page containing:

- Company introduction.
- Company overview.
- Mission statement.
- Vision statement.
- Transportation-related information.

### 6.4 Transport Services Page

Created a dedicated page to display transportation services.

Sample services may include:

- Full Truck Load Transportation.
- Part Truck Load Transportation.
- Cargo Transportation.
- Commercial Goods Transportation.
- Local Transportation.
- Long-Distance Transportation.

The displayed services are demonstration content and will be updated after receiving official company information.

### 6.5 Service Areas Page

Created a Service Areas page to display sample transportation coverage locations.

Sample locations are used for demonstration purposes only.

Actual pickup and delivery coverage will be updated after confirmation from the company mentor.

### 6.6 Contact Us Page

Created a Contact Us page with a customer enquiry form.

Form fields:

- Full Name.
- Email Address.
- Phone Number.
- Subject.
- Message.

Implemented form validation and database storage for submitted enquiries.

### 6.7 Request a Quote Page

Created a transportation quotation request form.

Form information:

- Customer Name.
- Email Address.
- Phone Number.
- Pickup Address.
- Delivery Address.
- Cargo Description.
- Cargo Weight.
- Pickup Date.

Implemented server-side form validation and database storage for quotation requests.

### 6.8 Django Admin Integration

Configured administrative management for submitted enquiries and quotation requests.

Administrative features include:

- View submitted enquiries.
- Search enquiry records.
- Filter enquiry records.
- Update enquiry resolution status.
- View quotation requests.
- Search quotation records.
- Filter quotation requests.
- Update quotation request status.

### 6.9 Responsive Website Design

Used Bootstrap and custom CSS to support different screen sizes.

Tested layouts for:

- Desktop computers.
- Tablets.
- Mobile devices.

### 6.10 Week 2 Testing

Performed manual and automated testing of the implemented public website.

Testing includes:

- Home page loading.
- About page loading.
- Transport services display.
- Service areas display.
- Contact form submission.
- Quotation request submission.
- Invalid form input validation.
- Navigation and URL routing.
- Database record storage.
- Responsive layout verification.

### 6.11 Week 2 GitHub Submission

Prepared the latest Week 2 source code for GitHub.

Example commit message:

`Complete Week 2 public website and transport service pages`

**Week 2 Deliverables:**

- Responsive public website.
- Home page.
- About Us page.
- Transport Services page.
- Service Areas page.
- Contact Us page.
- Contact enquiry functionality.
- Request a Quote functionality.
- Django Admin integration.
- Form validation.
- Responsive design.
- Testing and bug fixing.
- Updated GitHub repository.

---

# 7. Project Directory Structure

```text
CenturyCargoMovers/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── customers/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── transport_requests/
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
│
├── quotations/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── bookings/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── shipments/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── administration/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── templates/
│   ├── base.html
│   ├── includes/
│   │   ├── navbar.html
│   │   └── footer.html
│   └── core/
│       ├── home.html
│       ├── about.html
│       ├── services.html
│       ├── service_areas.html
│       ├── contact.html
│       └── request_quote.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
└── media/
```

*Note: This is the planned reference structure. Keep only files and directories that actually exist in the implementation.*

---

# 8. Installation and Setup Instructions

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd CenturyCargoMovers
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the instructions to create the administrator account.

### Step 8: Run the Development Server

```bash
python manage.py runserver
```

### Step 9: Open the Website

Public Website:

`http://127.0.0.1:8000/`

Django Administration:

`http://127.0.0.1:8000/admin/`

---

# 9. Testing Commands

Use the following commands to verify the project.

### Check Django Configuration

```bash
python manage.py check
```

### Check Migration Status

```bash
python manage.py showmigrations
```

### Check for Model Changes

```bash
python manage.py makemigrations --check
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run Automated Tests

```bash
python manage.py test
```

### Start Development Server

```bash
python manage.py runserver
```

---

# 10. GitHub Version Control

Git and GitHub are used to maintain the project's source code and track development progress.

### Check Repository Status

```bash
git status
```

### Add Updated Files

```bash
git add .
```

### Commit Week 1 Changes

```bash
git commit -m "Fix Week 1 Django project setup and configuration"
```

### Commit Week 2 Changes

```bash
git commit -m "Complete Week 2 public website and transport service pages"
```

Use the appropriate commit command when the respective changes are ready. Do not create an empty or duplicate commit.

### Push Changes to GitHub

```bash
git push origin main
```

Replace `main` with the actual working branch when necessary.

### Repository Link

GitHub Repository:

`https://github.com/jayprajapatii/CenturyCargoMovers`



# 11. Sample Website Content

The project currently uses dummy information for development and demonstration.

Sample company details:

| Field | Sample Information |

| Company Name | Century Cargo Movers |
| Company Type | Transport and Logistics |
| Phone | Dummy Contact Number |
| Email | Dummy Email Address |
| Address | Dummy Office Address |
| Service Areas | Sample Locations |
| Website Content | Demonstration Content |

**Important:** All dummy company information will be replaced with official company information after confirmation from the company mentor.



# 12. Future Development Scope

The following functionalities can be implemented in upcoming development phases:

- Customer registration and login.
- Customer dashboard.
- Staff dashboard.
- Role-based access control.
- Customer profile management.
- Transportation request management.
- Quotation generation and approval.
- Booking management.
- Shipment management.
- Shipment tracking.
- Delivery status updates.
- Administrative dashboard.
- Reports and analytics.
- Improved notifications and communication.



# 13. Project Development Progress

| Week | Development Task | Status |

| Week 1 | Django Project Initialization and Setup | Submitted for review / improvements |
| Week 1 | Configuration verification and bug fixing | In progress until verified |
| Week 1 | GitHub source code update | To be verified |
| Week 2 | Public Website Development | Development task |
| Week 2 | Transport Services Information | Development task |
| Week 2 | Contact and Quote Request Forms | Development task |
| Week 2 | Testing and Bug Fixing | To be completed |
| Week 2 | GitHub Submission | To be completed |



# 14. Conclusion

Century Cargo Movers is being developed as a transport and shipment management platform using Python Django.

During Week 1, the focus is on initializing the Django project, preparing the required applications, configuring the database, setting up templates and static files, and establishing a reusable project structure.

During Week 2, the focus is on developing the public website, providing transportation service information, creating contact and quotation request forms, and improving the responsive user experience.

The project will continue to be enhanced with customer management, transport operations, quotations, bookings, shipment tracking, and administrative functionality in subsequent development phases.


