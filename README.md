# Century Cargo Movers
## Transport and Shipment Management System

### Project Overview
Century Cargo Movers is a web-based transport and shipment management system developed using Python and Django.

The system aims to simplify transportation operations by providing facilities for customer transport requests, quotations, bookings, shipment management and delivery updates.

### Technology Stack
- Python 3.x
- Django Framework
- HTML5
- CSS3
- JavaScript
- Bootstrap 5
- SQLite

### Project Applications
1. Core
2. Accounts
3. Customers
4. Transport Requests
5. Quotations
6. Bookings
7. Shipments
8. Administration

### Project Structure
The project follows a modular Django architecture with separate applications for different business functionalities.

### Installation Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Apply database migrations:

   `python manage.py migrate`

5. Create an administrator:

   `python manage.py createsuperuser`

6. Start the development server:

   `python manage.py runserver`

7. Open `http://127.0.0.1:8000/`.

### Database
SQLite is used as the development and testing database.

### Current Development Status
Week 1: Project initialization, Django configuration, application registration, template setup, static and media configuration, and initial testing.

### Future Development
Customer management, transport requests, quotations, bookings, shipment tracking, and administrative functionality.