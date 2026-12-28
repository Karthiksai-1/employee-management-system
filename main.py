"""Main entry point for the Employee Management System."""

from department import DepartmentManager
from employee import EmployeeManager
from salary import SalaryCalculator


def main() -> None:
    dept_manager = DepartmentManager()
    emp_manager = EmployeeManager()
    salary_calc = SalaryCalculator()

    # Initialize departments
    dept_manager.add_department("ENG", "Engineering", "Nirudi Sai Karthikeya")
    dept_manager.add_department("HR", "Human Resources", "Ananya Reddy")

    # Initialize employees
    emp_manager.add_employee(
        "E101",
        "Nirudi Sai Karthikeya",
        "nirudisaikarthikeya@gmail.com",
        "Lead Software Engineer",
        "ENG",
        96000.0,
    )
    emp_manager.add_employee(
        "E102",
        "Ananya Reddy",
        "ananya.reddy@company.com",
        "HR Manager",
        "HR",
        78000.0,
    )

    print("=== Employee Management System ===")
    print("\nDepartments:")
    for dept in dept_manager.list_departments():
        print(f"  - {dept}")

    print("\nEmployees & Monthly Gross Pay:")
    for emp in emp_manager.list_employees():
        monthly = salary_calc.calculate_monthly_salary(emp.base_salary)
        print(f"  - {emp} | Monthly: ${monthly:,.2f}")


if __name__ == "__main__":
    main()
