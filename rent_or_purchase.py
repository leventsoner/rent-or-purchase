import numpy as np
import numpy_financial as npf
import pandas as pd
import matplotlib.pyplot as plt

# ========== SCENARIO PARAMETERS ==========
initial_monthly_salary = 42000
initial_savings = 5e6
initial_rent = 36000

# Loan details
principal = 6000000  # Loan amount after down payment
nper = 120  # months
rate = 0.027  # monthly rate
type_ = 'konut'
insurance = True

# ========== RATE GENERATION WITH CORRELATION ==========
def generate_correlated_rates(n_years=10, base_interest=0.35, base_rent=0.35, base_salary=0.25, 
                              correlation_strength=0.6, volatility=0.05, seed=None):
    """
    Generate correlated economic rates using a multivariate normal distribution.
    
    Parameters:
    -----------
    n_years : int
        Number of years to generate rates for
    base_interest : float
        Base interest rate (year 0)
    base_rent : float
        Base rent increase rate (year 0)
    base_salary : float
        Base salary increase rate (year 0)
    correlation_strength : float
        Correlation between rates (0-1). Higher means more correlated.
    volatility : float
        Standard deviation for rate changes
    seed : int, optional
        Random seed for reproducibility
    
    Returns:
    --------
    interest_rates : np.array
        Annual interest rates for each year
    rent_increase_rates : np.array
        Annual rent increase rates
    salary_increase_rates : np.array
        Annual salary increase rates
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Create correlation matrix (all rates are positively correlated)
    corr_matrix = np.array([
        [1.0, correlation_strength, correlation_strength],
        [correlation_strength, 1.0, correlation_strength],
        [correlation_strength, correlation_strength, 1.0]
    ])
    
    # Covariance matrix
    cov_matrix = corr_matrix * volatility**2
    
    # Generate rate changes (differences from previous year)
    # First year has no change (0), so we generate n_years-1 changes
    if n_years > 1:
        # Use numpy's multivariate_normal (requires numpy >= 1.18)
        # If not available, fall back to Cholesky decomposition method
        try:
            rate_changes = np.random.multivariate_normal(
                mean=[0, 0, 0], 
                cov=cov_matrix, 
                size=n_years-1
            )
        except AttributeError:
            # Fallback: use Cholesky decomposition for older numpy versions
            L = np.linalg.cholesky(cov_matrix)
            rate_changes = np.random.randn(n_years-1, 3) @ L.T
    else:
        rate_changes = np.array([[0, 0, 0]])
    
    # Initialize arrays
    interest_rates = np.zeros(n_years)
    rent_increase_rates = np.zeros(n_years)
    salary_increase_rates = np.zeros(n_years)
    
    # Set first year values (used as starting point for correlation generation)
    # Note: base_rent and base_salary represent the increase that was already applied
    # to initial_monthly_salary and initial_rent (from year -1), so they're used here
    # to seed the correlated rate generation for year 1 onwards
    interest_rates[0] = base_interest
    rent_increase_rates[0] = base_rent
    salary_increase_rates[0] = base_salary
    
    # Apply changes with mean reversion (rates tend to decrease over time in this scenario)
    for i in range(1, n_years):
        # Add mean reversion: rates tend to decrease slightly each year
        mean_reversion = -0.02  # Small downward trend
        
        interest_rates[i] = max(0.08, interest_rates[i-1] + rate_changes[i-1, 0] + mean_reversion)
        rent_increase_rates[i] = max(0.08, rent_increase_rates[i-1] + rate_changes[i-1, 1] + mean_reversion)
        salary_increase_rates[i] = max(0.07, salary_increase_rates[i-1] + rate_changes[i-1, 2] + mean_reversion)
    
    # Set first year increase rates to 0.0 because initial_monthly_salary and initial_rent
    # already include the increases from year -1, and remain constant for the first 12 months.
    # The base_rent and base_salary values above were only used to seed the correlation
    # generation for subsequent years.
    rent_increase_rates[0] = 0.0
    salary_increase_rates[0] = 0.0
    
    return interest_rates, rent_increase_rates, salary_increase_rates

# Generate rates with correlation
# You can adjust correlation_strength (0-1) to control how correlated the rates are
# Set seed for reproducibility, or None for random
interest_rates, rent_increase_rates, salary_increase_rates = generate_correlated_rates(
    n_years=10,
    base_interest=0.365,
    base_rent=0.35,  # this is included in the initial rent
    base_salary=0.34,  # this is included in the initial salary.
    correlation_strength=0.65,  # Moderate correlation
    volatility=0.04,
    seed=42  # Set to None for random, or a number for reproducibility
)

# Override with your original rates if you prefer (comment out the generation above)
# interest_rates = np.array([0.365, 0.32, 0.29, 0.25, 0.21, 0.18, 0.15, 0.135, 0.11, 0.1])
# rent_increase_rates = np.array([0.0, 0.4, 0.32, 0.256, 0.228, 0.20, 0.165, 0.142, 0.128, 0.11])
# salary_increase_rates = np.array([0.0, 0.289, 0.245, 0.215, 0.18, 0.152, 0.13, 0.11, 0.095, 0.086])

# Initialize tracking lists
salary_usage = []  # within a year
interest = []  # that earned in a year
yearly_rent = []
yearly_salary = []
yearly_savings = []  # Track savings over time





def odeme_plani(principal, nper, rate, type_='ihtiyaç', insurance=False ):
    if insurance==False:
        insurance = 0 # write it as a negative value.
    else:
        #insurance=-1*float(input('Sigora ücreti giriniz: '))
        insurance=-5600 # some value


    loan_allocation_fee = - principal*0.0050 # kredi tahsis ücreti, write it as a negative value.
    loan_allocation_fee_bsmv = loan_allocation_fee *0.15 # Banking and Insurance Transactions Tax (BSMV) of the loan allocation fee.
    other_costs = insurance + loan_allocation_fee + loan_allocation_fee_bsmv

    #kkdf ve bsmv faiz oranlarını hesaba katalım. kkdf_faiz=0.15, bsmv_faiz=0.10
    if type_=='konut':
        kkdf_rate =0.0
        bsmv_rate=0.0
        #ekspertiz_ucreti= -1*float(input('Ekspertiz ücreti: '))
        #ipotek_ucreti= -1*float(input('İpotek Ücreti: '))
        ekspertiz_ucreti= -33000 # ortalama expertiz ücreti (negatif yazın)
        ipotek_ucreti= -2700 #(negatif yazın)

        other_costs = other_costs + ekspertiz_ucreti + ipotek_ucreti
    else:
        kkdf_rate =0.15
        bsmv_rate=0.15



    tax_rate =kkdf_rate+bsmv_rate
    rate = rate*(1+tax_rate)

    per = np.arange(nper) +1
    ipmt = npf.ipmt(rate, per, nper, principal)
    ppmt = npf.ppmt(rate, per, nper, principal)
    pmt = npf.pmt(rate, nper, principal)
    # Each element of the sum of the 'ipmt' and 'ppmt' arrays should equal 'pmt'.
    #total_ipmt
    print(np.allclose(ipmt +ppmt, pmt))
    #kkdf ve bsmv yi hesaplayalım. Önceden toplam faize eklediğimiz için kkdf ve bsmv'siz yani yalın faize ulaşmak üzere ipmt'yi 1+tax_rate'e bölüyoruz. Sonra bulunan rakamın %15'i kkdf yi, %10'u da bsmv'yi veriyor.
    kkdf = ipmt*kkdf_rate/(1+tax_rate)
    bsmv = ipmt*bsmv_rate/(1+tax_rate)
    #ipmt =ipmt*1.25

    print(f'principal: {principal}')
    print(f'Aylık Taksit: {np.round(pmt,2)}')
    fmt_head= '{0:5s} {1:9s} {2:9s} {3:9s} {4:9s} {5:9s}'
    print(fmt_head.format('no', 'anapara', 'faiz','kkdf','bsmv', 'kalan') )
    fmt= '{0:3d} {1:9.2f} {2:9.2f} {3:9.2f} {4:9.2f} {5:9.2f}'
    for payment in per:
        index = payment - 1
        principal = principal + ppmt[index]
        print(fmt.format(payment, ppmt[index], ipmt[index]/(1+tax_rate), kkdf[index], bsmv[index] ,principal))

    interestpd = np.sum(ipmt)

    # Yıllık maliyet oranı EAR effective annual rate

    # assume rate is monthly
    EAR = (1+rate)**12 -1 # we omitted the other cost for now

    print(f'\ninterest rate (incl. tax_rate): {rate*100} %' )
    print(f'---   monthly payment: {np.round(pmt,2):_}   ---\n')

    print(f'The sum of regular payments: {np.round(pmt*nper):_}')

    print(f'total interest payment : {np.round(interestpd/(1+tax_rate),2):_}')
    print(f'total kkdf payment : {np.round(np.sum(kkdf),2)}')
    print(f'total bsmv payment : {np.round(np.sum(bsmv),2)}')
    print('----')
    print(f'Total ipmt + kkdf + bsmv : {np.round(interestpd,2):_}\n')


    print('*******Other Costs********')
    print('Kredi tahsis ücreti:',loan_allocation_fee)
    print('Kredi tahsis ücreti için bsmv:',loan_allocation_fee_bsmv)
    print('Sigorta ücreti:',insurance)
    if type_== 'konut':

        print('Ekspertiz ücreti:',ekspertiz_ucreti)
        print('İpotek Ücreti',ipotek_ucreti)
    print('----')
    print(f'Total other payments (insurance, fees etc.): {other_costs:_}\n')
    print('********TOTAL COST********')
    print(f'TOTAL payment with other costs: {np.round(pmt*nper)+other_costs:_}')
    print(f'Yıllık maliyet oranı: % {EAR*100:.2f}')
    return pmt


def calc_interest(A, r, t, vergi_orani=0.15, tip='mevduat'):
    # enpara yıllık faiz için için günlük t=1/365.25
    if tip !='mevduat':
        r = np.log(1+r) # kontrol et
        brut_faiz = A*(np.exp(r*t)-1)
        vergi = brut_faiz * vergi_orani
        net_faiz= brut_faiz + vergi
        son_bakiye = A*np.exp(r*t) + vergi
        efektif_faiz_orani = np.exp(r*(1+vergi_orani)*t) -1
    else:
        brut_faiz = A*(np.exp(r*t)-1)
        vergi = brut_faiz * vergi_orani
        net_faiz= brut_faiz - vergi
        son_bakiye = A*np.exp(r*t) - vergi
        efektif_faiz_orani = np.exp(r*(1-vergi_orani)*t) -1
    #print(f'anapara: {A:.2f} TL \nbrüt faiz: {brut_faiz:.2f} TL \nvergi: {vergi:.2f} TL \nnet faiz: {net_faiz:.2f} TL \nson bakiye: {son_bakiye:.2f} TL \nefektif faiz oranı: {efektif_faiz_orani*100:.2f}%')
    return net_faiz



savings = initial_savings  # Reset savings to initial value

for year in range(10):
    monthly_salary = initial_monthly_salary * (1+salary_increase_rates[:year+1]).cumprod()[-1]
    rent = initial_rent * (1+rent_increase_rates[:year+1]).cumprod()[-1]
    from_salary = 0
    yearly_interest = 0
    
    for month in range(12):
        # Calculate monthly interest earned on current savings
        monthly_interest = calc_interest(savings, interest_rates[year], 30/365.25)
        
        # Update savings: add interest earned
        savings += monthly_interest
        
        # Pay rent from savings/interest
        if savings >= rent:
            # We have enough savings to pay rent
            savings -= rent
            salary_needed = 0
        else:
            # Not enough savings, need to use salary
            salary_needed = rent - savings
            savings = 0  # Use all available savings
        
        from_salary += salary_needed
        yearly_interest += monthly_interest
    
    salary_usage.append(from_salary)
    interest.append(yearly_interest)
    yearly_rent.append(rent*12)
    yearly_salary.append(monthly_salary*12)
    yearly_savings.append(savings)

df = pd.DataFrame(np.array([interest, yearly_rent, salary_usage, yearly_salary, yearly_savings]).T, 
                  columns=["interest", "rent", "salary_usage", "yearly_salary", "yearly_savings"])



pmt = odeme_plani(principal, nper, rate, type_='konut', insurance=True)

# ========== SUMMARY STATISTICS ==========
print("\n" + "="*60)
print("SUMMARY: RENTING SCENARIO")
print("="*60)
total_rent_paid = df["rent"].sum()
total_interest_earned = df["interest"].sum()
total_salary_used = df["salary_usage"].sum()
final_savings = yearly_savings[-1]
net_cost_renting = total_rent_paid - total_interest_earned + total_salary_used - (final_savings - initial_savings)

print(f"Initial Savings: {initial_savings:,.0f} TL")
print(f"Final Savings: {final_savings:,.0f} TL")
print(f"Total Rent Paid (10 years): {total_rent_paid:,.0f} TL")
print(f"Total Interest Earned (10 years): {total_interest_earned:,.0f} TL")
print(f"Total Salary Used for Rent: {total_salary_used:,.0f} TL")
print(f"Net Change in Savings: {final_savings - initial_savings:,.0f} TL")
print(f"Net Cost of Renting (Rent - Interest - Savings Gain): {net_cost_renting:,.0f} TL")

print("\n" + "="*60)
print("SUMMARY: BUYING SCENARIO")
print("="*60)
total_mortgage_payments = -12 * pmt * 10  # Negative because it's an expense
print(f"Total Mortgage Payments (10 years): {total_mortgage_payments:,.0f} TL")
print(f"Monthly Payment: {pmt:,.0f} TL")
print(f"Yearly Payment: {-12*pmt:,.0f} TL")

print("\n" + "="*60)
print("COMPARISON")
print("="*60)
print(f"Difference (Buying - Renting): {total_mortgage_payments - net_cost_renting:,.0f} TL")
if total_mortgage_payments < net_cost_renting:
    print("→ BUYING is cheaper over 10 years")
else:
    print("→ RENTING is cheaper over 10 years")
print("="*60 + "\n")

# ========== VISUALIZATION ==========
# Create three subplots
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 14))

# First subplot - Cost comparison
ax1.hlines(-12*pmt, 0, 9, label='Yearly Mortgage Payments (Buying)', 
           linewidth=2, color='blue', linestyle='--')
ax1.plot(df.index, df["rent"], 'r-', label='Yearly Rent Payments', linewidth=2, marker='o')
ax1.plot(df.index, df["interest"], 'g-', label='Yearly Interest Earned (Renting)', 
         linewidth=2, marker='s', alpha=0.7)
ax1.plot(df.index, df["salary_usage"], 'y-', label='Yearly Amount Needed from Salary (Renting)', 
         linewidth=2, marker='^', alpha=0.7)
ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5, alpha=0.3)
ax1.set_title(f'10-Year Comparison: Buying vs Renting\n'
              f'Loan: {principal:,.0f} TL | Initial Savings: {initial_savings:,.0f} TL', 
              fontsize=12, fontweight='bold')
ax1.set_xlabel('Year')
ax1.set_ylabel('Amount (TL)')
ax1.legend(loc='best')
ax1.grid(True, alpha=0.3)
ax1.set_xticks(range(10))

# Second subplot - Salary progression
ax2.plot(df.index, df["yearly_salary"], 'm-', label='Yearly Salary', linewidth=2, marker='o')
ax2.plot(df.index, df["salary_usage"], 'y--', label='Yearly Amount Needed for Rent', 
         linewidth=2, marker='^', alpha=0.7)
ax2.hlines(-12*pmt, 0, 9, label='Yearly Mortgage Payments', 
           linewidth=2, color='blue', linestyle='--', alpha=0.7)
ax2.axhline(y=0, color='k', linestyle='-', linewidth=0.5, alpha=0.3)
ax2.set_title('Salary Progression vs Housing Costs', fontsize=12, fontweight='bold')
ax2.set_xlabel('Year')
ax2.set_ylabel('Amount (TL)')
ax2.legend(loc='best')
ax2.grid(True, alpha=0.3)
ax2.set_xticks(range(10))

# Third subplot - Savings balance over time
ax3.plot(df.index, yearly_savings, 'b-', label='Savings Balance (Renting)', 
         linewidth=2, marker='o')
ax3.axhline(y=initial_savings, color='k', linestyle='--', linewidth=1, 
            alpha=0.5, label='Initial Savings')
ax3.axhline(y=0, color='r', linestyle='--', linewidth=1, alpha=0.5, label='Zero')
ax3.fill_between(df.index, 0, yearly_savings, where=(np.array(yearly_savings) >= 0), 
                 alpha=0.3, color='green', label='Positive Balance')
ax3.fill_between(df.index, 0, yearly_savings, where=(np.array(yearly_savings) < 0), 
                 alpha=0.3, color='red', label='Negative Balance')
ax3.set_title('Savings Balance Over Time (Renting Scenario)', fontsize=12, fontweight='bold')
ax3.set_xlabel('Year')
ax3.set_ylabel('Savings Balance (TL)')
ax3.legend(loc='best')
ax3.grid(True, alpha=0.3)
ax3.set_xticks(range(10))

plt.tight_layout()
plt.show()





