"""Smart PPF Maturity Calculator - India's Public Provident Fund projector."""

class PPFCalculator:
    def __init__(self, yearly_deposit=150000, rate_percent=7.1, years=15):
        if not (500 <= yearly_deposit <= 150000):
            raise ValueError("PPF deposit must be Rs 500 to Rs 1,50,000 per year")
        self.deposit = yearly_deposit
        self.rate = rate_percent / 100
        self.years = years

    def project(self, extra_years=0, deposit_in_extension=True):
        """Deposit assumed at start of April for maximum interest."""
        balance, rows = 0.0, []
        total_years = self.years + extra_years
        for year in range(1, total_years + 1):
            dep = self.deposit if (year <= self.years or deposit_in_extension) else 0
            balance += dep
            interest = balance * self.rate
            balance += interest
            rows.append((year, dep, interest, balance))
        return rows

    def summary(self, rows):
        deposited = sum(r[1] for r in rows)
        interest = sum(r[2] for r in rows)
        return deposited, interest, rows[-1][3]

    def compare_deposits(self):
        print("\nMaturity at different yearly deposits (15 years):")
        for dep in (50000, 100000, 150000):
            rows = PPFCalculator(dep, self.rate * 100).project()
            d, i, m = self.summary(rows)
            print(f"  Rs {dep:>7,}/yr -> deposited Rs {d:>10,.0f}, interest Rs {i:>10,.0f}, maturity Rs {m:>10,.0f}")

    def report(self):
        print("=== Smart PPF Maturity Calculator ===")
        print(f"Yearly deposit: Rs {self.deposit:,} | Interest: {self.rate * 100:.1f}% | Tenure: {self.years} years")
        rows = self.project()
        print(f"\n{'Year':<6}{'Deposit':>12}{'Interest':>14}{'Balance':>16}")
        for year, dep, interest, balance in rows:
            if year <= 3 or year % 5 == 0 or year == self.years:
                print(f"{year:<6}{dep:>12,.0f}{interest:>14,.0f}{balance:>16,.0f}")
        d, i, m = self.summary(rows)
        print(f"\nAt maturity ({self.years} yrs): deposited Rs {d:,.0f} + interest Rs {i:,.0f} = Rs {m:,.0f}")
        ext = self.project(extra_years=5)
        d2, i2, m2 = self.summary(ext)
        print(f"With 5-yr extension (still depositing): Rs {m2:,.0f} "
              f"(deposited Rs {d2:,.0f}, interest Rs {i2:,.0f})")
        ext_no = self.project(extra_years=5, deposit_in_extension=False)
        print(f"With 5-yr extension (no new deposits): Rs {ext_no[-1][3]:,.0f}")
        self.compare_deposits()
        print("\nTax: EEE - deduction u/s 80C up to Rs 1.5L, interest and maturity tax-free.")
        print("Tip: deposit before 5th April (or 5th of month) to earn that month's interest.")

if __name__ == "__main__":
    PPFCalculator(yearly_deposit=150000, rate_percent=7.1, years=15).report()

def monthly_deposit_effect(yearly=150000, rate_percent=7.1):
    """PPF interest is on the lowest balance between 5th and month-end,
    so depositing early in April beats spreading through the year."""
    print("\n--- Deposit timing effect (15 years) ---")
    # Lump sum on 1 April: full year interest every year (main projection)
    lump = PPFCalculator(yearly, rate_percent).project()[-1][3]
    # Monthly deposits: simulate month by month, interest credited yearly
    balance, monthly = 0.0, yearly / 12
    r = rate_percent / 100
    for _year in range(15):
        lowest_sum = 0.0
        for _month in range(12):
            balance += monthly
            lowest_sum += balance
        balance += (lowest_sum / 12) * r
    print(f"Rs {yearly:,} every 1 April : maturity Rs {lump:,.0f}")
    print(f"Rs {monthly:,.0f} every month   : maturity Rs {balance:,.0f}")
    print(f"Early lump sum advantage   : Rs {lump - balance:,.0f}")
    print("If depositing monthly, deposit before the 5th of the month.")

def loan_against_ppf(balance, year):
    """PPF loan facility: available years 3-6, up to 25% of balance
    at end of year 2 before the loan year; partial withdrawal from year 7."""
    print("\n--- Liquidity rules ---")
    if 3 <= year <= 6:
        print(f"Year {year}: loan up to 25% of eligible balance "
              f"(~Rs {balance * 0.25:,.0f} on Rs {balance:,.0f}), interest ~1-2% over PPF rate.")
    elif year >= 7:
        print(f"Year {year}: partial withdrawal up to 50% of balance 4 years ago, once a year.")
    else:
        print(f"Year {year}: no loan/withdrawal yet; premature closure only for medical/education grounds.")

monthly_deposit_effect()
loan_against_ppf(900000, 5)
loan_against_ppf(1800000, 9)
