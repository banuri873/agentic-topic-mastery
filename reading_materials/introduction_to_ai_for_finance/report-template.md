# Financial Analysis Report

> **How this file is used**
> This is the `report-template.md` that the `finance-report-analyzer` skill fills in
> (see the skill step *"Output using report-template.md format"*). The numbers below are a
> **worked example** generated from the `company_financials.xlsx` data used in this unit — use it
> as the expected output for the Claude Code hands-on.

**Source file:** `company_financials.xlsx`
**Period covered:** FY2023 – FY2024 (8 quarters)
**Currency:** ₹ Crore (Cr)

---

## 1. Headline Summary — 2023 vs 2024

| Metric             | 2023      | 2024      | YoY Change |
| ------------------ | --------- | --------- | ---------- |
| Revenue            | ₹207.9 Cr | ₹281.5 Cr | **+35.4%** |
| Operating Expenses | ₹145.2 Cr | ₹183.1 Cr | +26.1%     |
| Net Profit         | ₹62.7 Cr  | ₹98.4 Cr  | **+56.9%** |

**Takeaway:** Revenue grew 35.4% year-over-year while net profit grew faster (+56.9%), meaning the
company converted more of each rupee of revenue into profit in 2024 than in 2023.

---

## 2. Quarter-over-Quarter Revenue Growth

Growth is measured against the immediately preceding quarter. *Q1 2023 is the baseline.*

| Quarter | Revenue (₹ Cr) | QoQ Growth |
| ------- | -------------- | ---------- |
| 2023 Q1 | 45.2           | —          |
| 2023 Q2 | 52.8           | +16.8%     |
| 2023 Q3 | 48.6           | −8.0%      |
| 2023 Q4 | 61.3           | +26.1%     |
| 2024 Q1 | 58.7           | −4.2%      |
| 2024 Q2 | 67.4           | +14.8%     |
| 2024 Q3 | 71.9           | +6.7%      |
| 2024 Q4 | 83.5           | +16.1%     |

**Takeaway:** Growth is seasonal — Q3 dips both years, while Q4 is consistently the strongest quarter.

---

## 3. Best & Worst Quarters by Profit Margin

Profit margin = Net Profit ÷ Revenue.

| Quarter | Net Profit (₹ Cr) | Revenue (₹ Cr) | Profit Margin |
| ------- | ----------------- | -------------- | ------------- |
| 2023 Q1 | 13.1              | 45.2           | 29.0%         |
| 2023 Q2 | 16.4              | 52.8           | 31.1%         |
| 2023 Q3 | 13.4              | 48.6           | 27.6%         |
| 2023 Q4 | 19.8              | 61.3           | 32.3%         |
| 2024 Q1 | 18.9              | 58.7           | 32.2%         |
| 2024 Q2 | 23.2              | 67.4           | 34.4%         |
| 2024 Q3 | 25.1              | 71.9           | 34.9%         |
| 2024 Q4 | 31.2              | 83.5           | 37.4%         |

- 🟢 **Best quarter:** **2024 Q4 — 37.4%**
- 🔴 **Worst quarter:** **2023 Q3 — 27.6%**

**Takeaway:** Profit margin improved steadily across the period, from a low of 27.6% (2023 Q3) to a
high of 37.4% (2024 Q4) — a sign of improving operating efficiency.

---
