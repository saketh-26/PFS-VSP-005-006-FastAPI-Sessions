# Codegnan — PFS-VSP-005 & PFS-VSP-006

## 🚀 Full Stack Development with FastAPI

Welcome to the FastAPI learning hub at Codegnan IT Solutions, Visakhapatnam.

This learning journey takes you from understanding modern backend architecture and building your first REST API to developing secure, database-driven full stack applications using Python, FastAPI, MySQL and React.

Use this repository to access classroom materials, revise concepts, practise API development and build real-world projects independently.

Our goal is simple: understand the concept, implement the logic, test the functionality and build applications that solve real-world problems.

**Learn the concept. Build the API. Test the functionality. Develop real-world applications.**

## 👨‍🏫 Your Trainer

**Saketh Kallepu**

Co-Founder | Codegnan IT Solutions

A Master in Computational Intelligence from K.L. University, certified as an Azure AI Engineer and a Microsoft Certified Trainer, and formerly a Data Science Consultant for the Andhra Pradesh State Skill Development Corporation (APSSDC).

With 9 years of teaching expertise in Machine Learning, Data Analytics and Natural Language Processing, he believes in combining conceptual understanding with practical implementation and industry-oriented learning.

**Certifications:**

- Microsoft Certified: Azure AI Fundamentals (AI-900)
- Microsoft Certified: JavaScript Developer
- Microsoft Certified: MySQL
- HPE Certifications — Machine Learning and Python

📫 saketh@codegnan.com

## 🎥 Daily Class Recordings

🔗 [Access FastAPI Class Recordings](https://tinyurl.com/fastapisessions)

Revisit the recordings regularly, implement the examples yourself and use them to clarify doubts alongside classroom materials.

## 📚 FastAPI Learning Roadmap

- Full stack development and client-server architecture
- Frontend, backend and database responsibilities
- APIs, REST architecture, HTTP methods, status codes and JSON
- FastAPI architecture, Uvicorn, Starlette, ASGI and WSGI
- Virtual environments, installation and first FastAPI application
- Routing, path parameters, query parameters and request bodies
- Python type hints, Pydantic models and data validation
- Response models, CRUD operations and exception handling
- Swagger UI, OpenAPI, ReDoc and Postman
- Synchronous and asynchronous programming, `async` and `await`
- Modular application structure, APIRouter and dependency injection
- MySQL integration, SQLAlchemy ORM and database sessions
- Database relationships, migrations, transactions and data integrity
- Searching, filtering, sorting and pagination
- User registration, password hashing and login
- JWT authentication, protected endpoints and role-based authorization
- Email verification, environment variables and application security
- File uploads, image handling and background tasks
- Real-world business logic and third-party API integration
- React components, forms, state management and API integration
- CORS, authentication integration and protected frontend routes
- API testing, Pytest, debugging and logging
- Git, GitHub, project documentation, Docker and deployment fundamentals

## 🛒 Classroom Project — E-Commerce Order Management System

A complete full stack application developed progressively during classroom sessions. Students will learn how individual backend concepts come together to implement an end-to-end business workflow.

**Customer features:** Registration and login, product catalogue, search and filtering, product details, shopping cart, checkout, order placement, order history and order tracking.

**Admin features:** Product and category management, image uploads, inventory management, customer management, order processing and sales overview.

**Core business logic:** Validate stock availability, calculate order totals on the server, maintain inventory consistency and manage order status transitions.

## 🎓 Independent Student Project — Online Course Management Platform

Students will independently apply the same technical concepts to a different business scenario alongside the classroom project.

**Student features:** Registration and login, course catalogue, search and filtering, course details, course selection, enrollment, enrollment history and learning progress tracking.

**Admin features:** Course and category management, instructor management, student management, enrollment management, course capacity and reporting.

| Classroom project | Independent student project |
|---|---|
| Customer registration | Student registration |
| Product catalogue | Course catalogue |
| Product categories | Course categories |
| Inventory management | Course capacity management |
| Shopping cart | Course selection |
| Order placement | Course enrollment |
| Order history | Enrollment history |
| Admin dashboard | Course administration |

Both projects should include a working backend, persistent database, authentication, frontend integration, validations, testing and clear documentation.

## 🧰 Technology Stack & Suggested Tools

| Technology / Tool | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend and REST API development |
| Uvicorn | ASGI application server |
| Pydantic | Data validation and serialization |
| MySQL | Relational database |
| SQLAlchemy / Alembic | ORM and database migrations |
| JWT | Token-based authentication |
| React | Frontend development |
| Swagger UI / Postman | API testing and debugging |
| Pytest | Automated testing |
| VS Code / MySQL Workbench | Development and database management |
| Git / GitHub | Version control and project portfolio |
| Docker | Containerization fundamentals |

## ⚙️ Getting Started

Install Python 3.10 or later, Git and VS Code. MySQL Server, MySQL Workbench, Postman and Node.js/npm will be useful as the project progresses.

### Clone the repository

Copy the repository URL from the GitHub **Code** menu, then run:

```bash
git clone <repository-url>
cd <repository-folder>
```

### Create and activate a virtual environment

```bash
python -m venv venv
```

On macOS/Linux, use `python3` if `python` is unavailable.

**Windows (Command Prompt)**

```bat
venv\Scripts\activate
```

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### Install project requirements

From the folder containing `requirements.txt`, run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The requirements file contains the Python dependencies needed for the project. You do not need to install each package individually.

If you are creating a new FastAPI application and do not yet have a requirements file:

```bash
python -m pip install "fastapi[standard]"
```

To generate or update the requirements file from your activated project environment:

```bash
python -m pip freeze > requirements.txt
```

Commit `requirements.txt` to GitHub, not the virtual environment.

### Run a FastAPI application

For a file named `main.py` containing a FastAPI instance named `app`:

```bash
python -m uvicorn main:app --reload
```

Replace `main` with the actual Python filename (without `.py`) when running classroom examples.

To use a different port:

```bash
python -m uvicorn main:app --reload --port 8002
```

| URL (default port) | Purpose |
|---|---|
| http://127.0.0.1:8000/ | Home endpoint, if defined |
| http://127.0.0.1:8000/docs | Swagger UI |
| http://127.0.0.1:8000/redoc | Alternative API documentation |
| http://127.0.0.1:8000/openapi.json | OpenAPI specification |

To test an endpoint in Swagger UI, expand it, select **Try it out**, enter any required input, click **Execute** and examine the response body and status code.

For database-driven applications, configure the required environment variables using the project's `.env.example` (if provided) before running the server. Never commit real credentials.

## 🔐 Recommended `.gitignore`

```gitignore
# Virtual environments
venv/
.venv/
env/

# Secrets and configuration
.env
.env.*
!.env.example

# Python cache
__pycache__/
*.pyc
.pytest_cache/

# IDE and OS files
.vscode/
.idea/
.DS_Store

# Logs
*.log

# Frontend dependencies and build output
node_modules/
dist/
build/
```

If you use a different virtual environment name, add that folder to `.gitignore` as well. Do not upload passwords, API keys, database credentials or secret tokens.

## ✅ Learning Expectations

- Attend classroom and practice sessions consistently.
- Revise class recordings and maintain notes on concepts, execution flow and common mistakes.
- Write, run and understand every example independently.
- Test APIs with valid inputs, invalid inputs and edge cases before frontend integration.
- Understand the purpose of each endpoint, database model and business rule.
- Maintain clean, modular code with appropriate validation and error handling.
- Work on the independent project alongside the classroom project.
- Update GitHub regularly with meaningful commits and clear documentation.
- Use AI tools to understand concepts and debug errors, not to replace independent learning.
- Apply project review and mock interview feedback to improve your implementation.

## 🎯 By the End of the Module

You should be able to:

- Explain modern full stack architecture and the request-response lifecycle.
- Design, implement, validate and test REST APIs independently.
- Explain synchronous and asynchronous execution and choose appropriate endpoints.
- Develop database-driven applications with MySQL and SQLAlchemy.
- Implement secure authentication and role-based authorization.
- Translate business requirements into working application features.
- Integrate React frontend applications with FastAPI backends.
- Debug, document, test and deploy full stack applications.
- Present your projects confidently and explain technical decisions in interviews.

## ⭐ A Note to Students

Learning FastAPI is not just about creating endpoints. It is about understanding how applications communicate, process information and solve real-world problems.

Start with a small working solution, understand every line and improve your application one feature at a time. Your GitHub repository should reflect your learning, consistency and ability to build applications independently.

**Learn. Practise. Build. Debug. Deploy.**

Happy coding! 🚀
