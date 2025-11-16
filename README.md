# QuickHire – Job Portal Backend (Django)

QuickHire is a Job Hiring backend system built with Django.  
It allows **Employers** to post jobs and **Applicants** to apply for jobs.  
The platform includes a custom user model with different roles and an admin panel to manage users, jobs, and applications.

---

##  Features

### User Roles
| Role | Permissions |
|------|-------------|
| Employer | Can post jobs and view applications |
| Applicant | Can apply for available jobs |
| Admin (Superuser) | Full system control |

### Jobs Module
- Employers can create and manage job postings
- Fields: title, description, location, salary, posted_by, created_at

### Applications Module
- Applicants can apply for jobs
- Tracks status: `Applied`, `Under Review`, `Accepted`, `Rejected`

### Authentication
- Custom User model using `email` and `password`
- Roles: `Employer`, `Applicant`

------------------

## Tech Stack

| Component | Technology |
|----------|------------|
| Backend Framework | Django 5+ |
| Database | SQLite3 (Default) |
| Authentication | Django Auth |
| Admin Dashboard | Django Admin |
| API Ready | Django REST Framework (DRF) |

---

## Project Structure

