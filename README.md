# Subscription Tracker API

A backend subscription management application built with **Python and FastAPI**. This project helps users track their recurring subscriptions, organize them by category, and manage subscription-related information through a RESTful API.

This project is being developed as a portfolio project to demonstrate backend development skills, database design, API development, authentication, and deployment practices using modern Python technologies.

---

##  Project Overview

Many people subscribe to multiple digital services such as streaming platforms, software tools, cloud services, and memberships. This application provides a centralized platform where users can manage and monitor their recurring subscriptions.

The goal of this project is to build a production-style backend application while practicing:



# Tech Stack

## Backend

* Python 3
* FastAPI
* Uvicorn
* SQLAlchemy ORM
* Alembic (Database migrations)
* Pydantic / Pydantic Settings

## Database

* PostgreSQL

## Security

* Passlib
* bcrypt password hashing

## Development Tools

* Git & GitHub
* VS Code
* pgAdmin
* Virtual Environment


---

# Installation and Setup

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/subscription-tracker.git

cd subscription-tracker
```

---

## 2. Create Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/subscription_tracker

SECRET_KEY=your_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Important:**

Use `.env.example` as a template.

---

# Database Setup

Create a PostgreSQL database:

```text
subscription_tracker
```

Run database migrations:

```bash
alembic upgrade head
```

---

# Running the Application

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

---

# API Documentation

FastAPI automatically provides interactive documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

#  Current Features

* FastAPI project setup
* PostgreSQL database connection
* SQLAlchemy ORM integration
* Alembic migrations
* Environment variable configuration
* User database model
* Category database model
* Subscription database model
* Database relationships
* User registration API
* Password hashing with bcrypt

---

#  Future Features

* JWT authentication
* User login
* Protected API routes
* Subscription CRUD operations
* Category management
* Subscription renewal reminders
* Email notifications
* Subscription analytics dashboard
* Docker containerization
* Automated testing
* CI/CD pipeline
* Cloud deployment


# Architecture

The application follows a layered backend architecture:

```text
Client

   ↓

FastAPI Router

   ↓

Service Layer

   ↓

SQLAlchemy ORM Models

   ↓

PostgreSQL Database
```



# Author

Oke Ogefere

Backend Developer | Python | FastAPI | Data Applications



