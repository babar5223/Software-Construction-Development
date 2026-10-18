"""employee_salary.py - Employee Salary Calculator.

Responsibilities are kept separate:
  * calculation  -> calculate_gross_salary, calculate_tax, calculate_net_salary
  * input        -> read_non_negative_number, read_employee_data
  * presentation -> build_payslip, display_payslip
  * coordination -> main
"""

SEPARATOR = "=" * 32


# ---------- Calculation (pure functions) ----------
def calculate_gross_salary(basic_salary, allowance):
    """Gross salary = basic salary + allowance."""
    return basic_salary + allowance


def calculate_tax(gross_salary, tax_rate):
    """Tax amount for a gross salary; tax_rate is a percentage (e.g. 10 = 10%)."""
    return gross_salary * tax_rate / 100


def calculate_net_salary(gross_salary, tax):
    """Net salary = gross salary - tax."""
    return gross_salary - tax


# ---------- Input ----------
def read_non_negative_number(prompt):
    """Ask repeatedly until the user enters a number that is 0 or more."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if value < 0:
            print("Value cannot be negative.")
            continue
        return value


def read_employee_data():
    """Collect the four inputs and return them as a tuple."""
    name = input("Employee name: ").strip()
    basic = read_non_negative_number("Basic salary: ")
    allowance = read_non_negative_number("Allowance: ")
    tax_rate = read_non_negative_number("Tax rate (%): ")
    return name, basic, allowance, tax_rate


# ---------- Presentation ----------
def build_payslip(name, basic, allowance, gross, tax_rate, tax, net):
    """Return the payslip as a formatted string (no printing here)."""
    tax_label = f"Tax ({tax_rate:g}%)"
    lines = [
        SEPARATOR,
        f"Employee     : {name}",
        f"Basic Salary : {basic:,.2f}",
        f"Allowance    : {allowance:,.2f}",
        f"Gross Salary : {gross:,.2f}",
        f"{tax_label:<13}: {tax:,.2f}",
        f"Net Salary   : {net:,.2f}",
        SEPARATOR,
    ]
    return "\n".join(lines)


def display_payslip(payslip):
    """Print the payslip to the console."""
    print(payslip)


# ---------- Coordination ----------
def main():
    name, basic, allowance, tax_rate = read_employee_data()
    gross = calculate_gross_salary(basic, allowance)
    tax = calculate_tax(gross, tax_rate)
    net = calculate_net_salary(gross, tax)
    display_payslip(build_payslip(name, basic, allowance, gross, tax_rate, tax, net))


if __name__ == "__main__":
    main()
