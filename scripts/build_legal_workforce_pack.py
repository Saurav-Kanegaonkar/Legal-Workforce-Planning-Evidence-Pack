from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "analysis" / "outputs"
IMAGES = ROOT / "docs" / "images"


def month_range() -> pd.DatetimeIndex:
    return pd.date_range("2026-01-01", periods=12, freq="MS")


def write_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def generate_roster(rng: np.random.Generator) -> pd.DataFrame:
    areas = ["Contracts", "Litigation", "Privacy", "Employment", "Regulatory", "IP"]
    role_levels = ["Analyst", "Paralegal", "Counsel", "Senior Counsel", "Manager"]
    locations = ["Eagan MN", "Chicago IL", "Dallas TX", "Remote US"]
    rows = []
    for idx in range(96):
        area = rng.choice(areas, p=[0.22, 0.19, 0.16, 0.15, 0.16, 0.12])
        level = rng.choice(role_levels, p=[0.18, 0.24, 0.30, 0.20, 0.08])
        status = rng.choice(["Active", "Active", "Active", "Leave", "Notice"], p=[0.70, 0.11, 0.08, 0.07, 0.04])
        base_capacity = {
            "Analyst": 132,
            "Paralegal": 138,
            "Counsel": 126,
            "Senior Counsel": 118,
            "Manager": 105,
        }[level]
        rows.append(
            {
                "employee_id": f"E{idx + 1:04d}",
                "legal_area": area,
                "role_level": level,
                "location": rng.choice(locations, p=[0.48, 0.20, 0.17, 0.15]),
                "hire_date": (pd.Timestamp("2016-01-01") + pd.to_timedelta(int(rng.integers(0, 3600)), unit="D")).date().isoformat(),
                "employment_status": status,
                "monthly_capacity_hours": max(70, int(rng.normal(base_capacity, 13))),
                "planned_leave_hours": int(max(0, rng.normal(9, 7))) if status != "Notice" else int(max(0, rng.normal(16, 6))),
                "critical_skill": rng.choice(["Matter intake", "Contract lifecycle", "eDiscovery", "Privacy review", "Employment counsel", "Regulatory filing"]),
            }
        )
    return pd.DataFrame(rows)


def generate_workload(rng: np.random.Generator) -> pd.DataFrame:
    area_types = {
        "Contracts": ["MSA review", "Vendor amendment", "NDA", "Procurement escalation"],
        "Litigation": ["Discovery request", "Hold notice", "Outside counsel review", "Claims assessment"],
        "Privacy": ["DPIA", "Data subject request", "Vendor privacy review", "Incident review"],
        "Employment": ["Policy review", "Employee relations", "Investigation support", "Training review"],
        "Regulatory": ["Filing", "Exam response", "Policy attestation", "License renewal"],
        "IP": ["Trademark search", "Patent docket", "Licensing request", "Portfolio review"],
    }
    rows = []
    case_id = 1
    for month in month_range():
        seasonal = 1 + (0.16 if month.month in [3, 6, 9, 12] else 0) + (0.08 if month.month in [10, 11] else 0)
        for area, matter_types in area_types.items():
            base = {"Contracts": 260, "Litigation": 190, "Privacy": 165, "Employment": 135, "Regulatory": 150, "IP": 90}[area]
            volume = int(rng.normal(base * seasonal, base * 0.08))
            for _ in range(max(30, volume)):
                complexity = rng.choice(["Low", "Medium", "High"], p=[0.48, 0.38, 0.14])
                hours = {
                    "Low": rng.normal(8.0, 2.0),
                    "Medium": rng.normal(18.0, 4.2),
                    "High": rng.normal(38.0, 8.5),
                }[complexity]
                rows.append(
                    {
                        "matter_id": f"M{case_id:05d}",
                        "month": month.date().isoformat(),
                        "legal_area": area,
                        "matter_type": rng.choice(matter_types),
                        "priority": rng.choice(["Standard", "Priority", "Urgent"], p=[0.70, 0.22, 0.08]),
                        "complexity": complexity,
                        "estimated_hours": round(max(1.5, hours), 1),
                        "sla_days": int(rng.choice([3, 5, 10, 15, 20], p=[0.11, 0.26, 0.36, 0.20, 0.07])),
                        "outside_counsel_flag": bool(rng.random() < (0.24 if complexity == "High" else 0.06)),
                    }
                )
                case_id += 1
    return pd.DataFrame(rows)


def generate_vacancies(rng: np.random.Generator) -> pd.DataFrame:
    areas = ["Contracts", "Litigation", "Privacy", "Employment", "Regulatory", "IP"]
    stages = ["Intake", "Sourcing", "HM screen", "Interview", "Offer", "On hold", "Filled"]
    rows = []
    for idx in range(168):
        area = rng.choice(areas, p=[0.21, 0.20, 0.18, 0.12, 0.17, 0.12])
        open_date = pd.Timestamp("2025-11-01") + pd.to_timedelta(int(rng.integers(0, 420)), unit="D")
        status = rng.choice(stages, p=[0.09, 0.21, 0.18, 0.17, 0.08, 0.07, 0.20])
        days_open = int((pd.Timestamp("2026-12-31") - open_date).days)
        if status == "Filled":
            days_open = int(rng.integers(28, 96))
        rows.append(
            {
                "requisition_id": f"REQ{idx + 1:04d}",
                "legal_area": area,
                "role_level": rng.choice(["Paralegal", "Counsel", "Senior Counsel", "Analyst"], p=[0.32, 0.38, 0.18, 0.12]),
                "open_date": open_date.date().isoformat(),
                "target_start_date": (open_date + pd.to_timedelta(int(rng.integers(45, 110)), unit="D")).date().isoformat(),
                "recruiting_stage": status,
                "days_open": max(8, days_open),
                "backfill_or_growth": rng.choice(["Backfill", "Growth"], p=[0.64, 0.36]),
                "priority": rng.choice(["Standard", "High", "Critical"], p=[0.54, 0.34, 0.12]),
            }
        )
    return pd.DataFrame(rows)


def generate_events(rng: np.random.Generator, roster: pd.DataFrame) -> pd.DataFrame:
    months = month_range()
    rows = []
    event_id = 1
    for _, employee in roster.iterrows():
        risk_score = rng.beta(2.2, 5.5)
        if employee["employment_status"] == "Notice":
            risk_score = min(0.98, risk_score + 0.42)
        for month in months:
            if rng.random() < 0.14:
                event_type = rng.choice(["stay_risk_signal", "internal_move", "promotion", "exit"], p=[0.55, 0.19, 0.18, 0.08])
                if employee["employment_status"] == "Notice" and rng.random() < 0.30:
                    event_type = "exit"
                rows.append(
                    {
                        "event_id": f"EV{event_id:05d}",
                        "employee_id": employee["employee_id"],
                        "month": month.date().isoformat(),
                        "legal_area": employee["legal_area"],
                        "event_type": event_type,
                        "risk_score": round(float(min(0.99, risk_score + rng.normal(0, 0.09))), 3),
                        "primary_driver": rng.choice(["workload", "manager_change", "compensation", "career_path", "commute", "role_fit"]),
                        "replacement_needed": event_type == "exit" or (event_type == "internal_move" and rng.random() < 0.42),
                    }
                )
                event_id += 1
    return pd.DataFrame(rows)


def generate_forecast(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for month in month_range():
        for area in ["Contracts", "Litigation", "Privacy", "Employment", "Regulatory", "IP"]:
            funded_fte = {
                "Contracts": 45,
                "Litigation": 39,
                "Privacy": 31,
                "Employment": 28,
                "Regulatory": 30,
                "IP": 21,
            }[area] + rng.normal(0, 1.2)
            demand = {
                "Contracts": 5600,
                "Litigation": 4400,
                "Privacy": 3600,
                "Employment": 2800,
                "Regulatory": 3350,
                "IP": 1900,
            }[area] * (1 + 0.08 * np.sin(month.month / 12 * 2 * np.pi)) * rng.normal(1, 0.035)
            rows.append(
                {
                    "month": month.date().isoformat(),
                    "legal_area": area,
                    "forecast_workload_hours": round(max(1200, demand), 1),
                    "funded_fte_plan": round(max(10, funded_fte), 1),
                    "planned_productivity_hours_per_fte": round(rng.normal(121, 5), 1),
                    "scenario": rng.choice(["base", "base", "base", "surge", "efficiency"]),
                    "budgeted_open_roles": int(max(0, rng.normal(3.5, 1.7))),
                }
            )
    return pd.DataFrame(rows)


def analyze(roster: pd.DataFrame, workload: pd.DataFrame, vacancies: pd.DataFrame, events: pd.DataFrame, forecast: pd.DataFrame) -> dict:
    active_roster = roster[roster["employment_status"].isin(["Active", "Leave", "Notice"])].copy()
    capacity = active_roster.assign(
        net_capacity_hours=lambda d: d["monthly_capacity_hours"] - d["planned_leave_hours"]
    ).groupby("legal_area", as_index=False).agg(
        active_fte=("employee_id", "nunique"),
        monthly_capacity_hours=("net_capacity_hours", "sum"),
    )
    workload_summary = workload.groupby("legal_area", as_index=False).agg(
        matters=("matter_id", "nunique"),
        annual_demand_hours=("estimated_hours", "sum"),
        outside_counsel_rate=("outside_counsel_flag", "mean"),
    )
    capacity_gap = workload_summary.merge(capacity, on="legal_area")
    capacity_gap["annual_capacity_hours"] = capacity_gap["monthly_capacity_hours"] * 12
    capacity_gap["capacity_gap_hours"] = capacity_gap["annual_demand_hours"] - capacity_gap["annual_capacity_hours"]
    capacity_gap["capacity_gap_fte"] = capacity_gap["capacity_gap_hours"] / 1440
    capacity_gap["workload_per_fte"] = capacity_gap["annual_demand_hours"] / capacity_gap["active_fte"]
    capacity_gap["outside_counsel_rate"] = capacity_gap["outside_counsel_rate"].round(3)
    capacity_gap = capacity_gap.sort_values("capacity_gap_fte", ascending=False)

    open_reqs = vacancies[vacancies["recruiting_stage"] != "Filled"].copy()
    vacancy_summary = open_reqs.groupby("legal_area", as_index=False).agg(
        open_roles=("requisition_id", "nunique"),
        aged_open_roles=("days_open", lambda s: int((s > 75).sum())),
        avg_days_open=("days_open", "mean"),
        critical_roles=("priority", lambda s: int((s == "Critical").sum())),
    )
    vacancy_summary["avg_days_open"] = vacancy_summary["avg_days_open"].round(1)

    exits = events[events["event_type"] == "exit"].groupby("legal_area", as_index=False).agg(exits=("event_id", "count"))
    risk = events[events["event_type"].isin(["stay_risk_signal", "exit"])].groupby("legal_area", as_index=False).agg(
        avg_risk_score=("risk_score", "mean"),
        high_risk_events=("risk_score", lambda s: int((s >= 0.62).sum())),
    )
    risk = risk.merge(exits, on="legal_area", how="left").fillna({"exits": 0})
    risk["annualized_attrition_rate"] = risk["exits"] / capacity.set_index("legal_area").loc[risk["legal_area"], "active_fte"].to_numpy()
    risk["avg_risk_score"] = risk["avg_risk_score"].round(3)
    risk["annualized_attrition_rate"] = risk["annualized_attrition_rate"].round(3)

    planning = capacity_gap.merge(vacancy_summary, on="legal_area", how="left").merge(risk, on="legal_area", how="left")
    planning = planning.fillna({"open_roles": 0, "aged_open_roles": 0, "avg_days_open": 0, "critical_roles": 0, "avg_risk_score": 0, "high_risk_events": 0, "exits": 0, "annualized_attrition_rate": 0})
    planning["planning_risk_score"] = (
        planning["capacity_gap_fte"].clip(lower=0) * 12
        + planning["aged_open_roles"] * 5
        + planning["critical_roles"] * 4
        + planning["annualized_attrition_rate"] * 60
        + planning["outside_counsel_rate"] * 18
    ).round(1)
    planning["recommended_action"] = np.select(
        [
            planning["capacity_gap_fte"] >= 6,
            planning["aged_open_roles"] >= 5,
            planning["annualized_attrition_rate"] >= 0.16,
        ],
        [
            "Rebalance matter intake and approve near-term contractor coverage",
            "Escalate aged requisitions with weekly hiring-manager unblock review",
            "Run retention interviews and backfill planning for critical skills",
        ],
        default="Maintain monthly watchlist and update forecast assumptions",
    )
    planning = planning.sort_values("planning_risk_score", ascending=False)

    monthly = workload.assign(month=pd.to_datetime(workload["month"]).dt.to_period("M").astype(str)).groupby(["month", "legal_area"], as_index=False).agg(demand_hours=("estimated_hours", "sum"))
    monthly_capacity = capacity[["legal_area", "monthly_capacity_hours"]]
    trend = monthly.merge(monthly_capacity, on="legal_area")
    trend["gap_hours"] = trend["demand_hours"] - trend["monthly_capacity_hours"]

    data_quality = pd.DataFrame(
        [
            {"check_name": "roster_employee_id_unique", "table_name": "workforce_roster", "failed_rows": int(roster["employee_id"].duplicated().sum()), "severity": "high"},
            {"check_name": "workload_has_area", "table_name": "legal_workload_intake", "failed_rows": int(workload["legal_area"].isna().sum()), "severity": "high"},
            {"check_name": "vacancy_days_open_nonnegative", "table_name": "vacancy_pipeline", "failed_rows": int((vacancies["days_open"] < 0).sum()), "severity": "medium"},
            {"check_name": "forecast_positive_demand", "table_name": "planning_forecast", "failed_rows": int((forecast["forecast_workload_hours"] <= 0).sum()), "severity": "high"},
            {"check_name": "event_employee_match", "table_name": "attrition_and_mobility_events", "failed_rows": int((~events["employee_id"].isin(roster["employee_id"])).sum()), "severity": "high"},
            {"check_name": "workload_estimated_hours_reasonable", "table_name": "legal_workload_intake", "failed_rows": int((workload["estimated_hours"] > 55).sum()), "severity": "medium"},
        ]
    )

    recs = planning[["legal_area", "planning_risk_score", "capacity_gap_fte", "aged_open_roles", "annualized_attrition_rate", "recommended_action"]].head(6)

    write_csv(capacity_gap.round(2), OUTPUTS / "capacity_gap_by_area.csv")
    write_csv(vacancy_summary, OUTPUTS / "open_role_aging_summary.csv")
    write_csv(risk, OUTPUTS / "attrition_risk_summary.csv")
    write_csv(planning.round(2), OUTPUTS / "workforce_planning_scorecard.csv")
    write_csv(trend.round(2), OUTPUTS / "monthly_workload_capacity_trend.csv")
    write_csv(data_quality, OUTPUTS / "data_quality_audit.csv")
    write_csv(recs.round(2), OUTPUTS / "recommendation_queue.csv")

    metrics = {
        "total_source_rows": int(len(roster) + len(workload) + len(vacancies) + len(events) + len(forecast)),
        "source_tables": 5,
        "legal_areas": int(roster["legal_area"].nunique()),
        "active_fte": int(capacity["active_fte"].sum()),
        "annual_matters": int(workload["matter_id"].nunique()),
        "open_roles": int(open_reqs["requisition_id"].nunique()),
        "aged_open_roles": int((open_reqs["days_open"] > 75).sum()),
        "highest_gap_area": str(capacity_gap.iloc[0]["legal_area"]),
        "highest_gap_fte": round(float(capacity_gap.iloc[0]["capacity_gap_fte"]), 1),
        "top_risk_area": str(planning.iloc[0]["legal_area"]),
        "top_risk_score": round(float(planning.iloc[0]["planning_risk_score"]), 1),
        "average_days_open": round(float(open_reqs["days_open"].mean()), 1),
        "high_risk_events": int(risk["high_risk_events"].sum()),
        "data_quality_failed_rows": int(data_quality["failed_rows"].sum()),
    }
    (OUTPUTS / "metrics_snapshot.json").write_text(json.dumps(metrics, indent=2) + "\n")
    return metrics


def render_images() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.titlesize": 14,
            "axes.labelsize": 10,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
        }
    )
    capacity = pd.read_csv(OUTPUTS / "capacity_gap_by_area.csv")
    planning = pd.read_csv(OUTPUTS / "workforce_planning_scorecard.csv")
    trend = pd.read_csv(OUTPUTS / "monthly_workload_capacity_trend.csv")
    recs = pd.read_csv(OUTPUTS / "recommendation_queue.csv")

    colors = ["#b91c1c" if value > 0 else "#0f766e" for value in capacity["capacity_gap_fte"]]
    fig, ax = plt.subplots(figsize=(10, 5.8))
    ax.barh(capacity["legal_area"], capacity["capacity_gap_fte"], color=colors)
    ax.axvline(0, color="#475569", linewidth=1)
    ax.set_title("Capacity Gap by Legal Area")
    ax.set_xlabel("Estimated FTE gap from annual demand and net capacity")
    ax.invert_yaxis()
    for y, value in enumerate(capacity["capacity_gap_fte"]):
        ax.text(value + (0.2 if value >= 0 else -0.2), y, f"{value:.1f}", va="center", ha="left" if value >= 0 else "right")
    fig.tight_layout()
    fig.savefig(IMAGES / "capacity_gap_by_legal_area.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5.8))
    scatter = ax.scatter(
        planning["avg_days_open"],
        planning["annualized_attrition_rate"] * 100,
        s=(planning["capacity_gap_fte"].clip(lower=0) + 2) * 70,
        c=planning["planning_risk_score"],
        cmap="viridis",
        alpha=0.82,
        edgecolor="#0f172a",
        linewidth=0.7,
    )
    for _, row in planning.iterrows():
        ax.text(row["avg_days_open"] + 1.2, row["annualized_attrition_rate"] * 100, row["legal_area"], fontsize=9)
    ax.set_title("Hiring Aging and Attrition Risk")
    ax.set_xlabel("Average days open for unfilled roles")
    ax.set_ylabel("Annualized attrition rate")
    cbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label("Planning risk score")
    fig.tight_layout()
    fig.savefig(IMAGES / "attrition_hiring_risk_map.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 6))
    pivot = trend.pivot(index="month", columns="legal_area", values="gap_hours").fillna(0)
    for col in pivot.columns:
        ax.plot(pivot.index, pivot[col], marker="o", linewidth=2, label=col)
    ax.axhline(0, color="#475569", linewidth=1)
    ax.set_title("Monthly Workload-to-Capacity Gap Trend")
    ax.set_ylabel("Gap hours")
    ax.set_xlabel("Month")
    ax.tick_params(axis="x", rotation=45)
    ax.legend(ncol=3, frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(IMAGES / "workload_capacity_trend.png", dpi=180)
    plt.close(fig)

    table = recs.copy()
    table["capacity_gap_fte"] = table["capacity_gap_fte"].map(lambda x: f"{x:.1f}")
    table["annualized_attrition_rate"] = (table["annualized_attrition_rate"] * 100).map(lambda x: f"{x:.1f}%")
    table = table.rename(
        columns={
            "legal_area": "Legal area",
            "planning_risk_score": "Risk",
            "capacity_gap_fte": "Gap FTE",
            "aged_open_roles": "Aged roles",
            "annualized_attrition_rate": "Attrition",
            "recommended_action": "Recommended action",
        }
    )
    fig, ax = plt.subplots(figsize=(13, 4.8))
    ax.axis("off")
    tbl = ax.table(cellText=table.values, colLabels=table.columns, loc="center", cellLoc="left", colLoc="left")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.5)
    tbl.scale(1, 1.7)
    for (row, col), cell in tbl.get_celld().items():
        cell.set_edgecolor("#cbd5e1")
        if row == 0:
            cell.set_facecolor("#1f2937")
            cell.set_text_props(color="white", weight="bold")
        elif row % 2 == 0:
            cell.set_facecolor("#f8fafc")
    ax.set_title("Owner-Ready Workforce Planning Recommendation Queue", loc="left", pad=16, fontsize=14, weight="bold")
    fig.tight_layout()
    fig.savefig(IMAGES / "recommendation_queue.png", dpi=180)
    plt.close(fig)


def main() -> None:
    for path in [DATA, OUTPUTS, IMAGES]:
        path.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    roster = generate_roster(rng)
    workload = generate_workload(rng)
    vacancies = generate_vacancies(rng)
    events = generate_events(rng, roster)
    forecast = generate_forecast(rng)

    write_csv(roster, DATA / "workforce_roster.csv")
    write_csv(workload, DATA / "legal_workload_intake.csv")
    write_csv(vacancies, DATA / "vacancy_pipeline.csv")
    write_csv(events, DATA / "attrition_and_mobility_events.csv")
    write_csv(forecast, DATA / "planning_forecast.csv")

    metrics = analyze(roster, workload, vacancies, events, forecast)
    render_images()
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
