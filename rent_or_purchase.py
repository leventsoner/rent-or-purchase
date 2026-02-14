import numpy as np
import numpy_financial as npf
import pandas as pd
import matplotlib.pyplot as plt

initial_monthly_salary = 42000
salary_increase_rates = np.array([0.0, 0.289, 0.245, 0.215, 0.18, 0.152, 0.13, 0.11, 0.095, 0.086])

# Loan details
principal = 2000000  # Loan amount after down payment
nper = 120  # months
rate = 0.027  # monthly rate
type_ = 'konut'
insurance = True


savings = 5e6
initial_savings = savings
initial_rent = 32250
interest_rates = np.array([0.365, 0.32, 0.29, 0.25, 0.21, 0.18, 0.15, 0.135, 0.11, 0.1]) # every item indicates a yearly rate
rent_increase_rates = np.array([0.0, 0.4, 0.32, 0.256, 0.228, 0.20, 0.165, 0.142, 0.128, 0.11]) # every item indicates a yearly rate
salary_usage = [] # within a year
interest = [] # that earned in a year
yearly_rent = []
yearly_salary = []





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
        ekspertiz_ucreti= -1*float(input('Ekspertiz ücreti: '))
        ipotek_ucreti= -1*float(input('İpotek Ücreti: '))
        #ekspertiz_ucreti= -3000 # ortalama expertiz ücreti (negatif yazın)
        #ipotek_ucreti= -826 #(negatif yazın)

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



for year in range(10):
    monthly_salary = initial_monthly_salary * (1+salary_increase_rates[:year+1]).cumprod()[-1]
    rent = initial_rent * (1+rent_increase_rates[:year+1]).cumprod()[-1]
    from_salary = 0
    yearly_interest = 0
    for month in range(12):
        monthly_interest = calc_interest(savings, interest_rates[year],30/365.25)

        if rent < monthly_interest:
            salary_needed = 0
            savings += monthly_interest - rent
        else:
            salary_needed = rent - monthly_interest
        print(year, monthly_interest, savings)
        from_salary += salary_needed
        yearly_interest += monthly_interest

    salary_usage.append(from_salary)
    interest.append(yearly_interest)
    yearly_rent.append(rent*12)
    yearly_salary.append(monthly_salary*12)

df = pd.DataFrame(np.array([interest, yearly_rent, salary_usage, yearly_salary]).T, columns = ["interest", "rent", "salary_usage", "yearly_salary"])



pmt = odeme_plani(principal, nper, rate, type_='konut', insurance=True)

# Create two subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 12))

# First subplot - Original comparison
ax1.hlines(-12*pmt,0,9, label='Yearly Mortgage Payments')
ax1.plot(df.index, df["rent"], 'r-', label='Yearly Rent Payments')
ax1.plot(df.index, df["interest"], 'g-', label='Yearly Interest Earned')
ax1.plot(df.index, df["salary_usage"], 'y-', label='Yearly Amount Needed from Salary')
ax1.set_title(f'10-Year Comparison: Buying vs Renting, {principal} TL loan, {initial_savings} TL saving')
ax1.set_xlabel('Year')
ax1.set_ylabel('Amount (TL)')
ax1.legend()
ax1.grid(True)

# Second subplot - Salary progression
ax2.plot(df.index, df["yearly_salary"], 'm-', label='Yearly Salary', linewidth=2)
ax2.plot(df.index, df["salary_usage"], 'y--', label='Yearly Amount Needed for Rent', alpha=0.7)
ax2.hlines(-12*pmt,0,9,  label='Yearly Mortgage Payments', alpha=0.7)
ax2.set_title('Salary Progression vs Housing Costs')
ax2.set_xlabel('Year')
ax2.set_ylabel('Amount (TL)')
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.show()





