"""Department module for the Employee Management System."""


class Department:
    """Represents an organizational department with budget and headcount tracking."""

    def __init__(
        self,
        dept_code: str,
        name: str,
        manager_name: str,
        annual_budget: float = 250000.0,
        max_headcount: int = 20,
    ):
        if annual_budget < 0:
            raise ValueError("Annual budget cannot be negative.")
        if max_headcount <= 0:
            raise ValueError("Max headcount must be positive.")
        self.dept_code = dept_code
        self.name = name
        self.manager_name = manager_name
        self.annual_budget = annual_budget
        self.max_headcount = max_headcount
        self.member_ids: list[str] = []

    def add_member(self, emp_id: str) -> bool:
        """Assign an employee ID to the department if capacity permits."""
        if emp_id in self.member_ids:
            return False
        if len(self.member_ids) >= self.max_headcount:
            raise ValueError(f"Department '{self.dept_code}' has reached max headcount.")
        self.member_ids.append(emp_id)
        return True

    def remove_member(self, emp_id: str) -> bool:
        """Remove an employee ID from the department."""
        if emp_id not in self.member_ids:
            return False
        self.member_ids.remove(emp_id)
        return True

    def __str__(self) -> str:
        return (
            f"[{self.dept_code}] {self.name} "
            f"(Manager: {self.manager_name} | Budget: ${self.annual_budget:,.2f} | "
            f"Headcount: {len(self.member_ids)}/{self.max_headcount})"
        )


class DepartmentManager:
    """Manages departments, budgets, and employee assignments."""

    def __init__(self):
        self.departments: list[Department] = []

    def add_department(
        self,
        dept_code: str,
        name: str,
        manager_name: str,
        annual_budget: float = 250000.0,
        max_headcount: int = 20,
    ) -> Department:
        if self.find_department_by_code(dept_code) is not None:
            raise ValueError(f"Department '{dept_code}' already exists.")
        department = Department(dept_code, name, manager_name, annual_budget, max_headcount)
        self.departments.append(department)
        return department

    def list_departments(self) -> list[Department]:
        return list(self.departments)

    def find_department_by_code(self, dept_code: str) -> Department | None:
        """Find a department by its code (case-insensitive)."""
        for dept in self.departments:
            if dept.dept_code.upper() == dept_code.upper():
                return dept
        return None

    def update_budget(self, dept_code: str, new_budget: float) -> bool:
        """Update the annual budget for an existing department."""
        if new_budget < 0:
            raise ValueError("Budget must be non-negative.")
        dept = self.find_department_by_code(dept_code)
        if dept is None:
            return False
        dept.annual_budget = round(new_budget, 2)
        return True

    def assign_employee(self, dept_code: str, emp_id: str) -> bool:
        """Assign an employee to the specified department."""
        dept = self.find_department_by_code(dept_code)
        if dept is None:
            return False
        return dept.add_member(emp_id)

    def get_budget_summary(self) -> dict[str, float]:
        """Return a mapping of department codes to annual budgets."""
        return {dept.dept_code: dept.annual_budget for dept in self.departments}


if __name__ == "__main__":
    dm = DepartmentManager()
    dm.add_department("ENG", "Engineering", "Nirudi Sai Karthikeya", 500000.0, 25)
    dm.add_department("HR", "Human Resources", "Ananya Reddy", 180000.0, 10)
    dm.assign_employee("ENG", "E101")
    dm.assign_employee("ENG", "E103")
    dm.assign_employee("HR", "E102")
    dm.update_budget("ENG", 550000.0)
    for d in dm.list_departments():
        print(d)
    print("Budget summary:", dm.get_budget_summary())
