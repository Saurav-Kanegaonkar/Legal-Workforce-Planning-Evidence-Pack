# Data Dictionary

## `data/workforce_roster.csv`

- `employee_id`: Synthetic employee key.
- `legal_area`: Legal function assignment.
- `role_level`: Workforce role level.
- `location`: Work location.
- `hire_date`: Synthetic hire date.
- `employment_status`: Active, leave, or notice status.
- `monthly_capacity_hours`: Planned monthly work capacity before leave.
- `planned_leave_hours`: Planned leave hours deducted from capacity.
- `critical_skill`: Primary skill family used for planning.

## `data/legal_workload_intake.csv`

- `matter_id`: Synthetic matter or request key.
- `month`: Intake month.
- `legal_area`: Legal function receiving the work.
- `matter_type`: Matter category.
- `priority`: Standard, priority, or urgent.
- `complexity`: Low, medium, or high.
- `estimated_hours`: Estimated Legal effort hours.
- `sla_days`: Expected service-level window.
- `outside_counsel_flag`: Whether outside counsel is expected.

## `data/vacancy_pipeline.csv`

- `requisition_id`: Synthetic requisition key.
- `legal_area`: Legal function requesting the role.
- `role_level`: Requested role level.
- `open_date`: Requisition open date.
- `target_start_date`: Planning target start date.
- `recruiting_stage`: Current recruiting stage.
- `days_open`: Days open as of the synthetic planning close.
- `backfill_or_growth`: Whether the role replaces capacity or adds capacity.
- `priority`: Planning priority.

## `data/attrition_and_mobility_events.csv`

- `event_id`: Synthetic workforce event key.
- `employee_id`: Employee tied to the event.
- `month`: Event month.
- `legal_area`: Legal area at the time of event.
- `event_type`: Stay-risk signal, internal move, promotion, or exit.
- `risk_score`: Synthetic retention-risk score.
- `primary_driver`: Primary event driver.
- `replacement_needed`: Whether the event creates a backfill need.

## `data/planning_forecast.csv`

- `month`: Planning month.
- `legal_area`: Legal function.
- `forecast_workload_hours`: Forecast Legal workload demand.
- `funded_fte_plan`: Funded FTE capacity plan.
- `planned_productivity_hours_per_fte`: Productivity assumption.
- `scenario`: Planning scenario label.
- `budgeted_open_roles`: Open roles expected in the plan.

## Generated Outputs

- `analysis/outputs/capacity_gap_by_area.csv`: Demand, capacity, gap FTE, workload per FTE, and outside-counsel rate by area.
- `analysis/outputs/open_role_aging_summary.csv`: Open roles, aged roles, and average days open by area.
- `analysis/outputs/attrition_risk_summary.csv`: Retention signal and attrition summary.
- `analysis/outputs/workforce_planning_scorecard.csv`: Combined scorecard and action recommendation.
- `analysis/outputs/monthly_workload_capacity_trend.csv`: Monthly demand, capacity, and gap by area.
- `analysis/outputs/data_quality_audit.csv`: Source data validation checks.
- `analysis/outputs/recommendation_queue.csv`: Top planning actions for stakeholder review.
