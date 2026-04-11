# Financial Model Formulas & Calculations

## Revenue Models by Industry

### Healthcare (Hospital)
- OPD Revenue = OPD_Visits/Day × Operating_Days × Avg_Revenue/Visit × (1+Price_Esc)^(Year-1)
- IPD Revenue = Beds × Occupancy% × 365 × Avg_Revenue/Bed_Day × (1+Price_Esc)^(Year-1)
- ER Revenue = ER_Visits/Day × 365 × Avg_Revenue/Visit × (1+Price_Esc)^(Year-1)
- Surgery Revenue = Cases/Day × Operating_Days × Avg_Revenue/Case × (1+Price_Esc)^(Year-1)
- Dialysis Revenue = Stations × Sessions/Day × Operating_Days × Revenue/Session

### F&B (Restaurant)
- Revenue = Seats × Turnover/Day × Avg_Check × Operating_Days × (1+Growth)^Year
- Delivery Revenue = Orders/Day × Avg_Order × 365
- Catering Revenue = Events/Month × Avg_Event_Value × 12

### Real Estate
- Sales Revenue = Units × Avg_Price × Transfer_Rate/Year
- Rental Revenue = Leasable_Area × Occupancy% × Rental_Rate/sq.m. × 12
- Common Fee = Units_Sold × Fee/Unit × 12

### SaaS / Tech
- MRR = Subscribers × ARPU
- ARR = MRR × 12
- Revenue = ARR × (1 + Net_Revenue_Retention)^Year
- New MRR = New_Customers × ARPU
- Churned MRR = Existing × Churn_Rate × ARPU

## Cost Models

### Personnel Cost
- Base = Headcount × Avg_Monthly_Salary × 12
- Loaded = Base × (1 + SSF% + PF% + Bonus_Months/12)
- Thai SSF employer: 5% of salary (cap ฿750/month)
- Typical bonus: 1-3 months
- Annual escalation: 3-5%

### COGS / Supplies
- Healthcare: 18-25% of clinical revenue (drugs + supplies)
- F&B: 28-38% of revenue (food cost)
- SaaS: 15-25% of revenue (hosting + infrastructure)
- Real Estate: 60-75% of revenue (construction + land)

### Operating Expenses (as % of Revenue)
| Category | Healthcare | F&B | Real Estate | SaaS |
|----------|-----------|-----|-------------|------|
| Utilities | 3-5% | 5-8% | 2-4% | 1-3% |
| Maintenance | 2-4% | 2-3% | 1-2% | N/A |
| Admin | 3-5% | 3-5% | 3-5% | 5-10% |
| Marketing | 1-3% | 5-10% | 3-8% | 15-30% |
| Rent | N/A | 8-15% | N/A | 2-5% |

## Depreciation Schedule
| Asset | Useful Life | Annual Rate |
|-------|------------|-------------|
| Building | 20-30 years | 3.3-5% |
| Medical Equipment | 5-10 years | 10-20% |
| Kitchen Equipment | 5-8 years | 12.5-20% |
| IT / Software | 3-5 years | 20-33% |
| Furniture | 5-10 years | 10-20% |
| Vehicles | 5-7 years | 14-20% |

## Loan Amortization
- Monthly Payment = P × r(1+r)^n / ((1+r)^n - 1)
  where P=principal, r=monthly_rate, n=total_months
- Annual Debt Service = Monthly_Payment × 12
- Interest (Year Y) = Outstanding_Balance × Annual_Rate
- Principal Repayment = Annual_Payment - Interest

## Key Financial Metrics

### Profitability
- Gross Margin = (Revenue - COGS) / Revenue
- EBITDA = Operating_Income + Depreciation + Amortization
- EBITDA Margin = EBITDA / Revenue
- Net Margin = Net_Income / Revenue

### Returns
- ROI = Net_Benefit / Investment × 100%
- ROE = Net_Income / Equity
- ROA = Net_Income / Total_Assets
- IRR = rate where NPV = 0 (use Excel IRR function)
- NPV = Σ (CF_t / (1+r)^t) - Initial_Investment

### Liquidity & Coverage
- DSCR = EBITDA / Total_Debt_Service (must be > 1.2x)
- Current Ratio = Current_Assets / Current_Liabilities
- Burn Rate = Monthly_Cash_Outflow
- Runway = Cash_Balance / Burn_Rate (months)

### Unit Economics (SaaS/Subscription)
- CAC = Total_Marketing_Spend / New_Customers
- LTV = ARPU × Gross_Margin% × (1/Churn_Rate)
- LTV:CAC Ratio (target > 3:1)
- Payback Period = CAC / (ARPU × Gross_Margin%)

### Break-Even Analysis
- Break-Even Revenue = Fixed_Costs / (1 - Variable_Cost%)
- Break-Even Volume = Fixed_Costs / (Price - Variable_Cost_per_Unit)
- Break-Even Occupancy = Fixed_Costs / (Revenue_per_Bed_Day × 365 × Beds)
