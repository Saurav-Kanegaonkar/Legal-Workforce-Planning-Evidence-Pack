# Project Discovery Brief

## JD Pain Point

The role asks for workforce data analysis and reports that support strategic workforce planning in a Legal organization. The business problem is not simply charting headcount. Leaders need to see where workload demand, staffing supply, attrition exposure, vacancy aging, and reporting quality combine into planning risk.

## Stakeholder Map

- Legal leadership: needs capacity, risk, and investment tradeoffs.
- HR business partners: need retention signals and workforce movement context.
- Recruiting partners: need aged requisition and critical role prioritization.
- Legal operations: needs matter intake and workload-to-staffing ratios.
- Finance/workforce planning: needs funded FTE assumptions and scenario-ready outputs.

## Decision Supported

The artifact supports a monthly Legal workforce planning review: where to rebalance work, where to accelerate hiring, where to run retention interventions, and what metrics should be monitored after action.

## Artifact Type Decision

Selected: data-backed analytics workbench and evidence pack. This is strongest because the JD is reporting and workforce-analysis heavy, and the clearest signal is a reproducible source-data-to-findings workflow.

Rejected alternatives:

- Web dashboard: unnecessary for the JD and risks overemphasizing UI over workforce planning reasoning.
- Generic HR analytics notebook: less recruiter-readable and weaker as a GitHub portfolio artifact.
- Written-only strategy memo: would not show data handling, SQL checks, or report production.

## Data Plan

The project uses deterministic synthetic data. Public data does not expose Legal organization headcount, employee status, attrition signals, requisition aging, and matter workload at the same grain. Synthetic data is documented and intentionally source-style so the analysis can be inspected without implying access to private workforce records.

## Assumptions

- Legal workload can be estimated as matter counts multiplied by effort hours.
- Net capacity equals planned monthly capacity minus planned leave.
- Open roles older than 75 days carry planning risk.
- Attrition risk should be interpreted with workload pressure and vacancy context.
- The project does not claim to represent Collabera, Collabera clients, or any real Legal department.
