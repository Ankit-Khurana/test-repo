"""
Scoring engine for off-balance-sheet SPV financing suitability.

Each of the 5 dimensions scores 0-20 for a maximum total of 100.
The weights and thresholds are calibrated against known SPV deals:
  - Anthropic / Google TPU / Blackstone ($35B, 2025)
  - Air Lease Corp aircraft SPVs
  - Brookfield renewable energy SPVs
  - Tower infrastructure deals (American Tower, Crown Castle)
"""

from .models import (
    Company,
    SuitabilityScore,
    AssetType,
    CreditRating,
)


# Asset types with proven SPV financing track records
_HIGH_SUITABILITY_ASSETS = {
    AssetType.AI_COMPUTE,
    AssetType.DATA_CENTER,
    AssetType.AIRCRAFT,
    AssetType.RENEWABLE_ENERGY,
    AssetType.TELECOM_INFRA,
    AssetType.SEMICONDUCTOR_EQUIPMENT,
}

_MEDIUM_SUITABILITY_ASSETS = {
    AssetType.SHIPPING,
    AssetType.REAL_ESTATE,
    AssetType.INDUSTRIAL_EQUIPMENT,
}


def score_asset_suitability(company: Company) -> tuple[float, str]:
    """
    Score: Can the underlying asset support an SPV structure?
    Max 20 points.

    Key factors:
      - Asset type (is there a liquid secondary market?)
      - Standardization (can investors / rating agencies value it?)
      - Residual value (what does the collateral look like at default?)
      - Obsolescence risk (duration mismatch with debt tenor)
    """
    score = 0.0
    notes = []

    ops = company.operations
    asset_type = ops.primary_asset_type

    # Asset type base score (0-8)
    if asset_type in _HIGH_SUITABILITY_ASSETS:
        score += 8
        notes.append(f"{asset_type.value} has strong SPV financing precedent.")
    elif asset_type in _MEDIUM_SUITABILITY_ASSETS:
        score += 5
        notes.append(f"{asset_type.value} has moderate SPV market depth.")
    else:
        score += 2
        notes.append(f"{asset_type.value} has limited SPV financing history.")

    # Asset standardization (0-5): higher = more liquid collateral
    std = ops.asset_standardization_score  # 1-10
    std_pts = min(5.0, std * 0.5)
    score += std_pts
    notes.append(f"Standardization score {std}/10 → +{std_pts:.1f} pts.")

    # Residual value (0-4): backstop guarantee quality and collateral coverage
    rv = ops.asset_residual_value_pct
    if rv >= 60:
        score += 4
        notes.append(f"Strong residual value ({rv:.0f}%) supports senior tranche coverage.")
    elif rv >= 40:
        score += 3
        notes.append(f"Moderate residual value ({rv:.0f}%) adequate for investment-grade tranching.")
    elif rv >= 20:
        score += 1.5
        notes.append(f"Low residual value ({rv:.0f}%) limits senior tranche LTV.")
    else:
        score += 0
        notes.append(f"Very low residual value ({rv:.0f}%) — collateral risk is high.")

    # Obsolescence risk (0-3): longer useful life supports longer debt tenor
    obs = ops.technology_obsolescence_years
    if obs >= 10:
        score += 3
        notes.append(f"Long asset life ({obs}yr) supports 7–10yr debt.")
    elif obs >= 5:
        score += 2
        notes.append(f"Medium asset life ({obs}yr) supports 3–5yr debt.")
    elif obs >= 3:
        score += 1
        notes.append(f"Short asset life ({obs}yr) constrains tenor; requires faster amortization.")
    else:
        score += 0
        notes.append(f"Very short asset life ({obs}yr) makes SPV debt structure difficult.")

    return min(20.0, score), " ".join(notes)


def score_revenue_predictability(company: Company) -> tuple[float, str]:
    """
    Score: Can the company reliably service lease payments over the debt tenor?
    Max 20 points.

    Key factors:
      - Recurring / contracted revenue percentage
      - EBITDA margin stability
      - Revenue growth trajectory
      - Customer concentration risk
    """
    score = 0.0
    notes = []
    fin = company.financials

    # Recurring revenue % (0-6): contracted cash flows are the lease payment source
    rr = fin.recurring_revenue_pct
    if rr >= 70:
        score += 6
        notes.append(f"High recurring revenue ({rr:.0f}%) → predictable lease coverage.")
    elif rr >= 50:
        score += 4
        notes.append(f"Moderate recurring revenue ({rr:.0f}%).")
    elif rr >= 30:
        score += 2
        notes.append(f"Low recurring revenue ({rr:.0f}%) — lease service risk elevated.")
    else:
        score += 0
        notes.append(f"Minimal recurring revenue ({rr:.0f}%) — high cash flow volatility.")

    # EBITDA margin stability (0-5)
    margin = fin.ebitda_margin_pct
    avg_margin = fin.ebitda_margin_3yr_avg_pct
    margin_delta = abs(margin - avg_margin)

    if margin >= 25 and margin_delta <= 5:
        score += 5
        notes.append(f"Strong, stable EBITDA margin ({margin:.0f}%; 3yr avg {avg_margin:.0f}%).")
    elif margin >= 15 and margin_delta <= 10:
        score += 3.5
        notes.append(f"Acceptable EBITDA margin ({margin:.0f}%; 3yr avg {avg_margin:.0f}%).")
    elif margin >= 5:
        score += 2
        notes.append(f"Thin EBITDA margin ({margin:.0f}%) increases lease service stress.")
    else:
        score += 0
        notes.append(f"Negative/near-zero EBITDA ({margin:.0f}%) — cannot support lease obligations.")

    # Revenue growth (0-4): growing companies are better lessees
    cagr = fin.revenue_growth_3yr_cagr_pct
    if cagr >= 20:
        score += 4
        notes.append(f"Rapid revenue growth ({cagr:.0f}% 3yr CAGR) signals expanding capacity needs.")
    elif cagr >= 10:
        score += 3
        notes.append(f"Solid revenue growth ({cagr:.0f}% 3yr CAGR).")
    elif cagr >= 0:
        score += 1.5
        notes.append(f"Slow growth ({cagr:.0f}% 3yr CAGR).")
    else:
        score += 0
        notes.append(f"Revenue declining ({cagr:.0f}% 3yr CAGR) — credit concern.")

    # Customer concentration (0-5): high concentration = binary risk
    top_cust = fin.top_customer_concentration_pct
    long_contract = fin.long_term_contract_revenue_pct
    if top_cust <= 20 and long_contract >= 50:
        score += 5
        notes.append(f"Diversified revenue base with long-term contracts ({long_contract:.0f}%).")
    elif top_cust <= 30 or long_contract >= 30:
        score += 3
        notes.append(f"Moderate concentration risk ({top_cust:.0f}% top customer).")
    else:
        score += 1
        notes.append(f"High customer concentration ({top_cust:.0f}% top customer) is a risk factor.")

    return min(20.0, score), " ".join(notes)


def score_balance_sheet_motivation(company: Company) -> tuple[float, str]:
    """
    Score: Does the company have strong reasons to pursue off-balance-sheet financing?
    Max 20 points.

    Key factors:
      - Existing leverage (high leverage → strong motivation to go off-BS)
      - Investment-grade ambition (IG companies protect ratings via off-BS)
      - Covenant headroom
      - Capital intensity relative to equity base
    """
    score = 0.0
    notes = []
    fin = company.financials

    # Net Debt / EBITDA (0-7): higher leverage = more motivation for off-BS
    nd_ebitda = fin.net_debt_ebitda
    if nd_ebitda >= 4.0:
        score += 7
        notes.append(
            f"High existing leverage ({nd_ebitda:.1f}x Net Debt/EBITDA) — strong motivation "
            "to avoid on-balance-sheet debt."
        )
    elif nd_ebitda >= 2.5:
        score += 5
        notes.append(f"Moderate leverage ({nd_ebitda:.1f}x Net Debt/EBITDA).")
    elif nd_ebitda >= 1.0:
        score += 3
        notes.append(
            f"Low leverage ({nd_ebitda:.1f}x Net Debt/EBITDA) but off-BS still beneficial for "
            "capital efficiency."
        )
    else:
        score += 1
        notes.append(
            f"Minimal leverage ({nd_ebitda:.1f}x) — less urgent need for off-BS treatment."
        )

    # Investment grade aspiration or existing IG rating (0-5)
    rating = fin.credit_rating
    if rating.score >= 3:  # BBB+ or better
        score += 5
        notes.append(
            f"Investment-grade rating ({rating.label}) — off-BS preserves ratio metrics "
            "critical for maintaining IG."
        )
    elif fin.has_investment_grade_aspiration:
        score += 4
        notes.append(
            "Management targets IG — off-BS structure avoids on-balance-sheet debt that "
            "would delay IG achievement."
        )
    elif rating.score >= 0:  # Sub-IG rated
        score += 2
        notes.append(f"Sub-investment-grade ({rating.label}) — off-BS may help rating trajectory.")
    else:
        score += 1  # Not rated
        notes.append("Unrated — SPV structure provides access to institutional debt markets.")

    # CapEx intensity (0-5): capital-hungry companies need creative financing
    capex_rev = fin.capex_revenue_pct
    if capex_rev >= 20:
        score += 5
        notes.append(
            f"Very high CapEx intensity ({capex_rev:.0f}% of revenue) — SPV financing "
            "is a natural capital efficiency tool."
        )
    elif capex_rev >= 10:
        score += 3.5
        notes.append(f"High CapEx intensity ({capex_rev:.0f}% of revenue).")
    elif capex_rev >= 5:
        score += 2
        notes.append(f"Moderate CapEx intensity ({capex_rev:.0f}% of revenue).")
    else:
        score += 0.5
        notes.append(f"Low CapEx intensity ({capex_rev:.0f}%) — limited SPV motivation.")

    # Interest coverage (0-3): very high coverage = can afford lease cost premium
    icr = fin.interest_coverage_ratio
    if icr >= 5:
        score += 3
        notes.append(f"Strong interest coverage ({icr:.1f}x) — can absorb lease cost premium.")
    elif icr >= 2:
        score += 1.5
        notes.append(f"Adequate interest coverage ({icr:.1f}x).")
    else:
        score += 0
        notes.append(f"Weak interest coverage ({icr:.1f}x) — lease costs may strain P&L.")

    return min(20.0, score), " ".join(notes)


def score_deal_scale(company: Company) -> tuple[float, str]:
    """
    Score: Is the transaction large enough to justify SPV structural costs?
    Min economic threshold: ~$250M. Sweet spot: $1B+.
    Max 20 points.
    """
    score = 0.0
    notes = []
    fin = company.financials

    asset_value = fin.asset_value_to_finance_usd_m

    # Asset pool size (0-10)
    if asset_value >= 5_000:
        score += 10
        notes.append(
            f"Asset pool of ${asset_value:,.0f}M supports flagship SPV with full tranche stack "
            "(A1/A2/Mezz/Sub/Equity) and broad investor syndication."
        )
    elif asset_value >= 1_000:
        score += 8
        notes.append(
            f"${asset_value:,.0f}M asset pool supports well-structured SPV with institutional "
            "syndication to insurance/pension funds."
        )
    elif asset_value >= 500:
        score += 6
        notes.append(
            f"${asset_value:,.0f}M asset pool — viable SPV, though tranche granularity will be limited."
        )
    elif asset_value >= 250:
        score += 3
        notes.append(
            f"${asset_value:,.0f}M is near the minimum economic threshold for SPV complexity costs."
        )
    else:
        score += 0
        notes.append(
            f"${asset_value:,.0f}M is sub-scale for a standalone SPV; consider club deal or "
            "aggregation vehicle."
        )

    # Annual CapEx as proxy for deal pipeline (0-5)
    capex = fin.annual_capex_usd_m
    if capex >= 2_000:
        score += 5
        notes.append(
            f"Annual CapEx of ${capex:,.0f}M creates a recurring pipeline for SPV programs."
        )
    elif capex >= 500:
        score += 3.5
        notes.append(f"${capex:,.0f}M annual CapEx supports repeat/shelf SPV program.")
    elif capex >= 100:
        score += 2
        notes.append(f"${capex:,.0f}M annual CapEx supports one-off SPV transactions.")
    else:
        score += 0.5
        notes.append(f"${capex:,.0f}M CapEx limits SPV transaction frequency.")

    # Revenue base (0-5): larger companies attract broader investor base
    rev = fin.revenue_usd_m
    if rev >= 10_000:
        score += 5
        notes.append(f"${rev:,.0f}M revenue base attracts top-tier capital providers.")
    elif rev >= 1_000:
        score += 3.5
        notes.append(f"${rev:,.0f}M revenue base supports credible lessee profile.")
    elif rev >= 100:
        score += 2
        notes.append(f"${rev:,.0f}M revenue — may require credit enhancement for broad syndication.")
    else:
        score += 0.5
        notes.append(f"${rev:,.0f}M revenue is small; SPV access will be very limited.")

    return min(20.0, score), " ".join(notes)


def score_creditworthiness(company: Company) -> tuple[float, str]:
    """
    Score: Quality of the company as the lessee / primary obligor.
    Investors in SPV notes care most about the lessee's ability to pay rent.
    Max 20 points.
    """
    score = 0.0
    notes = []
    fin = company.financials

    # Credit rating (0-8)
    rating = fin.credit_rating
    if rating.score >= 5:  # A or better
        score += 8
        notes.append(
            f"Strong credit ({rating.label}) — A1/A2 notes can be rated AAA/AA with minimal "
            "credit enhancement."
        )
    elif rating.score >= 3:  # BBB+ to BBB-
        score += 6
        notes.append(
            f"Investment-grade lessee ({rating.label}) — standard for SPV lease-backed deals."
        )
    elif rating.score >= 1:  # BB range
        score += 3
        notes.append(
            f"Sub-IG lessee ({rating.label}) — requires strong backstop guarantor and higher "
            "subordination levels."
        )
    elif rating.score == 0:
        score += 1
        notes.append("Sub-IG lessee — SPV requires significant credit wrapping.")
    else:
        # Not rated: score based on FCF
        fcf = fin.free_cash_flow_usd_m
        if fcf >= 500:
            score += 4
            notes.append(
                f"Unrated but strong FCF (${fcf:,.0f}M) — private rating process feasible."
            )
        elif fcf >= 100:
            score += 2
            notes.append(f"Unrated with moderate FCF (${fcf:,.0f}M).")
        else:
            score += 0
            notes.append("Unrated with low FCF — institutional investors will require heavy wrapping.")

    # FCF adequacy for lease service (0-6)
    fcf = fin.free_cash_flow_usd_m
    asset_value = fin.asset_value_to_finance_usd_m
    # Approximate annual lease cost at ~8% of asset value
    est_annual_lease = asset_value * 0.08
    fcf_coverage = fcf / est_annual_lease if est_annual_lease > 0 else 0

    if fcf_coverage >= 3:
        score += 6
        notes.append(
            f"FCF covers estimated lease payments {fcf_coverage:.1f}x — very strong debt service."
        )
    elif fcf_coverage >= 1.5:
        score += 4
        notes.append(f"FCF covers lease payments {fcf_coverage:.1f}x — adequate coverage.")
    elif fcf_coverage >= 1.0:
        score += 2
        notes.append(
            f"FCF just covers lease payments ({fcf_coverage:.1f}x) — thin; growth required."
        )
    else:
        score += 0
        notes.append(
            f"FCF insufficient to cover lease ({fcf_coverage:.1f}x) — revenue ramp or "
            "backstop critical."
        )

    # Backstop guarantor availability (0-6): mirrors Broadcom role in Anthropic deal
    has_backstop = company.operations.has_strategic_supplier_relationship
    backstop_entities = company.operations.potential_backstop_entities

    if has_backstop and len(backstop_entities) >= 2:
        score += 6
        names = ", ".join(backstop_entities[:3])
        notes.append(
            f"Strong backstop ecosystem ({names}) — senior tranches can achieve AAA/AA rating."
        )
    elif has_backstop or len(backstop_entities) >= 1:
        score += 4
        names = ", ".join(backstop_entities[:2]) if backstop_entities else "strategic partner"
        notes.append(f"Potential backstop from {names} — senior notes benefit from guarantee.")
    else:
        score += 1
        notes.append(
            "No identified backstop guarantor — deal relies purely on lessee credit and "
            "residual asset value."
        )

    return min(20.0, score), " ".join(notes)


def analyze_company(company: Company) -> SuitabilityScore:
    """Run all five scoring dimensions and return a SuitabilityScore."""
    asset_score, asset_notes = score_asset_suitability(company)
    revenue_score, revenue_notes = score_revenue_predictability(company)
    bs_score, bs_notes = score_balance_sheet_motivation(company)
    scale_score, scale_notes = score_deal_scale(company)
    credit_score, credit_notes = score_creditworthiness(company)

    return SuitabilityScore(
        company_name=company.name,
        asset_suitability=asset_score,
        revenue_predictability=revenue_score,
        balance_sheet_motivation=bs_score,
        deal_scale=scale_score,
        creditworthiness=credit_score,
        asset_notes=asset_notes,
        revenue_notes=revenue_notes,
        balance_sheet_notes=bs_notes,
        scale_notes=scale_notes,
        credit_notes=credit_notes,
    )
