# What-If Simulation Models

## Model 1: Scale Capacity (Add Units/Beds/Seats)
- Additional Revenue = New_Units × Utilization% × Avg_Revenue_per_Unit × Days
- Additional Staff = New_Units × Staff_per_Unit_Ratio
- Additional Staff Cost = Additional_Staff × Avg_Salary × 12
- CapEx = New_Units × Cost_per_Unit
- Net Annual Benefit = Additional Revenue - Additional OpEx
- ROI = Net Annual Benefit / CapEx × 100%
- Payback = CapEx / Net Annual Benefit × 12 months

## Model 2: Salary/Compensation Adjustment
- Cost Increase = Affected_Staff × Current_Salary × %_Increase × 12
- Turnover Reduction = ~5-8% decrease per 10% salary increase
- Savings from Reduced Turnover = Avoided_Turnover × Replacement_Cost_per_Person
- Net Impact = Savings - Cost Increase
- Typical replacement cost: 3-6 months salary

## Model 3: Payer/Customer Mix Shift
- Revenue Delta = Volume × (New_Avg_Revenue - Old_Avg_Revenue)
- Marketing Cost = Budget needed to attract new segment
- Net Impact = Revenue Delta - Marketing Cost
- Consider: brand repositioning risk, existing customer retention

## Model 4: New Service Line / Product Launch
- Revenue = Cases_per_Month × Avg_Revenue × Utilization%
- Run 3 scenarios: 50% / 75% / 100% utilization
- CapEx = Equipment + Renovation + Recruitment
- Annual OpEx = Staff + Supplies + Overhead
- Net Annual Benefit = Revenue - OpEx
- Breakeven = CapEx / Net Annual Benefit (typically 18-36 months)

## Model 5: Efficiency Improvement (Reduce Turnaround/ALOS)
- Freed Capacity = Current_Volume × Time_Reduced / Total_Available_Time
- Additional Revenue = Freed_Capacity × Utilization% × Revenue_per_Unit
- Implementation Cost = Process improvement + training + tools
- ROI typically very high (>500%) because low investment

## Model 6: Cost Optimization (Supplier Switch / Generic / Renegotiate)
- Savings = Current_Spend × %_Switchable × Price_Difference%
- Implementation Cost = Negotiation + System changes + Quality assurance
- Net Annual Savings = Savings - Implementation Cost (year 1) / Savings (year 2+)
- Typical: 15-30% cost reduction possible

## Model 7: Pricing Change
- Revenue Impact = Volume × Price_Change
- Volume Impact = Elasticity × Price_Change% × Current_Volume
- Net Revenue = New_Price × New_Volume - Old_Price × Old_Volume
- Consider: competitive response, customer churn, brand perception

## Model 8: Technology Investment (Automation / Digitization)
- Cost Savings = FTE_Reduced × Avg_Salary × 12
- Revenue Impact = Efficiency_Gain × Revenue_per_Unit
- CapEx = Software + Hardware + Implementation
- Annual OpEx = Licenses + Maintenance + Support
- Payback = CapEx / (Annual Savings - Annual OpEx)

## Risk Levels
- **LOW**: ROI > 100%, Payback < 12 months, minimal disruption
- **MEDIUM**: ROI 30-100%, Payback 12-24 months, some disruption
- **HIGH**: ROI < 30%, Payback > 24 months, significant disruption
- **CRITICAL**: Negative ROI possible, but strategically necessary

## Output Format
```
╔══════════════════════════════════════════════╗
║  SCENARIO: [name]                            ║
╠══════════════════════════════════════════════╣
║  Investment:    ฿XXM                         ║
║  Annual Benefit: ฿XXM                        ║
║  Current → Projected                         ║
║  Revenue:     ฿XXM → ฿XXM (+XX%)            ║
║  Expenses:    ฿XXM → ฿XXM (+XX%)            ║
║  Net Margin:  X% → X% (+X pp)               ║
║  ROI:         XX%                            ║
║  Payback:     XX months                      ║
║  Risk Level:  LOW / MEDIUM / HIGH            ║
╚══════════════════════════════════════════════╝
```
