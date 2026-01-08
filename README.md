# Job Portal – Django REST Framework & Vue 3

A **full-stack Job Portal application** built with **Django REST Framework (DRF)** for the backend and **Vue.js 3 (Vite)** for the frontend.

The platform provides **role-based access control** with **Admin** and **Candidate** roles, allowing job management, applications, and authentication.

---

## 🚀 Tech Stack

### Backend
- Django
- Django REST Framework
- PostgreSQL
- Gunicorn

### Frontend
- Vue.js 3
- Vite
- Vue Router
- Axios
- Nginx (production build)

### Infrastructure
- Docker
- Docker Compose
- PostgreSQL 16

---

## ✨ Features

### 🔐 Authentication & Authorization
- User registration & login
- Role-based permissions:
  - **Admin**
  - **Candidate**

---

### 👨‍💼 Admin Capabilities
- Create jobs
- View all jobs
- Update job details
- Delete jobs

---

### 👩‍🎓 Candidate Capabilities
- View job listings
- View job details
- Apply for jobs
- View applied jobs

---

## 📂 Project Structure

```text
.
├── backend/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── requirements.txt
│   ├── manage.py
│   └── <django_project>/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── src/
├── docker-compose.yml
├── .env
└── README.md
```

---

## ⚙️ Environment Variables

Create a `.env` file at the project root:

```env
DEBUG=False
SECRET_KEY=change-me
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=jobportal
DB_USER=jobportal
DB_PASSWORD=jobportal
DB_HOST=db
DB_PORT=5432
```

---

## 🐳 Deployment (Docker Compose)

### Build and start the project

```bash
docker compose up --build
```

Services:
- Backend API → http://localhost:8000
- Frontend App → http://localhost:8080

---

### Create a Django superuser

```bash
docker compose exec backend python manage.py createsuperuser
```

Admin panel:
```
http://localhost:8000/admin/
```

---

## 📘 API Documentation

If Swagger/OpenAPI is enabled:
```
http://localhost:8000/api/docs/
```

---

## 📷 Screenshots

Click any image to open the full-size screenshot.

### Admin views

[![Admin - Create Job](screenshots/admin-create-job.png)](screenshots/admin-create-job.png)

[![Admin - Job List](screenshots/admin-job-list.png)](screenshots/admin-job-list.png)

### API docs

[![API Swagger](screenshots/swagger-api.png)](screenshots/swagger-api.png)

### Candidate / User views

[![User - Job List](screenshots/user-job-list.png)](screenshots/user-job-list.png)

[![User - Job Details](screenshots/user-job-details.png)](screenshots/user-job-details.png)

[![User - Applied Jobs](screenshots/user-job-applied.png)](screenshots/user-job-applied.png)

[![User - Application Details](screenshots/user-job-applied-details.png)](screenshots/user-job-applied-details.png)


## 📄 License
MIT License
