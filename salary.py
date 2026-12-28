"""Salary calculation module for the Employee Management System."""


class SalaryCalculator:
    """Computes gross, bonus, tax deductions, and net salary figures for employees."""

    DEFAULT_TAX_RATE = 0.18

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

    def calculate_bonus(self, annual_base: float, performance_pct: float) -> float:
        """Calculate performance bonus based on percentage of annual base salary."""
        if performance_pct < 0 or performance_pct > 100:
            raise ValueError("Performance percentage must be between 0 and 100.")
        return round(annual_base * (performance_pct / 100.0), 2)

    def calculate_net_salary(
        self,
        annual_base: float,
        bonus: float = 0.0,
        tax_rate: float = DEFAULT_TAX_RATE,
    ) -> dict[str, float]:
        """Return gross, tax deducted, and net annual salary breakdown."""
        if not 0.0 <= tax_rate <= 0.6:
            raise ValueError("Tax rate must be between 0.0 and 0.6.")
        gross = round(annual_base + bonus, 2)
        tax = round(gross * tax_rate, 2)
        net = round(gross - tax, 2)
        return {"gross": gross, "tax": tax, "net": net}

    def format_payslip(
        self,
        emp_name: str,
        annual_base: float,
        performance_pct: float = 0.0,
        tax_rate: float = DEFAULT_TAX_RATE,
    ) -> str:
        """Generate a human-readable annual and monthly payslip summary."""
        bonus = self.calculate_bonus(annual_base, performance_pct)
        breakdown = self.calculate_net_salary(annual_base, bonus, tax_rate)
        monthly_net = round(breakdown["net"] / 12.0, 2)
        return (
            f"Payslip ({emp_name}): Base=${annual_base:,.2f}, Bonus=${bonus:,.2f}, "
            f"Tax=${breakdown['tax']:,.2f}, Annual Net=${breakdown['net']:,.2f} "
            f"(Monthly Net=${monthly_net:,.2f})"
        )
