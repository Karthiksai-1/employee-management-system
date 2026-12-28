# Employee Management System

A modular Python application for managing employees, organizational departments, and payroll/salary calculations using a professional Git & GitHub workflow.

## Project Structure

```text
employee-management-system/
├── main.py           # Application entry point and CLI demo
├── employee.py       # Employee model and EmployeeManager
├── department.py     # Department model and DepartmentManager
├── salary.py         # Salary calculator and payroll utilities
├── requirements.txt  # Project dependencies
├── README.md         # Documentation
└── .gitignore        # Ignored local/environment files
```

## Getting Started

```bash
git clone https://github.com/Karthiksai-1/employee-management-system.git
cd employee-management-system
python main.py
```

## Git Workflow Conventions

- Protect `main` and develop every feature on a dedicated `feature-*` branch.
- Sync with `git fetch origin` and `git rebase origin/main` prior to Pull Requests.
- Keep secrets in `.env` (excluded via `.gitignore`) and never commit credentials.

## Author

- **Name:** Nirudi Sai Karthikeya
- **Email:** nirudisaikarthikeya@gmail.com
- **GitHub:** https://github.com/Karthiksai-1
