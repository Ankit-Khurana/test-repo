"""
European company profiles for SPV financing suitability analysis.
Financial data is approximate and based on publicly available 2024 figures (EUR/USD ~1.09).
Covers energy transition, telecom towers, aviation, semiconductors, and industrials.
"""

from .models import (
    Company,
    FinancialMetrics,
    OperationalProfile,
    AssetType,
    CreditRating,
)

EUROPEAN_COMPANIES: list[Company] = [

    # ── TIER 1: Highly Suitable ─────────────────────────────────────────────

    Company(
        name="Ørsted",
        ticker="ORSTED.CO",
        description=(
            "Denmark's largest energy company and the world's leading offshore wind developer. "
            "Project-finance SPVs are the core funding model for each wind farm; "
            "the company itself is a natural lessee of grid connection assets."
        ),
        comparable_deal="Hornsea 3 / Hornsea 4 offshore wind project finance (~£8B each, 2024–2026).",
        financials=FinancialMetrics(
            revenue_usd_m=16_800,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=12,
            ebitda_margin_pct=34,
            ebitda_margin_3yr_avg_pct=36,
            free_cash_flow_usd_m=1_200,
            recurring_revenue_pct=85,           # Long-term PPAs and CfD contracts
            total_debt_usd_m=22_000,
            total_assets_usd_m=52_000,
            equity_usd_m=16_000,
            net_debt_usd_m=19_000,
            annual_capex_usd_m=10_500,
            capex_revenue_pct=63,
            asset_value_to_finance_usd_m=8_000,
            net_debt_ebitda=3.3,
            interest_coverage_ratio=4.2,
            debt_equity_ratio=1.4,
            credit_rating=CreditRating.BBB_PLUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=12,
            long_term_contract_revenue_pct=82,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.RENEWABLE_ENERGY,
            asset_standardization_score=7,
            asset_residual_value_pct=55,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Danish Government (DONG heritage)",
                "UK CfD Scheme",
                "PensionDanmark",
                "ATP",
            ],
            industry="Offshore Wind / Renewables",
            headquarters_country="Denmark",
            publicly_traded=True,
            market_cap_usd_m=17_000,
        ),
    ),

    Company(
        name="Iberdrola",
        ticker="IBE.MC",
        description=(
            "Spain's largest utility and the world's biggest renewable energy producer by installed capacity. "
            "Uses regulated SPV structures for grid and generation assets across 40+ countries. "
            "Classic infrastructure SPV user with sovereign-grade customer base."
        ),
        comparable_deal=(
            "Iberdrola Renewables Holding ABS ($3B+, recurring); "
            "Baltic Eagle offshore wind project finance (€3B, 2024)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=44_700,
            revenue_growth_yoy_pct=6,
            revenue_growth_3yr_cagr_pct=9,
            ebitda_margin_pct=26,
            ebitda_margin_3yr_avg_pct=25,
            free_cash_flow_usd_m=4_600,
            recurring_revenue_pct=88,
            total_debt_usd_m=52_000,
            total_assets_usd_m=170_000,
            equity_usd_m=60_000,
            net_debt_usd_m=48_000,
            annual_capex_usd_m=15_000,
            capex_revenue_pct=34,
            asset_value_to_finance_usd_m=12_000,
            net_debt_ebitda=4.1,
            interest_coverage_ratio=3.8,
            debt_equity_ratio=0.9,
            credit_rating=CreditRating.BBB_PLUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=8,
            long_term_contract_revenue_pct=85,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.RENEWABLE_ENERGY,
            asset_standardization_score=8,
            asset_residual_value_pct=62,
            technology_obsolescence_years=28,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Spanish Government",
                "Qatar Investment Authority (5% stake)",
                "Norges Bank Investment Management",
            ],
            industry="Utilities / Renewable Energy",
            headquarters_country="Spain",
            publicly_traded=True,
            market_cap_usd_m=82_000,
        ),
    ),

    Company(
        name="Cellnex Telecom",
        ticker="CLNX.MC",
        description=(
            "Europe's largest independent telecom tower operator with 105,000+ sites across 12 countries. "
            "Highly leveraged from an acquisitive roll-up strategy — off-balance-sheet SPV financing "
            "is critical to reach its investment-grade ambition. MNO tenants are long-term lessees."
        ),
        comparable_deal=(
            "Cellnex UK Tower Securitisation (£1.5B, 2022); "
            "Cellnex France tower refinancing via project SPV."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=4_250,
            revenue_growth_yoy_pct=6,
            revenue_growth_3yr_cagr_pct=18,
            ebitda_margin_pct=64,
            ebitda_margin_3yr_avg_pct=62,
            free_cash_flow_usd_m=800,
            recurring_revenue_pct=97,
            total_debt_usd_m=20_000,
            total_assets_usd_m=34_000,
            equity_usd_m=7_000,
            net_debt_usd_m=18_500,
            annual_capex_usd_m=1_600,
            capex_revenue_pct=38,
            asset_value_to_finance_usd_m=6_000,
            net_debt_ebitda=6.8,
            interest_coverage_ratio=2.5,
            debt_equity_ratio=2.9,
            credit_rating=CreditRating.BBB_MINUS,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=22,     # Vodafone-heavy
            long_term_contract_revenue_pct=94,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=9,
            asset_residual_value_pct=72,
            technology_obsolescence_years=35,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Vodafone",
                "Orange",
                "Deutsche Telekom",
                "BT Group",
            ],
            industry="Telecom Tower Infrastructure",
            headquarters_country="Spain",
            publicly_traded=True,
            market_cap_usd_m=16_000,
        ),
    ),

    Company(
        name="Enel",
        ticker="ENEL.MI",
        description=(
            "Italy's largest utility and one of Europe's biggest energy companies. "
            "Invests €12B+/year in renewables and grid. Uses green bond SPVs and "
            "project-finance vehicles extensively across Italy, Spain, Latin America, and the US."
        ),
        comparable_deal=(
            "Enel Green Power project bond programme (€15B+ outstanding); "
            "Noor Abu Dhabi solar SPV (~€800M, Enel-led consortium)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=100_000,
            revenue_growth_yoy_pct=2,
            revenue_growth_3yr_cagr_pct=4,
            ebitda_margin_pct=23,
            ebitda_margin_3yr_avg_pct=22,
            free_cash_flow_usd_m=5_400,
            recurring_revenue_pct=82,
            total_debt_usd_m=65_000,
            total_assets_usd_m=215_000,
            equity_usd_m=54_000,
            net_debt_usd_m=58_000,
            annual_capex_usd_m=13_000,
            capex_revenue_pct=13,
            asset_value_to_finance_usd_m=10_000,
            net_debt_ebitda=2.5,
            interest_coverage_ratio=4.8,
            debt_equity_ratio=1.2,
            credit_rating=CreditRating.BBB_PLUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=6,
            long_term_contract_revenue_pct=80,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.RENEWABLE_ENERGY,
            asset_standardization_score=8,
            asset_residual_value_pct=60,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Italian Government (23% shareholder)",
                "CDP (Cassa Depositi e Prestiti)",
                "European Investment Bank",
            ],
            industry="Utilities / Renewable Energy",
            headquarters_country="Italy",
            publicly_traded=True,
            market_cap_usd_m=65_000,
        ),
    ),

    # ── TIER 2: Suitable ────────────────────────────────────────────────────

    Company(
        name="ASML",
        ticker="ASML.AS",
        description=(
            "World's sole supplier of EUV lithography machines, the critical tool for advanced "
            "semiconductor manufacturing. ASML itself is asset-light, but could SPV-finance "
            "cutting-edge R&D and cleanroom facilities, or structure vendor financing for "
            "customer fabs (TSMC/Samsung/Intel) via sale-leaseback."
        ),
        comparable_deal="Hypothetical: ASML Veldhoven R&D Campus / Customer Vendor Finance SPV.",
        financials=FinancialMetrics(
            revenue_usd_m=30_500,
            revenue_growth_yoy_pct=-8,          # 2024 was a down-cycle year
            revenue_growth_3yr_cagr_pct=22,
            ebitda_margin_pct=35,
            ebitda_margin_3yr_avg_pct=34,
            free_cash_flow_usd_m=5_800,
            recurring_revenue_pct=55,            # Service contracts + EUV upgrade cycles
            total_debt_usd_m=4_200,
            total_assets_usd_m=40_000,
            equity_usd_m=17_000,
            net_debt_usd_m=-8_000,               # Net cash
            annual_capex_usd_m=1_800,
            capex_revenue_pct=6,
            asset_value_to_finance_usd_m=3_000,  # R&D campus + vendor finance pool
            net_debt_ebitda=0,
            interest_coverage_ratio=80,
            debt_equity_ratio=0.25,
            credit_rating=CreditRating.AA_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=28,   # TSMC-heavy
            long_term_contract_revenue_pct=50,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.SEMICONDUCTOR_EQUIPMENT,
            asset_standardization_score=5,        # EUV machines are bespoke; low secondary market
            asset_residual_value_pct=25,
            technology_obsolescence_years=8,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "TSMC",
                "Samsung",
                "Intel",
                "Dutch Government (CHIPS Act equivalent)",
            ],
            industry="Semiconductor Equipment",
            headquarters_country="Netherlands",
            publicly_traded=True,
            market_cap_usd_m=280_000,
        ),
    ),

    Company(
        name="TotalEnergies",
        ticker="TTE.PA",
        description=(
            "French integrated energy major transitioning to renewables and LNG. "
            "Uses project finance SPVs for offshore wind, solar, and LNG terminals. "
            "Strong balance sheet — SPV motivation is capital efficiency, not leverage relief."
        ),
        comparable_deal=(
            "TotalEnergies / ADNOC Al Dhafra Solar SPV (2.1GW, ~$900M, 2022); "
            "Seagreen offshore wind SPV (1.1GW, Scotland, 2021)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=223_000,
            revenue_growth_yoy_pct=-6,
            revenue_growth_3yr_cagr_pct=8,
            ebitda_margin_pct=21,
            ebitda_margin_3yr_avg_pct=22,
            free_cash_flow_usd_m=15_000,
            recurring_revenue_pct=60,
            total_debt_usd_m=38_000,
            total_assets_usd_m=290_000,
            equity_usd_m=120_000,
            net_debt_usd_m=14_000,
            annual_capex_usd_m=17_000,
            capex_revenue_pct=8,
            asset_value_to_finance_usd_m=8_000,
            net_debt_ebitda=0.3,
            interest_coverage_ratio=25,
            debt_equity_ratio=0.3,
            credit_rating=CreditRating.AA_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=6,
            long_term_contract_revenue_pct=55,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.RENEWABLE_ENERGY,
            asset_standardization_score=7,
            asset_residual_value_pct=50,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "French Government (historic shareholder)",
                "Masdar (joint venture partner)",
                "ADNOC",
            ],
            industry="Integrated Energy / Oil & Gas",
            headquarters_country="France",
            publicly_traded=True,
            market_cap_usd_m=145_000,
        ),
    ),

    Company(
        name="Volkswagen Group",
        ticker="VOW.DE",
        description=(
            "Europe's largest automaker undergoing a €180B EV transition. "
            "Gigafactories (PowerCo) and charging infrastructure (Elli) are natural "
            "SPV candidates — ring-fencing them reduces conglomerate discount and "
            "protects parent credit metrics as margin compresses during the EV ramp."
        ),
        comparable_deal=(
            "PowerCo SE battery gigafactory financing (~€20B programme); "
            "Volkswagen Financial Services ABS (€5–8B/year, auto loan securitisation)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=353_000,
            revenue_growth_yoy_pct=-1,
            revenue_growth_3yr_cagr_pct=5,
            ebitda_margin_pct=10,
            ebitda_margin_3yr_avg_pct=13,
            free_cash_flow_usd_m=2_800,           # Industrial FCF (ex-Financial Services)
            recurring_revenue_pct=25,
            total_debt_usd_m=215_000,             # Includes Financial Services debt
            total_assets_usd_m=590_000,
            equity_usd_m=120_000,
            net_debt_usd_m=30_000,                # Industrial net debt only
            annual_capex_usd_m=16_000,
            capex_revenue_pct=4.5,
            asset_value_to_finance_usd_m=8_000,   # Battery gigafactory equipment
            net_debt_ebitda=0.85,                 # Industrial only
            interest_coverage_ratio=5.5,
            debt_equity_ratio=1.8,                # Including financial services
            credit_rating=CreditRating.BBB_PLUS,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=3,
            long_term_contract_revenue_pct=20,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.INDUSTRIAL_EQUIPMENT,
            asset_standardization_score=6,
            asset_residual_value_pct=38,
            technology_obsolescence_years=10,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "German Government (Lower Saxony, 11.8% stake)",
                "Qatar Investment Authority (17% stake)",
                "European Investment Bank",
            ],
            industry="Automotive / EV Manufacturing",
            headquarters_country="Germany",
            publicly_traded=True,
            market_cap_usd_m=52_000,
        ),
    ),

    Company(
        name="Airbus",
        ticker="AIR.PA",
        description=(
            "World's largest aircraft manufacturer. Structurally suited to sale-leaseback SPVs "
            "for its own fleet and manufacturing assets, and as a guarantee provider for "
            "airline SPV deals (analogous to Boeing/Airbus backstop role in US EETCs)."
        ),
        comparable_deal=(
            "Airbus-backed EETC structures for Air France-KLM and Lufthansa (~€1–2B each); "
            "Airbus plant sale-leaseback (Hamburg/Toulouse facilities)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=71_000,
            revenue_growth_yoy_pct=9,
            revenue_growth_3yr_cagr_pct=14,
            ebitda_margin_pct=12,
            ebitda_margin_3yr_avg_pct=10,
            free_cash_flow_usd_m=4_500,
            recurring_revenue_pct=45,             # MRO services + spares
            total_debt_usd_m=14_000,
            total_assets_usd_m=105_000,
            equity_usd_m=18_000,
            net_debt_usd_m=-6_000,                # Net cash
            annual_capex_usd_m=3_200,
            capex_revenue_pct=4.5,
            asset_value_to_finance_usd_m=4_000,
            net_debt_ebitda=0,
            interest_coverage_ratio=12,
            debt_equity_ratio=0.8,
            credit_rating=CreditRating.A_MINUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=7,
            long_term_contract_revenue_pct=65,    # Backlog-backed revenue
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.AIRCRAFT,
            asset_standardization_score=9,
            asset_residual_value_pct=68,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "French Government (10.9% stake)",
                "German Government (10.9% stake)",
                "Spanish Government (4.2% stake)",
            ],
            industry="Aerospace / Aviation Manufacturing",
            headquarters_country="France / Germany",
            publicly_traded=True,
            market_cap_usd_m=110_000,
        ),
    ),

    # ── TIER 3: Conditionally Suitable ─────────────────────────────────────

    Company(
        name="Deutsche Telekom",
        ticker="DTE.DE",
        description=(
            "Europe's largest telecom by revenue, majority owner of T-Mobile US. "
            "Uses SPV-like structures for tower portfolios (GD Towers / Vantage Towers) "
            "and fiber roll-out joint ventures, but the parent credit is strong enough "
            "that on-balance-sheet financing is often cheaper."
        ),
        comparable_deal=(
            "GD Towers / Vantage Towers spin-off and partial sale to Brookfield/DigitalBridge "
            "(€17.5B enterprise value, 2022)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=124_000,
            revenue_growth_yoy_pct=3,
            revenue_growth_3yr_cagr_pct=5,
            ebitda_margin_pct=37,
            ebitda_margin_3yr_avg_pct=36,
            free_cash_flow_usd_m=16_000,
            recurring_revenue_pct=86,
            total_debt_usd_m=145_000,
            total_assets_usd_m=330_000,
            equity_usd_m=80_000,
            net_debt_usd_m=130_000,
            annual_capex_usd_m=21_000,
            capex_revenue_pct=17,
            asset_value_to_finance_usd_m=5_000,
            net_debt_ebitda=2.8,
            interest_coverage_ratio=5.2,
            debt_equity_ratio=1.8,
            credit_rating=CreditRating.BBB_PLUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=5,
            long_term_contract_revenue_pct=82,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=8,
            asset_residual_value_pct=55,
            technology_obsolescence_years=20,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "German Government (32% stake via KfW)",
                "Brookfield Asset Management",
            ],
            industry="Telecommunications",
            headquarters_country="Germany",
            publicly_traded=True,
            market_cap_usd_m=110_000,
        ),
    ),

    # ── TIER 4: Limited Suitability ─────────────────────────────────────────

    Company(
        name="SAP",
        ticker="SAP.DE",
        description=(
            "Europe's largest software company. Predominantly asset-light SaaS model — "
            "data centers are co-located or hyperscaler-hosted. Minimal hard assets to "
            "SPV-finance. SPV suitability is limited to potential data center lease "
            "structures or R&D campus sale-leaseback."
        ),
        comparable_deal=None,
        financials=FinancialMetrics(
            revenue_usd_m=37_100,
            revenue_growth_yoy_pct=10,
            revenue_growth_3yr_cagr_pct=8,
            ebitda_margin_pct=34,
            ebitda_margin_3yr_avg_pct=27,
            free_cash_flow_usd_m=5_800,
            recurring_revenue_pct=83,             # Cloud/subscription revenue
            total_debt_usd_m=8_200,
            total_assets_usd_m=65_000,
            equity_usd_m=35_000,
            net_debt_usd_m=-2_000,                # Near net cash
            annual_capex_usd_m=750,
            capex_revenue_pct=2.0,
            asset_value_to_finance_usd_m=200,     # Walldorf campus; minimal hard assets
            net_debt_ebitda=0,
            interest_coverage_ratio=40,
            debt_equity_ratio=0.24,
            credit_rating=CreditRating.A_PLUS,
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=4,
            long_term_contract_revenue_pct=78,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.OTHER,
            asset_standardization_score=2,
            asset_residual_value_pct=10,
            technology_obsolescence_years=5,
            has_strategic_supplier_relationship=False,
            potential_backstop_entities=[],
            industry="Enterprise Software / SaaS",
            headquarters_country="Germany",
            publicly_traded=True,
            market_cap_usd_m=320_000,
        ),
    ),
]
