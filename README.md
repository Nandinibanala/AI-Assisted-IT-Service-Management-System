# AI-Assisted IT Service Management System

An intelligent IT Service Management (ITSM) application built using Python, Flask, MySQL and Machine Learning. The system helps organizations manage IT support tickets, classify issues automatically, assign tickets to employees, track resolution progress and monitor service-level agreements (SLAs).

## 🚀 Features

### 1. User Authentication
- Secure user login and authentication.
- Role-based access control.
- Separate Admin and Employee dashboards.

### 2. Ticket Management
- Create and manage IT support tickets.
- View and track ticket status.
- Assign tickets to employees.
- Update ticket priority and status.
- Maintain ticket activity history.

### 3. AI-Based Ticket Classification
- Automatically classifies support tickets into:
  - Hardware
  - Network
  - Software
  - Access
- Uses TF-IDF for text feature extraction.
- Uses Multinomial Naive Bayes for classification.

### 4. SLA Management
- Automatically assigns resolution deadlines based on ticket priority.
- Tracks overdue tickets.
- Supports SLA monitoring.

### 5. Admin Dashboard
- View overall ticket statistics.
- Manage employees.
- Assign tickets.
- Update ticket priority and status.
- Monitor ticket history and analytics.

### 6. Employee Dashboard
- View personal and assigned tickets.
- Create new support tickets.
- Update ticket status.
- Track ticket history.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| Flask-SQLAlchemy | Database ORM |
| Flask-Login | Authentication |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Ticket classification |
| HTML, CSS, JavaScript | Frontend |
| REST API | Backend communication |

## 📂 Project Structure

```text
AI-Assisted IT Service Management System/
│
├── app/
│   └── __init__.py
│
├── database/
├── models/
│   ├── user.py
│   ├── tickets.py
│   └── ticket_history.py
│
├── routes/
│   ├── auth.py
│   ├── role_routes.py
│   └── ticket_routes.py
│
├── services/
│   ├── auth_services.py
│   └── ticket_classifier.py
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── login.html
│   ├── admin_dashboard.html
│   └── employee_dashboard.html
│
├── tests/
├── config.py
├── run.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python
- MySQL Server
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd "AI-Assisted IT Service Management System"
```

### Step 3: Create a Virtual Environment

```bash
py -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### Step 6: Configure MySQL

- Start your MySQL server.
- Create the required database.
- Configure your database connection and secret key in the `.env` file according to `config.py`.
- Do not upload database passwords or secret keys to GitHub.

### Step 7: Run the Application

```bash
py run.py
```

### Step 8: Open in Browser

```text
http://127.0.0.1:5000
```

## 🧠 Machine Learning Workflow

1. Collect sample IT support ticket descriptions.
2. Convert text into numerical features using TF-IDF.
3. Train a Multinomial Naive Bayes classifier.
4. Predict the category of newly created tickets.
5. Store the classified ticket in the database.

## 🔐 User Roles

**Admin**
- Manage employees.
- View all tickets.
- Assign tickets.
- Monitor ticket progress and analytics.

**Employee**
- Create support tickets.
- View own and assigned tickets.
- Update permitted ticket statuses.
- Track ticket history.

## 🎯 Project Objective

The main objective is to simplify IT support operations by combining automated ticket classification, centralized ticket management, role-based access and SLA tracking in one application.

## 👩‍💻 Developer

**Banala Nandini**

B.Tech – Information Technology  
JNTUH University College of Engineering Jagtial
