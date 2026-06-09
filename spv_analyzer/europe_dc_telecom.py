"""
European data centre and telecom tower companies for SPV suitability analysis.

The key structural insight for this sector vs. utilities:
  - Hyperscaler pre-lease agreements (Microsoft, AWS, Google) are the functional
    equivalent of the Broadcom backstop in the Anthropic deal.
  - Tower securitisation (ABS) is already well-established; the emerging play is
    AI-driven hyperscale data centre forward-funding SPVs.
  - Forward-funding structure: SPV raises debt → builds data centre under
    pre-agreed hyperscaler lease → lessee makes lease payments over 10–15 years.

Financial data: approximate 2024 figures. EUR/USD ~1.09, GBP/USD ~1.27.
"""

from .models import (
    Company,
    FinancialMetrics,
    OperationalProfile,
    AssetType,
    CreditRating,
)

EUROPE_DC_TELECOM: list[Company] = [

    # ── Data Centres ────────────────────────────────────────────────────────

    Company(
        name="Vantage Data Centers EMEA",
        ticker=None,
        description=(
            "Hyperscale data centre developer backed by Silver Lake and DigitalBridge. "
            "Building AI-ready campuses in Frankfurt, Warsaw, Milan, Cardiff, Zurich, and Paris. "
            "Revenue is almost entirely pre-leased to Microsoft, Google, and Meta under 10–15yr "
            "agreements — a near-perfect SPV lessee profile despite negative FCF."
        ),
        comparable_deal=(
            "DigitalBridge / Silver Lake Vantage EMEA forward-funding programme "
            "(€5B+ pipeline, 2023–2025). Structurally identical to the Anthropic/Blackstone deal."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=550,
            revenue_growth_yoy_pct=45,
            revenue_growth_3yr_cagr_pct=60,
            ebitda_margin_pct=52,
            ebitda_margin_3yr_avg_pct=45,
            free_cash_flow_usd_m=-800,          # Negative FCF: heavy construction spend
            recurring_revenue_pct=92,           # Hyperscaler pre-leases
            total_debt_usd_m=4_000,
            total_assets_usd_m=6_500,
            equity_usd_m=2_500,
            net_debt_usd_m=3_800,
            annual_capex_usd_m=2_500,
            capex_revenue_pct=455,
            asset_value_to_finance_usd_m=5_000,
            net_debt_ebitda=13.3,               # Asset-backed; ramp-up phase
            interest_coverage_ratio=1.5,
            debt_equity_ratio=1.6,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=42,  # Microsoft-heavy
            long_term_contract_revenue_pct=88,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=58,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Microsoft (anchor tenant / pre-lease)",
                "Google",
                "Meta",
                "Silver Lake (PE sponsor)",
            ],
            industry="Hyperscale Data Centres",
            headquarters_country="UK (EMEA ops)",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),

    Company(
        name="INWIT",
        ticker="INWIT.MI",
        description=(
            "Italy's largest independent telecom tower operator with 23,000+ sites. "
            "Jointly owned by TIM (37.5%) and Vodafone (37.5%). Classic candidate for tower "
            "securitisation ABS programmes similar to Cellnex UK or American Tower trusts. "
            "Also expanding into small cells and DAS for 5G densification."
        ),
        comparable_deal=(
            "Planned INWIT tower securitisation programme (~€2B, 2025); "
            "precedent: Inwit bond programme (€5B EMTN outstanding)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=1_100,
            revenue_growth_yoy_pct=5,
            revenue_growth_3yr_cagr_pct=8,
            ebitda_margin_pct=73,
            ebitda_margin_3yr_avg_pct=72,
            free_cash_flow_usd_m=400,
            recurring_revenue_pct=98,
            total_debt_usd_m=5_800,
            total_assets_usd_m=9_500,
            equity_usd_m=3_700,
            net_debt_usd_m=5_400,
            annual_capex_usd_m=320,
            capex_revenue_pct=29,
            asset_value_to_finance_usd_m=3_000,
            net_debt_ebitda=6.7,
            interest_coverage_ratio=3.8,
            debt_equity_ratio=1.6,
            credit_rating=CreditRating.BBB,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=38,  # TIM revenue concentration
            long_term_contract_revenue_pct=95,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=9,
            asset_residual_value_pct=70,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "TIM (37.5% shareholder + anchor tenant)",
                "Vodafone Italy (37.5% shareholder + anchor tenant)",
                "Wind Tre",
            ],
            industry="Telecom Tower Infrastructure",
            headquarters_country="Italy",
            publicly_traded=True,
            market_cap_usd_m=11_500,
        ),
    ),

    Company(
        name="Arqiva",
        ticker=None,
        description=(
            "UK's sole national broadcast and wireless transmission infrastructure provider. "
            "Operates 7,000+ masts and the only national DTT broadcast network. "
            "BBC and ITV contracts run through 2034; near-monopoly position gives "
            "extremely predictable cash flows but high existing leverage from PE ownership "
            "makes off-balance-sheet SPV financing a priority."
        ),
        comparable_deal=(
            "Arqiva Financing plc securitisation programme (£6B+ outstanding, whole-business "
            "securitisation structure, Fitch-rated). UK's largest whole-business securitisation."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=1_350,
            revenue_growth_yoy_pct=2,
            revenue_growth_3yr_cagr_pct=2,
            ebitda_margin_pct=64,
            ebitda_margin_3yr_avg_pct=63,
            free_cash_flow_usd_m=200,
            recurring_revenue_pct=97,           # BBC/ITV contracts, Ofcom-regulated
            total_debt_usd_m=7_500,
            total_assets_usd_m=9_200,
            equity_usd_m=1_500,
            net_debt_usd_m=7_100,
            annual_capex_usd_m=280,
            capex_revenue_pct=21,
            asset_value_to_finance_usd_m=2_500,
            net_debt_ebitda=8.2,
            interest_coverage_ratio=2.1,
            debt_equity_ratio=5.0,
            credit_rating=CreditRating.SUB_INVESTMENT_GRADE,   # BB, whole-business structure
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=40,  # BBC ~40% of revenues
            long_term_contract_revenue_pct=96,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=7,      # Broadcast infrastructure is semi-bespoke
            asset_residual_value_pct=55,
            technology_obsolescence_years=20,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "BBC (long-term transmission contract)",
                "ITV / Channel 4 / Channel 5",
                "UK Government (Ofcom-regulated monopoly)",
            ],
            industry="Broadcast & Wireless Infrastructure",
            headquarters_country="UK",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),

    Company(
        name="Helios Towers",
        ticker="HTWS.L",
        description=(
            "Independent tower operator with 14,200+ sites across sub-Saharan Africa and "
            "the Middle East, listed on the London Stock Exchange. Africa's largest "
            "independent TowerCo. Sub-IG credit but uniquely motivated: on-balance-sheet "
            "leverage is at 5.8x and the company needs institutional-rate funding to "
            "execute a 2,000+ tower expansion plan."
        ),
        comparable_deal=(
            "Helios Towers Finance Plc bond programme ($1.5B senior notes, 2024). "
            "Next step: asset-level SPV securitisation for DRC / Tanzania tower portfolios."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=760,
            revenue_growth_yoy_pct=10,
            revenue_growth_3yr_cagr_pct=15,
            ebitda_margin_pct=45,
            ebitda_margin_3yr_avg_pct=43,
            free_cash_flow_usd_m=80,
            recurring_revenue_pct=98,
            total_debt_usd_m=2_200,
            total_assets_usd_m=3_500,
            equity_usd_m=600,
            net_debt_usd_m=2_000,
            annual_capex_usd_m=350,
            capex_revenue_pct=46,
            asset_value_to_finance_usd_m=1_500,
            net_debt_ebitda=5.8,
            interest_coverage_ratio=2.2,
            debt_equity_ratio=3.7,
            credit_rating=CreditRating.SUB_INVESTMENT_GRADE,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=28,  # Vodacom / MTN
            long_term_contract_revenue_pct=95,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=8,
            asset_residual_value_pct=62,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Vodacom / Vodafone",
                "MTN Group",
                "Airtel Africa",
            ],
            industry="Telecom Tower Infrastructure (Africa/ME)",
            headquarters_country="UK (listed) / Pan-Africa",
            publicly_traded=True,
            market_cap_usd_m=1_200,
        ),
    ),

    Company(
        name="Merlin Properties (Data Centre Pivot)",
        ticker="MRL.MC",
        description=(
            "Spain's largest listed REIT, pivoting from offices and logistics into "
            "hyperscale data centres. Building Tier IV FLAP-equivalent campuses in "
            "Madrid and Barcelona with Microsoft as anchor tenant. The data centre programme "
            "is being ring-fenced into a subsidiary (Merlin Digital) — a natural SPV structure. "
            "High leverage for a REIT but regulated and IG-rated."
        ),
        comparable_deal=(
            "Merlin Digital / Microsoft hyperscale campus, Madrid (€500M+, 2024); "
            "potential forward-funding SPV with sovereign wealth co-investor."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=620,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=5,
            ebitda_margin_pct=78,
            ebitda_margin_3yr_avg_pct=76,
            free_cash_flow_usd_m=200,
            recurring_revenue_pct=92,
            total_debt_usd_m=4_200,
            total_assets_usd_m=14_000,
            equity_usd_m=7_000,
            net_debt_usd_m=3_800,
            annual_capex_usd_m=850,             # Data centre construction programme
            capex_revenue_pct=137,
            asset_value_to_finance_usd_m=2_000,
            net_debt_ebitda=7.8,
            interest_coverage_ratio=3.5,
            debt_equity_ratio=0.6,
            credit_rating=CreditRating.BBB,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=22,  # Microsoft anchor
            long_term_contract_revenue_pct=88,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=60,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Microsoft (anchor tenant)",
                "Banco Santander (strategic investor)",
                "CBRE Investment Management",
            ],
            industry="Data Centres / REIT",
            headquarters_country="Spain",
            publicly_traded=True,
            market_cap_usd_m=6_000,
        ),
    ),
]
