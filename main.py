#!/usr/bin/env python3
"""
SPV Financing Suitability Analyzer
===================================
Identifies companies suitable for off-balance-sheet SPV financing
using the structure from the $35B Anthropic / Google TPU / Blackstone deal:

    Capital Providers (Apollo, Blackstone)
          ↓ debt
    Special Purpose Vehicle (SPV)
          ↓ owns assets
    Asset Pool (Google TPUs)
          ↓ lease
    Lessee / Operator (Anthropic)
          ↑ backstop guarantee
    Strategic Guarantor (Broadcom)
          ↓ tranched debt
    Institutional Investors (insurance, pension, asset managers)

Usage:
    python main.py                              # global sample companies
    python main.py --region europe              # European utilities/infra
    python main.py --region europe-dc           # European data centres & telecom towers
    python main.py --region asia-dc             # Asian data centres & telecom towers
    python main.py --region all                 # all datasets combined
    python main.py --company "NEXTDC"           # single company detail
    python main.py --html report.html           # save HTML report
    python main.py --threshold 60               # only show score >= 60
    python main.py --custom                     # enter your own company data
"""

import argparse
import sys
from pathlib import Path

from spv_analyzer.sample_companies import SAMPLE_COMPANIES
from spv_analyzer.european_companies import EUROPEAN_COMPANIES
from spv_analyzer.europe_dc_telecom import EUROPE_DC_TELECOM
from spv_analyzer.asia_dc_telecom import ASIA_DC_TELECOM
from spv_analyzer.scoring import analyze_company
from spv_analyzer.report import (
    print_summary_table,
    print_detailed_report,
    generate_html_report,
)
from spv_analyzer.models import (
    Company,
    FinancialMetrics,
    OperationalProfile,
    AssetType,
    CreditRating,
)


def run_custom_input() -> Company:
    """Interactive prompt to enter a custom company for analysis."""
    print("\n  === Custom Company Input ===\n")

    name = input("  Company name: ").strip()
    ticker = input("  Ticker (leave blank if private): ").strip() or None
    description = input("  One-line description: ").strip()
    industry = input("  Industry: ").strip()

    print("\n  --- Financial Metrics ---")
    rev = float(input("  Annual revenue ($M): "))
    rev_growth = float(input("  YoY revenue growth (%): "))
    rev_cagr = float(input("  3-year revenue CAGR (%): "))
    ebitda_m = float(input("  EBITDA margin (%): "))
    ebitda_avg = float(input("  3-year average EBITDA margin (%): "))
    fcf = float(input("  Free cash flow ($M, negative if burning): "))
    rec_rev = float(input("  Recurring/contracted revenue (%): "))
    total_debt = float(input("  Total debt ($M): "))
    total_assets = float(input("  Total assets ($M): "))
    equity = float(input("  Total equity ($M): "))
    net_debt = float(input("  Net debt ($M, negative = net cash): "))
    capex = float(input("  Annual CapEx ($M): "))
    capex_rev_pct = float(input("  CapEx as % of revenue: "))
    asset_pool = float(input("  Asset value to SPV-finance ($M): "))
    nd_ebitda = float(input("  Net Debt / EBITDA (0 if no debt): "))
    icr = float(input("  Interest coverage ratio (0 if no debt): "))
    de = float(input("  Debt / Equity ratio: "))
    top_cust = float(input("  Top customer revenue concentration (%): "))
    lt_contract = float(input("  Long-term contracted revenue (%): "))

    print("\n  Credit rating? Options:")
    for i, r in enumerate(CreditRating, 1):
        print(f"    {i}. {r.label}")
    rating_idx = int(input("  Enter number: ")) - 1
    rating = list(CreditRating)[rating_idx]
    ig_aspiration = input("  Management targets investment-grade? (y/n): ").lower() == "y"

    print("\n  --- Operational Profile ---")
    print("  Asset type? Options:")
    for i, a in enumerate(AssetType, 1):
        print(f"    {i}. {a.value}")
    asset_idx = int(input("  Enter number: ")) - 1
    asset_type = list(AssetType)[asset_idx]

    std_score = int(input("  Asset standardization score (1-10): "))
    residual_val = float(input("  Expected asset residual value (% of purchase price): "))
    obs_years = int(input("  Asset obsolescence / useful life (years): "))
    has_supplier = input("  Has strategic supplier / technology partner relationship? (y/n): ").lower() == "y"
    backstops_raw = input("  Potential backstop entities (comma-separated, blank if none): ").strip()
    backstops = [b.strip() for b in backstops_raw.split(",") if b.strip()]
    country = input("  Headquarters country: ").strip()
    public = input("  Publicly traded? (y/n): ").lower() == "y"
    mkt_cap = None
    if public:
        mkt_cap = float(input("  Market cap ($M): "))

    financials = FinancialMetrics(
        revenue_usd_m=rev,
        revenue_growth_yoy_pct=rev_growth,
        revenue_growth_3yr_cagr_pct=rev_cagr,
        ebitda_margin_pct=ebitda_m,
        ebitda_margin_3yr_avg_pct=ebitda_avg,
        free_cash_flow_usd_m=fcf,
        recurring_revenue_pct=rec_rev,
        total_debt_usd_m=total_debt,
        total_assets_usd_m=total_assets,
        equity_usd_m=equity,
        net_debt_usd_m=net_debt,
        annual_capex_usd_m=capex,
        capex_revenue_pct=capex_rev_pct,
        asset_value_to_finance_usd_m=asset_pool,
        net_debt_ebitda=nd_ebitda,
        interest_coverage_ratio=icr,
        debt_equity_ratio=de,
        credit_rating=rating,
        has_investment_grade_aspiration=ig_aspiration,
        top_customer_concentration_pct=top_cust,
        long_term_contract_revenue_pct=lt_contract,
    )
    operations = OperationalProfile(
        primary_asset_type=asset_type,
        asset_standardization_score=std_score,
        asset_residual_value_pct=residual_val,
        technology_obsolescence_years=obs_years,
        has_strategic_supplier_relationship=has_supplier,
        potential_backstop_entities=backstops,
        industry=industry,
        headquarters_country=country,
        publicly_traded=public,
        market_cap_usd_m=mkt_cap,
    )
    return Company(
        name=name,
        ticker=ticker,
        financials=financials,
        operations=operations,
        description=description,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Off-balance-sheet SPV financing suitability analyzer.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--region", "-r",
        choices=["global", "europe", "europe-dc", "asia-dc", "all"],
        default="global",
        help=(
            "Company universe: 'global' (US/global), 'europe' (EU utilities/infra), "
            "'europe-dc' (EU data centres & towers), 'asia-dc' (Asia data centres & towers), "
            "'all' (everything combined)."
        ),
    )
    parser.add_argument(
        "--company", "-c",
        help="Show detailed analysis for a specific company by name.",
    )
    parser.add_argument(
        "--html", "-o",
        metavar="FILE",
        help="Save HTML report to FILE (e.g. report.html).",
    )
    parser.add_argument(
        "--threshold", "-t",
        type=float,
        default=0,
        help="Only display companies with total score >= THRESHOLD (default: 0).",
    )
    parser.add_argument(
        "--custom",
        action="store_true",
        help="Enter custom company data interactively.",
    )
    parser.add_argument(
        "--detail-all",
        action="store_true",
        help="Print detailed dimension breakdown for every company.",
    )
    args = parser.parse_args()

    if args.custom:
        custom_company = run_custom_input()
        companies = [custom_company]
    elif args.region == "europe":
        companies = EUROPEAN_COMPANIES
    elif args.region == "europe-dc":
        companies = EUROPE_DC_TELECOM
    elif args.region == "asia-dc":
        companies = ASIA_DC_TELECOM
    elif args.region == "all":
        companies = SAMPLE_COMPANIES + EUROPEAN_COMPANIES + EUROPE_DC_TELECOM + ASIA_DC_TELECOM
    else:
        companies = SAMPLE_COMPANIES

    # Score all companies
    scores = [analyze_company(c) for c in companies]

    # Filter by threshold
    filtered = [
        (s, c) for s, c in zip(scores, companies)
        if s.total_score >= args.threshold
    ]

    if not filtered:
        print(f"No companies scored above {args.threshold}.")
        sys.exit(0)

    filtered_scores = [s for s, _ in filtered]
    filtered_companies = [c for _, c in filtered]

    # Summary table
    print_summary_table(filtered_scores)

    # Single company detail
    if args.company:
        name_lower = args.company.lower()
        match = next(
            ((s, c) for s, c in filtered if name_lower in c.name.lower()),
            None,
        )
        if match:
            print_detailed_report(match[0], match[1])
        else:
            available = ", ".join(c.name for c in filtered_companies)
            print(f"Company '{args.company}' not found. Available: {available}")
            sys.exit(1)
    elif args.detail_all:
        for s, c in sorted(filtered, key=lambda t: t[0].total_score, reverse=True):
            print_detailed_report(s, c)
    else:
        # Auto-detail any company rated HIGHLY SUITABLE
        for s, c in sorted(filtered, key=lambda t: t[0].total_score, reverse=True):
            if s.rating in ("HIGHLY SUITABLE", "SUITABLE"):
                print_detailed_report(s, c)

    # HTML report
    if args.html:
        html_content = generate_html_report(filtered_scores, filtered_companies)
        output_path = Path(args.html)
        output_path.write_text(html_content, encoding="utf-8")
        print(f"\n  HTML report saved to: {output_path.resolve()}")


if __name__ == "__main__":
    main()
