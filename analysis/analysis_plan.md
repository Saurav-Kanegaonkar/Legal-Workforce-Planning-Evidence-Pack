# Analysis Plan

## Objective

Build a reproducible workforce planning evidence pack for a Legal organization that needs to understand capacity, attrition exposure, hiring aging, and workload-to-staffing risk before making staffing decisions.

## Questions

1. Which Legal areas have the largest demand-to-capacity gap?
2. Where do aged vacancies and critical backfills increase planning risk?
3. Which Legal areas show the highest attrition or stay-risk signals?
4. What recommendations are specific enough for leaders, HR partners, recruiting, and Legal operations to act on?
5. Are the source-style tables complete enough to trust for recurring workforce planning reporting?

## Data Generating Process

The project uses deterministic synthetic data because real Legal workforce, employee, vacancy, attrition, and workload data is confidential. The fields are shaped like operational extracts a Business Data Analyst could receive from HRIS, matter intake, recruiting, and planning systems.

## Method

- Generate five source-style CSV tables.
- Join demand, capacity, recruiting, and attrition signals by Legal area.
- Calculate capacity gap FTE, workload per FTE, open-role aging, annualized attrition, and a composite planning risk score.
- Produce CSV outputs for executive reporting, analyst QA, and owner-ready follow-up.
- Render evidence images that can be inspected without running the script.

## Quality Checks

- Unique employee IDs.
- Positive workload and forecast demand.
- Attrition event employee match back to roster.
- Nonnegative days-open values.
- Reasonableness check for extreme workload hour estimates.
