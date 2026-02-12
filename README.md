# 🍽️ Meta Backend Capstone – Restaurant API

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Django](https://img.shields.io/badge/Django-4.x-green?logo=django)
![Django REST Framework](https://img.shields.io/badge/DRF-API-red)
![Pipenv](https://img.shields.io/badge/Environment-Pipenv-blueviolet)
![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

A Django REST Framework (DRF) backend application for managing a restaurant system.
Developed as part of the **Meta Backend Developer Capstone Final Assessment**.

---

## 🚀 Features

* 🔐 Token-based Authentication (Djoser + DRF)
* 👤 User Registration & Login
* 🍔 Menu Management API
* 📅 Booking Management API
* 🌐 Restaurant HTML Pages
* 🧪 Automated Unit Tests
* 📦 Managed using Pipenv

---

## 🛠️ Tech Stack

* Python 3
* Django 4.x
* Django REST Framework
* Djoser
* SQLite
* Pipenv

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2️⃣ Install Pipenv (If Needed)

```bash
pip install pipenv
```

### 3️⃣ Install Dependencies

```bash
pipenv install
```

### 4️⃣ Activate Virtual Environment

```bash
pipenv shell
```

### 5️⃣ Apply Migrations

```bash
python manage.py migrate
```

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 7️⃣ Run Server

```bash
python manage.py runserver
```

Server runs at:

```
http://127.0.0.1:8000/
```

---

## 🔐 Authentication & User Endpoints

### Register User

**POST** `/auth/users/`

| Field    | Type   | Required | Description    |
| -------- | ------ | -------- | -------------- |
| username | string | Yes      | Username       |
| password | string | Yes      | Password       |
| email    | string | No       | Optional email |

**Request Example:**

```json
{
  "username": "john_doe",
  "password": "securepassword",
  "email": "john@example.com"
}
```

**Response Example:**

```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com"
}
```

---

### Login & Get Token

**POST** `/auth/token/login/`

| Field    | Type   | Required | Description |
| -------- | ------ | -------- | ----------- |
| username | string | Yes      | Username    |
| password | string | Yes      | Password    |

**Request Example:**

```json
{
  "username": "john_doe",
  "password": "securepassword"
}
```

**Response Example:**

```json
{
  "auth_token": "your_token_here"
}
```

---

### Using the Token

All protected endpoints require authentication.

**Option 1 — Authorization Header**

```
Authorization: Token <your_token>
```

**Option 2 — Bearer Token (Postman/Insomnia)**

* Select **Bearer Token**
* Paste your token
* Set **Prefix** to `Token`

---

### Retrieve Users

**GET** `/auth/users/`

| Role         | Access                            |
| ------------ | --------------------------------- |
| Superuser    | Can view all users                |
| Regular User | Can only view their own user data |

**Authentication:** Required

**Response Example (Regular User):**

```json
{
  "id": 2,
  "username": "jane_doe",
  "email": "jane@example.com"
}
```

**Response Example (Superuser):**

```json
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  },
  {
    "id": 2,
    "username": "jane_doe",
    "email": "jane@example.com"
  }
]
```

---

## 🍔 Menu API

All menu endpoints require authentication.

---

### Get All Menu Items

**GET** `/api/menu/`

| Query Parameter | Type | Required | Description              |
| --------------- | ---- | -------- | ------------------------ |
| None            | -    | No       | Retrieves all menu items |

**Response Example:**

```json
[
  {
    "id": 1,
    "title": "Pizza",
    "price": 15.99,
    "inventory": 20
  },
  {
    "id": 2,
    "title": "Pasta",
    "price": 12.50,
    "inventory": 15
  }
]
```

---

### Add Menu Item

**POST** `/api/menu/`

| Field     | Type    | Required | Description               |
| --------- | ------- | -------- | ------------------------- |
| title     | string  | Yes      | Name of the menu item     |
| price     | number  | Yes      | Price of the menu item    |
| inventory | integer | Yes      | Number of items available |

**Request Example:**

```json
{
  "title": "Pizza",
  "price": 15.99,
  "inventory": 20
}
```

**Response Example:**

```json
{
  "id": 3,
  "title": "Pizza",
  "price": 15.99,
  "inventory": 20
}
```

---

### Single Menu Item

**GET /api/menu-item/<id>/**
Retrieve a menu item by ID.

**PUT /api/menu-item/<id>/**
Update item fields.

| Field     | Type    | Required | Description                |
| --------- | ------- | -------- | -------------------------- |
| title     | string  | No       | Update the menu item title |
| price     | number  | No       | Update the price           |
| inventory | integer | No       | Update the inventory       |

**Request Example (PUT):**

```json
{
  "price": 18.99,
  "inventory": 10
}
```

**Response Example:**

```json
{
  "id": 1,
  "title": "Pizza",
  "price": 18.99,
  "inventory": 10
}
```

---

## 📅 Booking API

All booking endpoints require authentication.

---

### Get Bookings (Date-Based)

**GET** `/api/bookings/`

| Query Parameter | Type   | Required | Description                          |
| --------------- | ------ | -------- | ------------------------------------ |
| date            | string | No       | Filter bookings by date (YYYY-MM-DD) |

**Behavior:**

* If `date` is omitted → returns bookings for **today’s date**
* If `date` is provided → returns bookings for that **specific date**

**Response Example:**

```json
[
  {
    "id": 1,
    "name": "John Doe",
    "no_of_guests": 4,
    "booking_date": "2026-02-15"
  },
  {
    "id": 2,
    "name": "Jane Smith",
    "no_of_guests": 2,
    "booking_date": "2026-02-15"
  }
]
```

---

### Create Booking

**POST** `/api/bookings/`

| Field        | Type    | Required | Description                  |
| ------------ | ------- | -------- | ---------------------------- |
| name         | string  | Yes      | Customer name                |
| no_of_guests | integer | Yes      | Number of guests             |
| booking_date | string  | Yes      | Date of booking (YYYY-MM-DD) |

**Request Example:**

```json
{
  "name": "John Doe",
  "no_of_guests": 4,
  "booking_date": "2026-02-15"
}
```

**Response Example:**

```json
{
  "id": 3,
  "name": "John Doe",
  "no_of_guests": 4,
  "booking_date": "2026-02-15"
}
```

---

### Single Booking

**GET /api/bookings/<id>/**
Retrieve booking details by ID.

**PUT /api/bookings/<id>/**
Update booking fields.

| Field        | Type    | Required | Description                      |
| ------------ | ------- | -------- | -------------------------------- |
| name         | string  | No       | Update customer name             |
| no_of_guests | integer | No       | Update number of guests          |
| booking_date | string  | No       | Update booking date (YYYY-MM-DD) |

**Request Example (PUT):**

```json
{
  "no_of_guests": 5
}
```

**Response Example:**

```json
{
  "id": 3,
  "name": "John Doe",
  "no_of_guests": 5,
  "booking_date": "2026-02-15"
}
```

---

## 🌐 Frontend Pages

| Endpoint      | Description           |
| ------------- | --------------------- |
| `/api/`       | Displays `index.html` |
| `/api/about/` | Displays `about.html` |

---

## 🧪 Running Tests

Run automated tests:

```bash
python manage.py test
```

**Sample Output:**

```
Found 5 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
.....
----------------------------------------------------------------------
Ran 5 tests in 1.177s

OK
Destroying test database for alias 'default'...
```

✔ All tests pass successfully.

---

## 👤 Permissions

| Role               | Access                              |
| ------------------ | ----------------------------------- |
| Superuser          | Can view all users                  |
| Regular User       | Can only view their own user data   |
| Authenticated User | Can access menu & booking endpoints |

---

## 📜 License

Educational project – Meta Backend Developer Capstone.

---