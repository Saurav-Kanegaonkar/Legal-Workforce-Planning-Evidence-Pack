# Legal Workforce Planning Evidence Pack

## Motivation

Legal workforce planning breaks down when headcount, workload, vacancies, attrition signals, and reporting checks sit in separate files. A leader may know that matter intake is rising, HR may know that requisitions are aging, and Legal operations may know that outside-counsel usage is climbing, but the planning decision needs one joined view of supply, demand, risk, and action.

This project builds that joined view as a reproducible evidence pack for a Legal organization planning cycle.

## What this project is

This is a data-backed analytics workbench using deterministic synthetic HR and Legal operations data. It turns five source-style CSV tables into planning scorecards, SQL checks, executive findings, and rendered evidence images that can be inspected without running the code.

It is designed for a Business Data Analyst workflow: understand stakeholder questions, validate source data, define planning metrics, generate recurring outputs, and translate findings into specific recommendations.

## Why this problem matters

Strategic workforce planning is not only a headcount exercise. Legal leaders need to decide where to add capacity, where to accelerate hiring, where to reduce demand pressure, and where attrition risk could create service gaps. Those decisions require metrics that connect workload-to-staffing ratios, open-role aging, capacity gaps, and retention signals.

## Data or evidence used

The repository generates 13,169 synthetic source rows across five source-style tables:

- `workforce_roster.csv`
- `legal_workload_intake.csv`
- `vacancy_pipeline.csv`
- `attrition_and_mobility_events.csv`
- `planning_forecast.csv`

The data is synthetic because real Legal workforce, HRIS, recruiting, attrition, and matter-intake data is private. The fields are modeled after the kind of extracts a workforce planning analyst could receive from HR, recruiting, Legal operations, and planning systems.

## How the project works

The reproducible script in `scripts/build_legal_workforce_pack.py`:

1. Generates deterministic source-style workforce and Legal operations data.
2. Calculates net capacity, annual demand, capacity gap FTE, workload per FTE, open-role aging, attrition signals, and outside-counsel dependence.
3. Produces a combined workforce planning scorecard and owner-ready recommendation queue.
4. Writes SQL-ready validation checks in `analysis/sql_checks.sql`.
5. Renders evidence images under `docs/images/`.

## Outputs or views

### Capacity Gap by Legal Area

![Capacity gap by Legal area](docs/images/capacity_gap_by_legal_area.png)

This view shows where annual demand exceeds net staffing capacity. Contracts has the largest modeled capacity gap at 17.1 FTE, followed by Employment and Privacy.

### Hiring Aging and Attrition Risk

![Hiring aging and attrition risk map](docs/images/attrition_hiring_risk_map.png)

This view combines average days open, annualized attrition rate, capacity gap size, and planning risk score. It separates areas needing demand/capacity action from areas where vacancy aging is the primary problem.

### Workload-to-Capacity Trend

![Workload capacity trend](docs/images/workload_capacity_trend.png)

The monthly trend helps planning teams see whether gaps are persistent or seasonal. This matters because quarter-end workload spikes should be handled differently from structural understaffing.

### Recommendation Queue

![Recommendation queue](docs/images/recommendation_queue.png)

The recommendation queue converts the scorecard into planning actions for Legal leadership, HR business partners, recruiting partners, and Legal operations.

## What the analysis says

- The pack reviews 12,676 modeled Legal matters across six Legal areas.
- The top planning risk area is Contracts, with a 300.5 composite risk score.
- Contracts shows the largest estimated capacity gap at 17.1 FTE.
- The open pipeline includes 136 unfilled requisitions, with 111 above the 75-day aging threshold.
- The average open requisition age is 216.3 days in the synthetic planning snapshot.
- The data quality audit flags 43 moderate reasonableness exceptions and no key-integrity failures.

## Recommendations

1. Prioritize Contracts for near-term capacity relief because it combines the largest FTE gap with a high planning risk score.
2. Pair Privacy and Employment hiring reviews with workload triage because both areas show material capacity gaps and aged requisitions.
3. Use the aged-open-role queue as a weekly unblock artifact for Legal leadership, HR business partners, and recruiting.
4. Keep attrition signals in the planning score, but interpret them with capacity and vacancy context rather than as a standalone retention list.
5. Run the SQL checks before publishing each monthly report so workforce planning decisions are not driven by stale or unmapped source records.

## Repository structure

```text
.
├── README.md
├── STATUS.md
├── data_dictionary.md
├── project_discovery_brief.md
├── requirements.txt
├── data/
├── analysis/
│   ├── analysis_plan.md
│   ├── executive_findings.md
│   ├── sql_checks.sql
│   └── outputs/
├── docs/
│   └── images/
└── scripts/
    └── build_legal_workforce_pack.py
```

## How to run or inspect

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_legal_workforce_pack.py
```

Then inspect:

- `analysis/outputs/workforce_planning_scorecard.csv`
- `analysis/outputs/recommendation_queue.csv`
- `analysis/executive_findings.md`
- `docs/images/`

## Caveats and limitations

The data is synthetic and intentionally does not represent Collabera, any Collabera client, or any real Legal organization. The analysis demonstrates a planning workflow, metric layer, and reporting artifact structure; it does not claim production deployment, real employee records, or real workforce outcomes.
