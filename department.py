"""Department module for the Employee Management System."""


class Department:
    """Represents an organizational department."""

    def __init__(self, dept_code: str, name: str, manager_name: str):
        self.dept_code = dept_code
        self.name = name
        self.manager_name = manager_name

    def __str__(self) -> str:
        return f"[{self.dept_code}] {self.name} (Manager: {self.manager_name})"


class DepartmentManager:
    """Manages departments within the organization."""

    def __init__(self):
        self.departments: list[Department] = []

    def add_department(self, dept_code: str, name: str, manager_name: str) -> Department:
        department = Department(dept_code, name, manager_name)
        self.departments.append(department)
        return department

    def list_departments(self) -> list[Department]:
        return list(self.departments)
