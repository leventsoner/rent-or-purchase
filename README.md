# Rent or Purchase: Housing Decision Analysis Tool

A comprehensive financial analysis tool for comparing the long-term costs of **buying a house with a mortgage** versus **renting a house** in the Turkish economic context. The tool models realistic economic scenarios over a 10-year period, accounting for interest rates, rent increases, salary growth, and their correlations.

## Overview

This tool helps answer the critical question: *"Should I take out a loan to buy a house or rent a similar house?"*

The analysis considers:
- **Buying Scenario**: Mortgage payments, loan fees, insurance, and other associated costs
- **Renting Scenario**: Monthly rent payments, investment returns on savings, and salary usage

Both scenarios are modeled over a 10-year period with realistic economic rate projections that account for inflation and economic correlations.

## Example Scenario

- **Initial Savings**: 5,000,000 TL
- **House Price**: 11,000,000 TL
- **Loan Needed**: 6,000,000 TL (after down payment)
- **Monthly Rent**: 36,000 TL
- **Monthly Salary**: 42,000 TL

The tool calculates which option is more financially advantageous over 10 years.

## Features

### 🏦 Realistic Economic Modeling
- **Correlated Rate Generation**: Interest rates, rent increases, and salary increases are generated with configurable correlation, reflecting how economic factors move together
- **Multivariate Normal Distribution**: Uses statistical modeling to generate realistic rate scenarios
- **Mean Reversion**: Rates include a downward trend over time, reflecting economic stabilization

### 💰 Comprehensive Financial Calculations
- **Mortgage Payment Plan**: Detailed amortization schedule with interest, principal, and tax calculations
- **Savings Compounding**: Tracks how savings grow with interest when renting
- **Rent Payment Strategy**: Calculates how much rent can be paid from investment returns vs. salary

### 📊 Rich Visualizations
- **Cost Comparison Chart**: Shows yearly mortgage payments vs. rent payments and interest earned
- **Salary Progression Chart**: Compares salary growth against housing costs
- **Savings Balance Tracker**: Visualizes how savings change over time when renting

### 📈 Summary Statistics
- Total costs for both scenarios
- Net cost difference
- Recommendation on which option is cheaper

## Installation

### Prerequisites
- Python 3.8 or higher
- pip

### Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Required packages:
- `numpy` - Numerical computations
- `numpy-financial` - Financial calculations
- `pandas` - Data manipulation
- `matplotlib` - Visualization

## Usage

1. **Configure Your Scenario** (in `rent_or_purchase.py`):

```python
# ========== SCENARIO PARAMETERS ==========
initial_monthly_salary = 42000
initial_savings = 5e6
initial_rent = 36000

# Loan details
principal = 6000000  # Loan amount after down payment
nper = 120  # months (10 years)
rate = 0.027  # monthly interest rate
type_ = 'konut'  # 'konut' for housing loan
insurance = True
```

2. **Adjust Rate Generation Parameters** (optional):

```python
interest_rates, rent_increase_rates, salary_increase_rates = generate_correlated_rates(
    n_years=10,
    base_interest=0.365,      # Starting interest rate
    base_rent=0.35,            # Base rent increase (already in initial_rent)
    base_salary=0.34,          # Base salary increase (already in initial_salary)
    correlation_strength=0.65, # How correlated the rates are (0-1)
    volatility=0.04,           # Rate volatility
    seed=42                    # For reproducibility (or None for random)
)
```

3. **Run the Analysis**:

```bash
python3 rent_or_purchase.py
```

4. **Review the Results**:
   - Console output shows detailed mortgage payment plan
   - Summary statistics compare both scenarios
   - Three charts visualize the comparison

## Understanding the Output

### Console Output

1. **Mortgage Payment Plan**: Monthly breakdown showing:
   - Principal payments
   - Interest payments (with tax breakdown)
   - Remaining balance
   - Total costs including fees and insurance

2. **Summary Statistics**:
   - **Renting Scenario**: Total rent paid, interest earned, salary used, final savings
   - **Buying Scenario**: Total mortgage payments
   - **Comparison**: Net cost difference and recommendation

### Visualizations

1. **10-Year Comparison Chart**:
   - Blue dashed line: Yearly mortgage payments (buying)
   - Red line: Yearly rent payments (renting)
   - Green line: Yearly interest earned on savings (renting)
   - Yellow line: Yearly salary needed to cover rent shortfall

2. **Salary Progression Chart**:
   - Magenta line: Yearly salary over time
   - Yellow dashed line: Yearly amount needed from salary for rent
   - Blue dashed line: Yearly mortgage payments for comparison

3. **Savings Balance Chart**:
   - Blue line: Savings balance over time when renting
   - Green/Red shaded areas: Positive/negative balance regions
   - Shows how savings grow or deplete over the 10-year period

## Customization

### Using Your Own Rates

If you prefer to use hardcoded rates instead of generated ones, comment out the rate generation and uncomment the arrays:

```python
# interest_rates = np.array([0.365, 0.32, 0.29, 0.25, 0.21, 0.18, 0.15, 0.135, 0.11, 0.1])
# rent_increase_rates = np.array([0.0, 0.4, 0.32, 0.256, 0.228, 0.20, 0.165, 0.142, 0.128, 0.11])
# salary_increase_rates = np.array([0.0, 0.289, 0.245, 0.215, 0.18, 0.152, 0.13, 0.11, 0.095, 0.086])
```

### Adjusting Correlation

- **`correlation_strength=0.0`**: Rates are independent
- **`correlation_strength=0.5`**: Moderate correlation (realistic)
- **`correlation_strength=1.0`**: Perfect correlation (unrealistic)

### Loan Type

The code supports two loan types:
- **`'konut'`**: Housing loan (no KKDF/BSMV tax on interest)
- **`'ihtiyaç'`**: Consumer loan (with KKDF/BSMV tax)

## Key Assumptions

1. **Time Horizon**: Analysis is limited to 10 years
2. **Ownership**: Buying provides lifetime ownership, but this analysis focuses on the 10-year financial comparison
3. **Rate Correlation**: Economic rates (interest, rent, salary) have imperfect linear relationships
4. **Initial Values**: Initial salary and rent already include increases from the previous year (year -1)
5. **First Year**: No rate increases in year 0, as initial values remain constant for 12 months

## Important Notes

- All monetary amounts are in **Turkish Lira (TL)**
- Rates represent current Turkish economic conditions
- The model assumes monthly compounding for interest calculations
- Savings are invested in interest-bearing accounts
- Rent is paid monthly from savings/interest or salary

## Limitations

- Does not account for property value appreciation/depreciation
- Does not include maintenance costs for owned property
- Does not consider tax benefits of homeownership
- Assumes consistent monthly payments and rates
- Limited to 10-year analysis period

## Contributing

Feel free to submit issues or pull requests for improvements!

## License

This project is provided as-is for educational and personal use.

---

**Disclaimer**: This tool is for informational purposes only and should not be considered as financial advice. Always consult with a financial advisor before making major housing decisions.
