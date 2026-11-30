"""Small Streamlit viewer for the synthetic sample and user-provided observations."""
from pathlib import Path
import json
import pandas as pd
import streamlit as st
from promptly_research.market_watch import audit_observations
from promptly_research.tokenomics import simulate_costs
from promptly_research.funding_tracker import analyze_funding_rounds

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Applied AI Research Workbench", page_icon="🧪", layout="wide")
st.title("Applied AI Research Workbench")
st.caption("Evaluation evidence • token-cost scenarios • source-linked market observations")
st.warning("The market-observation fixture is fictional. Funding rows are selected public disclosures with source links. Price-watch content changes need manual verification and are not structured price observations.")

left, right = st.columns(2)
with left:
    st.subheader("Cost routing scenario")
    config = json.loads((ROOT / "config/rate_card.example.json").read_text(encoding="utf-8"))
    result = simulate_costs(config)
    st.metric("Illustrative routed cost", f"${result['routed_total_usd']:.4f}")
    st.metric("Illustrative savings vs baseline", f"{result['estimated_savings_pct']:.1f}%")
    st.caption("Arithmetic over invented example rates only; do not cite this as a provider benchmark.")
    st.json({"baseline_usd": result["baseline_premium_only_usd"], "routed_usd": result["routed_total_usd"],
             "cost_multiple": result["baseline_to_routed_cost_multiple"]})
with right:
    st.subheader("Market-observation audit")
    selected = st.radio("Dataset", ["Fictional demo rows", "Template (empty)"], horizontal=True)
    csv_path = ROOT / ("data/market_observations_demo.csv" if selected == "Fictional demo rows" else "data/market_observations_template.csv")
    df = pd.read_csv(csv_path)
    audit = audit_observations(csv_path)
    st.metric("Rows loaded", len(df))
    st.metric("Validation issues", len(audit["problems"]))
    if not df.empty:
        st.dataframe(df, width="stretch", hide_index=True)
        if audit["problems"]:
            st.warning("Resolve validation issues before plotting observations.")
        else:
            numeric = df.copy()
            numeric["value"] = pd.to_numeric(numeric["value"], errors="coerce")
            numeric["observed_at"] = pd.to_datetime(numeric["observed_at"], errors="coerce")
            numeric = numeric.dropna(subset=["value", "observed_at"])
            # Never aggregate different metrics, currencies, units or evidence types.
            group_keys = ["metric_type", "currency", "unit", "evidence_type"]
            for (metric, currency, unit, evidence), group in numeric.groupby(group_keys, sort=True):
                st.markdown(f"**{metric.replace('_', ' ').title()}**")
                st.caption(f"{currency} / {unit} | Evidence: {evidence}")
                group = group.sort_values("observed_at")
                if metric == "funding" or len(group) == 1:
                    st.dataframe(
                        group[["observed_at", "vendor", "value"]],
                        width="stretch", hide_index=True,
                    )
                else:
                    st.line_chart(
                        group, x="observed_at", y="value", color="vendor",
                    )
    else:
        st.info("No observations yet. Add verified, timestamped rows to this CSV before publishing market claims.")


st.divider()
st.subheader("Public AI funding intelligence — selected sourced rounds")
funding_path = ROOT / "data/verified_funding_rounds.csv"
funding = analyze_funding_rounds(funding_path)
funding_df = pd.DataFrame(funding["rounds"])
if funding["valid"] and not funding_df.empty:
    f1, f2, f3 = st.columns(3)
    f1.metric("Selected public rounds", str(funding["round_count"]))
    f2.metric("Disclosed sample total", f"${funding['reported_amount_usd_m_sample_total']:,.1f}M")
    f3.metric("Approximate INR equivalent", f"₹{funding['amount_inr_crore_approx_sample_total']:,.1f} Cr")
    st.caption("Selected, source-linked public disclosures only—not a market-wide funding total. INR uses the common reference rate dated 2026-10-22 for comparability, not transaction-date conversion.")
    heat = funding_df.pivot_table(index="vertical", columns="announced_year", values="amount_inr_crore_approx", aggfunc="sum", fill_value=0)
    st.markdown("**Funding heatmap (approx. ₹ crore, by selected vertical and announcement year)**")
    st.dataframe(heat.style.background_gradient(cmap="Blues").format("{:,.1f}"), width="stretch")
    st.dataframe(funding_df[["company", "announced_on", "round_type", "reported_amount_usd_m", "vertical", "source_url", "source_type"]], width="stretch", hide_index=True, column_config={"source_url": st.column_config.LinkColumn("Source", display_text="Open source")})
else:
    st.error("Funding sample failed validation; inspect data/verified_funding_rounds.csv before publishing results.")

st.divider()
st.subheader("Pricing-page change monitor")
watch_file = ROOT / "research-results/pricing_watch_report.json"
if watch_file.exists():
    try:
        watch = json.loads(watch_file.read_text(encoding="utf-8"))
        if watch.get("status") == "not_run":
            st.info("The live page monitor has not run yet. Run scripts/run_pricing_watch.py to establish page-content baselines.")
        else:
            rows = watch.get("results", [])
            policy_skips = sum(row.get("status") == "skipped_robots_or_policy" for row in rows)
            other_issues = max(0, watch.get("errors_or_skips", 0) - policy_skips)
            w1, w2, w3, w4 = st.columns(4)
            w1.metric("Configured sources", watch.get("source_count", 0))
            w2.metric("Changes needing review", watch.get("page_content_changed_review_required", 0))
            w3.metric("Policy skips", policy_skips)
            w4.metric("Other errors / skips", other_issues)
            st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
    except (OSError, json.JSONDecodeError):
        st.warning("Pricing-watch report could not be read.")
else:
    st.info("No pricing-watch report yet. Run scripts/run_pricing_watch.py if permitted.")
st.caption("Page-content changes are not automatically classified as price changes. Review source terms and each flagged page manually; the GitHub workflow is weekly, not real-time.")

st.divider()
st.subheader("Evaluation results")
results_file = ROOT / "research-results/demo_fixture_results.csv"
if results_file.exists():
    result_df = pd.read_csv(results_file)
    if result_df.empty:
        st.info("No evaluation records found.")
    elif "passed" not in result_df.columns:
        st.error("Evaluation results are missing the passed column.")
    else:
        # astype(bool) would treat a non-empty string such as "False" as True.
        flags = result_df["passed"].astype("string").str.strip().str.lower().map(
            {"true": True, "false": False, "1": True, "0": False}
        )
        if flags.isna().any():
            st.error("Invalid or missing pass flags. Regenerate the evaluation CSV.")
        else:
            total = len(flags)
            passed = int(flags.sum())
            c1, c2, c3 = st.columns(3)
            c1.metric("Demo fixture pass rate (not model quality)", f"{100 * passed / total:.1f}%")
            c2.metric("Passed fixtures", passed)
            c3.metric("Failed fixtures", total - passed)
            failures_only = st.checkbox("Show failed fixtures only")
            visible = result_df.loc[~flags.astype(bool)] if failures_only else result_df
            st.dataframe(visible, width="stretch", hide_index=True)
else:
    st.info("Run scripts/run_evaluation.py to generate row-level evaluation output.")

