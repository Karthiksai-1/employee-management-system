"""Salary calculation module for the Employee Management System."""


class SalaryCalculator:
    """Computes gross and monthly salary figures for employees."""

    def calculate_monthly_salary(self, annual_base: float) -> float:
        """Return monthly gross salary from annual base salary."""
        if annual_base < 0:
            raise ValueError("Annual base salary cannot be negative.")
        return round(annual_base / 12.0, 2)

    def calculate_annual_total(self, annual_base: float, allowances: float = 0.0) -> float:
        """Return total annual compensation including allowances."""
        if annual_base < 0 or allowances < 0:
            raise ValueError("Salary and allowances must be non-negative.")
        return round(annual_base + allowances, 2)
