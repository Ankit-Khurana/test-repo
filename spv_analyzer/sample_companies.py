"""
Sample company profiles spanning multiple industries and suitability levels.
Data is illustrative and based on publicly available estimates (2024-2025).
"""

from .models import (
    Company,
    FinancialMetrics,
    OperationalProfile,
    AssetType,
    CreditRating,
)

SAMPLE_COMPANIES: list[Company] = [

    # ── TIER 1: Highly Suitable ─────────────────────────────────────────────

    Company(
        name="CoreWeave",
        ticker="CRWV",
        description=(
            "GPU cloud provider with $15B+ in committed revenue from Microsoft/NVIDIA. "
            "Business model built around leasing AI compute to hyperscalers and AI labs."
        ),
        comparable_deal="Analogous to the Anthropic/Blackstone TPU deal but as the SPV operator side.",
        financials=FinancialMetrics(
            revenue_usd_m=1_900,
            revenue_growth_yoy_pct=420,
            revenue_growth_3yr_cagr_pct=280,
            ebitda_margin_pct=32,
            ebitda_margin_3yr_avg_pct=28,
            free_cash_flow_usd_m=-2_500,   # Heavily investing; FCF negative but revenue-backed
            recurring_revenue_pct=85,
            total_debt_usd_m=12_000,
            total_assets_usd_m=18_000,
            equity_usd_m=6_000,
            net_debt_usd_m=11_000,
            annual_capex_usd_m=8_000,
            capex_revenue_pct=420,          # Buying GPUs = the asset being financed
            asset_value_to_finance_usd_m=15_000,
            net_debt_ebitda=18.0,           # Pre-revenue ramp; debt is asset-backed
            interest_coverage_ratio=1.2,
            debt_equity_ratio=2.0,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=40,   # Microsoft heavy
            long_term_contract_revenue_pct=80,   # Multi-year GPU commitments
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.AI_COMPUTE,
            asset_standardization_score=9,
            asset_residual_value_pct=40,
            technology_obsolescence_years=4,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["Microsoft", "NVIDIA", "Blackstone"],
            industry="AI Infrastructure / Cloud",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=35_000,
        ),
    ),

    Company(
        name="Anthropic",
        ticker=None,
        description=(
            "Leading AI safety company operating large language models. "
            "Heavy compute consumer; the primary lessee in the $35B Blackstone/Apollo deal."
        ),
        comparable_deal="$35B Blackstone/Apollo TPU SPV (2025) — the reference transaction.",
        financials=FinancialMetrics(
            revenue_usd_m=3_700,
            revenue_growth_yoy_pct=180,
            revenue_growth_3yr_cagr_pct=200,
            ebitda_margin_pct=-50,          # Pre-profit; massive model training costs
            ebitda_margin_3yr_avg_pct=-80,
            free_cash_flow_usd_m=-3_000,
            recurring_revenue_pct=70,       # API subscription/enterprise contracts
            total_debt_usd_m=0,
            total_assets_usd_m=8_000,
            equity_usd_m=8_000,
            net_debt_usd_m=-2_000,          # Net cash
            annual_capex_usd_m=12_000,
            capex_revenue_pct=325,
            asset_value_to_finance_usd_m=35_000,
            net_debt_ebitda=0,
            interest_coverage_ratio=0,
            debt_equity_ratio=0,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=15,
            long_term_contract_revenue_pct=65,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.AI_COMPUTE,
            asset_standardization_score=9,
            asset_residual_value_pct=45,
            technology_obsolescence_years=3,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["Broadcom", "Google", "Amazon"],
            industry="Artificial Intelligence",
            headquarters_country="USA",
            publicly_traded=False,
            market_cap_usd_m=61_000,
        ),
    ),

    Company(
        name="American Tower",
        ticker="AMT",
        description=(
            "Global telecom tower REIT. Classic SPV user — individual tower portfolios "
            "are routinely securitized in ABS structures."
        ),
        comparable_deal="AMT Securitization Trusts (recurring ABS programs, ~$3–5B/year).",
        financials=FinancialMetrics(
            revenue_usd_m=9_900,
            revenue_growth_yoy_pct=3,
            revenue_growth_3yr_cagr_pct=5,
            ebitda_margin_pct=62,
            ebitda_margin_3yr_avg_pct=61,
            free_cash_flow_usd_m=3_200,
            recurring_revenue_pct=95,
            total_debt_usd_m=37_000,
            total_assets_usd_m=56_000,
            equity_usd_m=5_500,
            net_debt_usd_m=35_000,
            annual_capex_usd_m=1_800,
            capex_revenue_pct=18,
            asset_value_to_finance_usd_m=8_000,
            net_debt_ebitda=5.7,
            interest_coverage_ratio=3.5,
            debt_equity_ratio=6.7,
            credit_rating=CreditRating.BBB_MINUS,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=18,
            long_term_contract_revenue_pct=92,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=9,
            asset_residual_value_pct=70,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["AT&T", "T-Mobile", "Verizon"],
            industry="Telecom Infrastructure / REIT",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=85_000,
        ),
    ),

    Company(
        name="NextEra Energy",
        ticker="NEE",
        description=(
            "Largest US renewable energy producer. Uses project finance SPVs extensively "
            "for wind and solar portfolios."
        ),
        comparable_deal="NextEra YieldCo / Wind/Solar Portfolio ABS (recurring $2B+ programs).",
        financials=FinancialMetrics(
            revenue_usd_m=21_000,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=10,
            ebitda_margin_pct=55,
            ebitda_margin_3yr_avg_pct=53,
            free_cash_flow_usd_m=5_800,
            recurring_revenue_pct=90,
            total_debt_usd_m=63_000,
            total_assets_usd_m=170_000,
            equity_usd_m=55_000,
            net_debt_usd_m=60_000,
            annual_capex_usd_m=15_000,
            capex_revenue_pct=71,
            asset_value_to_finance_usd_m=12_000,
            net_debt_ebitda=5.2,
            interest_coverage_ratio=3.1,
            debt_equity_ratio=1.1,
            credit_rating=CreditRating.A_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=8,
            long_term_contract_revenue_pct=88,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.RENEWABLE_ENERGY,
            asset_standardization_score=8,
            asset_residual_value_pct=65,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["US Government (IRA credits)", "Berkshire Hathaway"],
            industry="Utilities / Renewable Energy",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=135_000,
        ),
    ),

    # ── TIER 2: Suitable ────────────────────────────────────────────────────

    Company(
        name="Meta Platforms",
        ticker="META",
        description=(
            "Social media and AI hyperscaler spending $60B+/year on AI infrastructure. "
            "Could use SPVs to finance GPU clusters for Llama model training."
        ),
        comparable_deal="Hypothetical: Meta AI Compute SPV (analog to Anthropic deal).",
        financials=FinancialMetrics(
            revenue_usd_m=164_000,
            revenue_growth_yoy_pct=22,
            revenue_growth_3yr_cagr_pct=15,
            ebitda_margin_pct=60,
            ebitda_margin_3yr_avg_pct=50,
            free_cash_flow_usd_m=52_000,
            recurring_revenue_pct=92,        # Advertising is highly recurring
            total_debt_usd_m=18_000,
            total_assets_usd_m=265_000,
            equity_usd_m=160_000,
            net_debt_usd_m=-50_000,          # Net cash
            annual_capex_usd_m=38_000,
            capex_revenue_pct=23,
            asset_value_to_finance_usd_m=20_000,
            net_debt_ebitda=0,
            interest_coverage_ratio=100,     # Essentially no net debt
            debt_equity_ratio=0.1,
            credit_rating=CreditRating.AA,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=5,
            long_term_contract_revenue_pct=85,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.AI_COMPUTE,
            asset_standardization_score=8,
            asset_residual_value_pct=35,
            technology_obsolescence_years=4,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["NVIDIA", "Broadcom"],
            industry="Technology / Social Media",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=1_500_000,
        ),
    ),

    Company(
        name="Air Lease Corporation",
        ticker="AL",
        description=(
            "Aircraft lessor owning 400+ aircraft leased to 100+ airlines globally. "
            "SPV financing is core to the business model."
        ),
        comparable_deal="ALC 2024-1 Enhanced Equipment Trust Certificate (EETC).",
        financials=FinancialMetrics(
            revenue_usd_m=2_700,
            revenue_growth_yoy_pct=12,
            revenue_growth_3yr_cagr_pct=8,
            ebitda_margin_pct=72,
            ebitda_margin_3yr_avg_pct=70,
            free_cash_flow_usd_m=400,
            recurring_revenue_pct=98,
            total_debt_usd_m=21_000,
            total_assets_usd_m=30_000,
            equity_usd_m=6_500,
            net_debt_usd_m=20_000,
            annual_capex_usd_m=4_000,
            capex_revenue_pct=148,
            asset_value_to_finance_usd_m=5_000,
            net_debt_ebitda=10.2,
            interest_coverage_ratio=2.8,
            debt_equity_ratio=3.2,
            credit_rating=CreditRating.BBB,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=12,
            long_term_contract_revenue_pct=95,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.AIRCRAFT,
            asset_standardization_score=9,
            asset_residual_value_pct=70,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["Boeing", "Airbus"],
            industry="Aviation / Aircraft Leasing",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=5_500,
        ),
    ),

    Company(
        name="TSMC",
        ticker="TSM",
        description=(
            "World's largest semiconductor foundry. $35B+ annual CapEx on cutting-edge fabs. "
            "Could SPV-finance equipment to manage on-balance-sheet leverage."
        ),
        comparable_deal="Hypothetical: TSMC Arizona Fab Equipment Financing SPV.",
        financials=FinancialMetrics(
            revenue_usd_m=87_000,
            revenue_growth_yoy_pct=30,
            revenue_growth_3yr_cagr_pct=22,
            ebitda_margin_pct=65,
            ebitda_margin_3yr_avg_pct=62,
            free_cash_flow_usd_m=18_000,
            recurring_revenue_pct=80,
            total_debt_usd_m=22_000,
            total_assets_usd_m=180_000,
            equity_usd_m=120_000,
            net_debt_usd_m=8_000,
            annual_capex_usd_m=32_000,
            capex_revenue_pct=37,
            asset_value_to_finance_usd_m=10_000,
            net_debt_ebitda=0.5,
            interest_coverage_ratio=35,
            debt_equity_ratio=0.18,
            credit_rating=CreditRating.AA_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=25,   # Apple-heavy
            long_term_contract_revenue_pct=70,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.SEMICONDUCTOR_EQUIPMENT,
            asset_standardization_score=6,      # Cutting-edge EUV = less liquid secondary market
            asset_residual_value_pct=30,
            technology_obsolescence_years=7,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["Apple", "NVIDIA", "AMD", "US CHIPS Act (Government)"],
            industry="Semiconductors / Foundry",
            headquarters_country="Taiwan",
            publicly_traded=True,
            market_cap_usd_m=900_000,
        ),
    ),

    # ── TIER 3: Conditionally Suitable ─────────────────────────────────────

    Company(
        name="Rivian",
        ticker="RIVN",
        description=(
            "EV manufacturer ramping production. High CapEx, pre-profit, but has "
            "Amazon delivery van contract as predictable demand anchor."
        ),
        comparable_deal="Hypothetical: Rivian Manufacturing Equipment SPV.",
        financials=FinancialMetrics(
            revenue_usd_m=5_100,
            revenue_growth_yoy_pct=55,
            revenue_growth_3yr_cagr_pct=120,
            ebitda_margin_pct=-18,
            ebitda_margin_3yr_avg_pct=-60,
            free_cash_flow_usd_m=-2_400,
            recurring_revenue_pct=35,
            total_debt_usd_m=5_500,
            total_assets_usd_m=11_000,
            equity_usd_m=5_500,
            net_debt_usd_m=3_000,
            annual_capex_usd_m=1_200,
            capex_revenue_pct=24,
            asset_value_to_finance_usd_m=1_500,
            net_debt_ebitda=0,   # Negative EBITDA
            interest_coverage_ratio=-3,
            debt_equity_ratio=1.0,
            credit_rating=CreditRating.SUB_INVESTMENT_GRADE,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=38,   # Amazon EDV contract
            long_term_contract_revenue_pct=40,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.INDUSTRIAL_EQUIPMENT,
            asset_standardization_score=5,
            asset_residual_value_pct=35,
            technology_obsolescence_years=8,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["Amazon", "Volkswagen"],
            industry="Electric Vehicles / Manufacturing",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=13_000,
        ),
    ),

    Company(
        name="Equinix",
        ticker="EQIX",
        description=(
            "Global data center REIT. Uses JV/SPV structures for data center development. "
            "High leverage but very predictable colocation revenue."
        ),
        comparable_deal="Equinix xScale data center JV with GIC ($11B, 2020).",
        financials=FinancialMetrics(
            revenue_usd_m=8_700,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=9,
            ebitda_margin_pct=48,
            ebitda_margin_3yr_avg_pct=47,
            free_cash_flow_usd_m=2_100,
            recurring_revenue_pct=90,
            total_debt_usd_m=28_000,
            total_assets_usd_m=60_000,
            equity_usd_m=14_000,
            net_debt_usd_m=25_000,
            annual_capex_usd_m=3_800,
            capex_revenue_pct=44,
            asset_value_to_finance_usd_m=5_000,
            net_debt_ebitda=6.0,
            interest_coverage_ratio=3.0,
            debt_equity_ratio=2.0,
            credit_rating=CreditRating.BBB_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=10,
            long_term_contract_revenue_pct=88,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=60,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=["GIC", "CPP Investments", "Microsoft"],
            industry="Data Centers / REIT",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=70_000,
        ),
    ),

    # ── TIER 4: Limited/Not Suitable ────────────────────────────────────────

    Company(
        name="Palantir Technologies",
        ticker="PLTR",
        description=(
            "Software analytics company. Asset-light model; minimal physical assets "
            "to SPV-finance. Revenue is growing but software contracts don't fit "
            "the asset-backed SPV model."
        ),
        comparable_deal=None,
        financials=FinancialMetrics(
            revenue_usd_m=2_900,
            revenue_growth_yoy_pct=27,
            revenue_growth_3yr_cagr_pct=22,
            ebitda_margin_pct=38,
            ebitda_margin_3yr_avg_pct=25,
            free_cash_flow_usd_m=1_100,
            recurring_revenue_pct=75,
            total_debt_usd_m=0,
            total_assets_usd_m=5_000,
            equity_usd_m=4_200,
            net_debt_usd_m=-4_000,  # Net cash
            annual_capex_usd_m=45,
            capex_revenue_pct=1.5,
            asset_value_to_finance_usd_m=50,  # Minimal hard assets
            net_debt_ebitda=0,
            interest_coverage_ratio=999,
            debt_equity_ratio=0,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=12,
            long_term_contract_revenue_pct=60,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.OTHER,
            asset_standardization_score=1,
            asset_residual_value_pct=5,
            technology_obsolescence_years=3,
            has_strategic_supplier_relationship=False,
            potential_backstop_entities=[],
            industry="Software / Government Analytics",
            headquarters_country="USA",
            publicly_traded=True,
            market_cap_usd_m=280_000,
        ),
    ),
]
