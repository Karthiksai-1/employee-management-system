"""Employee module for the Employee Management System."""


class Employee:
    """Represents an employee record within the organization."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        email: str,
        role: str,
        department_code: str,
        base_salary: float,
    ):
        self.emp_id = emp_id
        self.name = name
        self.email = email
        self.role = role
        self.department_code = department_code
        self.base_salary = base_salary

    def __str__(self) -> str:
        return (
            f"[{self.emp_id}] {self.name} - {self.role} "
            f"(Dept: {self.department_code}, Base Salary: ${self.base_salary:,.2f})"
        )


class EmployeeManager:
    """Manages a collection of employees."""

    def __init__(self):
        self.employees: list[Employee] = []

    def add_employee(
        self,
        emp_id: str,
        name: str,
        email: str,
        role: str,
        department_code: str,
        base_salary: float,
    ) -> Employee:
        employee = Employee(emp_id, name, email, role, department_code, base_salary)
        self.employees.append(employee)
        return employee

    def list_employees(self) -> list[Employee]:
        return list(self.employees)
