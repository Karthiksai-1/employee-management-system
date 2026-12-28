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
    emp_manager.add_employee(
        "E103",
        "Rohan Verma",
        "rohan.verma@company.com",
        "Backend Developer",
        "ENG",
        82000.0,
    )

    # Demonstrate employee promotion and department filtering
    emp_manager.promote_employee("E103", "Senior Backend Developer", 8000.0)

    print("=== Employee Management System ===")
    print("\nDepartments:")
    for dept in dept_manager.list_departments():
        print(f"  - {dept}")

    print("\nActive Employees & Payslips:")
    for emp in emp_manager.get_active_employees():
        print(f"  - {emp}")
        print(f"    {salary_calc.format_payslip(emp.name, emp.base_salary, performance_pct=10.0)}")

    print("\nEngineering Team Directory:")
    for emp in emp_manager.find_by_department("ENG"):
        print(f"  - {emp.emp_id}: {emp.name} ({emp.role})")


if __name__ == "__main__":
    main()
