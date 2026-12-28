"""Employee module for the Employee Management System."""


class Employee:
    """Represents an employee record within the organization."""

    VALID_STATUSES = ("active", "on_leave", "inactive")

    def __init__(
        self,
        emp_id: str,
        name: str,
        email: str,
        role: str,
        department_code: str,
        base_salary: float,
        status: str = "active",
    ):
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status '{status}'. Must be one of {self.VALID_STATUSES}.")
        self.emp_id = emp_id
        self.name = name
        self.email = email
        self.role = role
        self.department_code = department_code
        self.base_salary = base_salary
        self.status = status

    def __str__(self) -> str:
        return (
            f"[{self.emp_id}] {self.name} - {self.role} "
            f"(Dept: {self.department_code}, Status: {self.status}, "
            f"Base Salary: ${self.base_salary:,.2f})"
        )


class EmployeeManager:
    """Manages a collection of employees with search, promotion, and status operations."""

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
        if self.find_employee_by_id(emp_id) is not None:
            raise ValueError(f"Employee with ID '{emp_id}' already exists.")
        employee = Employee(emp_id, name, email, role, department_code, base_salary)
        self.employees.append(employee)
        return employee

    def list_employees(self) -> list[Employee]:
        return list(self.employees)

    def find_employee_by_id(self, emp_id: str) -> Employee | None:
        """Return the employee matching emp_id, or None if not found."""
        for emp in self.employees:
            if emp.emp_id.upper() == emp_id.upper():
                return emp
        return None

    def find_by_department(self, department_code: str) -> list[Employee]:
        """Return all employees belonging to a given department."""
        return [
            emp
            for emp in self.employees
            if emp.department_code.upper() == department_code.upper()
        ]

    def promote_employee(self, emp_id: str, new_role: str, salary_increment: float) -> bool:
        """Update an employee's role and increase their base salary."""
        if salary_increment < 0:
            raise ValueError("Salary increment must be non-negative.")
        emp = self.find_employee_by_id(emp_id)
        if emp is None:
            return False
        emp.role = new_role
        emp.base_salary = round(emp.base_salary + salary_increment, 2)
        return True

    def update_status(self, emp_id: str, new_status: str) -> bool:
        """Update an employee's employment status."""
        if new_status not in Employee.VALID_STATUSES:
            raise ValueError(f"Invalid status '{new_status}'.")
        emp = self.find_employee_by_id(emp_id)
        if emp is None:
            return False
        emp.status = new_status
        return True

    def get_active_employees(self) -> list[Employee]:
        """Return only employees whose status is currently active."""
        return [emp for emp in self.employees if emp.status == "active"]
