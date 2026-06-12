# Django News Application

## Project Overview

The Django News Application is a full-stack web application built using Django, Django REST Framework, Bootstrap, and MariaDB.

The platform provides a role-based news publishing workflow where journalists create articles, editors review and manage content, and readers consume approved news articles.

The system also includes publisher management, newsletter creation, JWT authentication, REST API endpoints, and subscription functionality.

---

## Features

### Role-Based User Management

The application supports three user roles:

#### Reader

* Register and log in
* View approved news articles
* Subscribe to publishers
* Subscribe to journalists
* View articles from subscribed publishers and journalists
* Access reader API endpoints

#### Journalist

* Create articles
* View personal articles
* Edit personal articles
* Delete personal articles
* Create newsletters
* Submit articles for editor approval
* Publish articles only to assigned publishers

#### Editor

* Create publishers
* Assign editors and journalists to publishers
* View all articles
* Approve articles
* Edit articles
* Delete articles
* Edit newsletters
* Delete newsletters
* Manage publisher assignments

---

## Technologies Used

* Python
* Django
* Django REST Framework
* JWT Authentication
* MariaDB
* Bootstrap 5
* HTML
* CSS

---

## Project Structure

```text
news_application3.1/
│
├── news_app/
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   └── news_app/
│   ├── api_views.py
│   ├── api_urls.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
│
├── news_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation Guide

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd news_application
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

#### Windows

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## MariaDB Configuration

Install MariaDB:

https://mariadb.org/download/

Login:

```bash
mysql -u root -p
```

Create the database:

```sql
CREATE DATABASE news_db;
```

---

## Configure Database Settings

Update the database configuration in:

```text
news_project/settings.py
```

Example:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "news_db",
        "USER": "root",
        "PASSWORD": "YOUR_PASSWORD",
        "HOST": "localhost",
        "PORT": "3306",
    }
}
```

---

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Create Superuser

```bash
python manage.py createsuperuser
```

---

## Run the Development Server

```bash
python manage.py runserver
```

---

## Application URLs

### Homepage

```text
http://127.0.0.1:8000/
```

### Registration

```text
http://127.0.0.1:8000/register/
```

### Login

```text
http://127.0.0.1:8000/accounts/login/
```

### Django Admin

```text
http://127.0.0.1:8000/admin/
```

---

## REST API Endpoints

### Approved Articles

```text
/api/articles/
```

### Reader Subscribed Articles

```text
/api/articles/subscribed/
```

### JWT Authentication

Obtain token:

```text
/api/token/
```

Refresh token:

```text
/api/token/refresh/
```

---

## Newsletter Functionality

Newsletters are curated collections of approved articles.

Journalists and editors can create newsletters by selecting approved articles from the system.

---

## Testing

Run all tests:

```bash
python manage.py test
```

---

## Future Improvements

* Article categories
* Search functionality
* Comment system
* User profile pages
* Email newsletter delivery
* Cloud deployment

---

## Running with Docker

Build the Docker image:

```bash
docker build -t django-news-app .

## Author

Praneet Chiba

---

## License

This project was developed for educational purposes.
