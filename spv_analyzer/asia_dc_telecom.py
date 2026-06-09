"""
Asian data centre and telecom tower companies for SPV suitability analysis.

Regional structural notes:
  - Japan/Korea: IG corporate issuers; SPV motivation is capital efficiency, not rating relief.
  - China: State-owned enterprise (SOE) backstop replaces corporate guarantee;
    PBOC / policy bank funding often competes with SPV on cost, but offshore
    USD/EUR tranching opens new investor bases.
  - Southeast Asia (SG/MY/TH/ID): Sovereign wealth funds (GIC, Temasek, Khazanah)
    are natural backstop providers; SGX-listed REITs provide an established
    forward-funding infrastructure.
  - India: SEBI-regulated InvIT (Infrastructure Investment Trust) is the local
    equivalent of an SPV structure; Indus Towers / ATC India already use this.
  - Australia: ASX-listed data centre operators have strong hyperscaler pre-leases
    and are the most direct analog to the Anthropic deal in Asia-Pacific.

Financial data: approximate 2024 figures.
USD/AUD ~0.65, USD/SGD ~0.74, USD/JPY ~150, USD/INR ~84, USD/CNY ~7.1.
"""

from .models import (
    Company,
    FinancialMetrics,
    OperationalProfile,
    AssetType,
    CreditRating,
)

ASIA_DC_TELECOM: list[Company] = [

    # ── Australia ────────────────────────────────────────────────────────────

    Company(
        name="NEXTDC",
        ticker="NXT.ASX",
        description=(
            "Australia's leading hyperscale data centre operator with 17 facilities "
            "across Sydney, Melbourne, Brisbane, Perth, and Canberra, plus international "
            "expansion. Carrying A$4.6B in debt to fund an A$10B+ construction pipeline "
            "pre-leased to AWS, Microsoft, Google, and Macquarie. The most direct Asia-Pacific "
            "analog to the Anthropic/Blackstone forward-funding SPV structure."
        ),
        comparable_deal=(
            "NEXTDC S4 Sydney data centre forward-funding ($2B+ construction, "
            "Microsoft anchor pre-lease, 2024). AirTrunk (competitor) acquired by "
            "Blackstone for A$24B (Sep 2024) — confirms the market thesis."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=280,
            revenue_growth_yoy_pct=20,
            revenue_growth_3yr_cagr_pct=22,
            ebitda_margin_pct=52,
            ebitda_margin_3yr_avg_pct=50,
            free_cash_flow_usd_m=-800,           # FCF negative: heavy capex ramp
            recurring_revenue_pct=90,            # Colocation / hyperscaler leases
            total_debt_usd_m=3_000,
            total_assets_usd_m=5_800,
            equity_usd_m=2_500,
            net_debt_usd_m=2_700,
            annual_capex_usd_m=1_100,
            capex_revenue_pct=393,
            asset_value_to_finance_usd_m=2_000,
            net_debt_ebitda=18.5,                # Ramp-up phase; asset-backed
            interest_coverage_ratio=1.5,
            debt_equity_ratio=1.2,
            credit_rating=CreditRating.SUB_INVESTMENT_GRADE,   # S&P BB+
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=35,   # AWS / Microsoft together
            long_term_contract_revenue_pct=82,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=55,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "AWS (anchor tenant / pre-lease)",
                "Microsoft Azure",
                "Google Cloud",
                "Macquarie Group (Australian institutional anchor)",
            ],
            industry="Hyperscale Data Centres",
            headquarters_country="Australia",
            publicly_traded=True,
            market_cap_usd_m=5_500,
        ),
    ),

    # ── Singapore ────────────────────────────────────────────────────────────

    Company(
        name="Keppel DC REIT",
        ticker="AJBU.SGX",
        description=(
            "Singapore's first and largest data centre REIT with 23 assets across "
            "Singapore, Germany, the Netherlands, Italy, Ireland, the UK, Malaysia, and Australia. "
            "Listed on SGX with Keppel Corporation (BBB+) as sponsor. The REIT structure "
            "itself is functionally an SPV; fresh asset-level SPVs would let it finance "
            "AI-upgrade capex on its existing portfolio off-balance-sheet."
        ),
        comparable_deal=(
            "Keppel DC REIT Singapore Campus 1 asset refinancing ($600M, 2023); "
            "Keppel DC Singapore 7 development (€300M, Germany, forward-funded)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=230,
            revenue_growth_yoy_pct=3,
            revenue_growth_3yr_cagr_pct=12,
            ebitda_margin_pct=78,
            ebitda_margin_3yr_avg_pct=76,
            free_cash_flow_usd_m=120,
            recurring_revenue_pct=96,            # Long WALE ~7yrs
            total_debt_usd_m=2_300,
            total_assets_usd_m=4_800,
            equity_usd_m=2_100,
            net_debt_usd_m=2_000,
            annual_capex_usd_m=250,
            capex_revenue_pct=109,
            asset_value_to_finance_usd_m=1_500,
            net_debt_ebitda=11.2,               # REIT-typical leverage
            interest_coverage_ratio=2.9,
            debt_equity_ratio=1.1,
            credit_rating=CreditRating.NOT_RATED,  # Parent Keppel Corp = BBB+
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=15,  # DBS Bank / GovTech SG
            long_term_contract_revenue_pct=88,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=9,
            asset_residual_value_pct=65,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Keppel Corporation (BBB+ sponsor)",
                "GIC Private Limited (Singaporean SWF)",
                "Temasek Holdings",
            ],
            industry="Data Centre REIT",
            headquarters_country="Singapore",
            publicly_traded=True,
            market_cap_usd_m=2_800,
        ),
    ),

    Company(
        name="ST Telemedia Global Data Centres",
        ticker=None,
        description=(
            "One of Asia's largest data centre operators, owned by Singapore Technologies "
            "Telemedia (ST Engineering subsidiary) and backed by Temasek Holdings. "
            "Operates 75+ data centres across Singapore, UK, Germany, India, and China. "
            "Strong SOE-equivalent backing gives investment-grade lessee quality "
            "despite being unrated. Key candidate for hyperscale forward-funding SPVs in Asia."
        ),
        comparable_deal=(
            "STT GDC Yen Phong Data Centre, Vietnam (forward-funded, $300M, 2023); "
            "STT GDC India hyperscale programme (~$4B pipeline, 2024–2027)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=900,
            revenue_growth_yoy_pct=18,
            revenue_growth_3yr_cagr_pct=22,
            ebitda_margin_pct=55,
            ebitda_margin_3yr_avg_pct=52,
            free_cash_flow_usd_m=-300,
            recurring_revenue_pct=88,
            total_debt_usd_m=3_500,
            total_assets_usd_m=7_000,
            equity_usd_m=3_000,
            net_debt_usd_m=3_200,
            annual_capex_usd_m=1_500,
            capex_revenue_pct=167,
            asset_value_to_finance_usd_m=3_000,
            net_debt_ebitda=6.5,
            interest_coverage_ratio=2.8,
            debt_equity_ratio=1.2,
            credit_rating=CreditRating.NOT_RATED,  # Effectively IG via Temasek parent
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=18,
            long_term_contract_revenue_pct=82,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=58,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Temasek Holdings (ultimate owner)",
                "ST Engineering / ST Telemedia",
                "GIC Private Limited",
            ],
            industry="Hyperscale & Colocation Data Centres",
            headquarters_country="Singapore",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),

    # ── India ────────────────────────────────────────────────────────────────

    Company(
        name="Indus Towers",
        ticker="INDUSTOWER.NSE",
        description=(
            "India's largest telecom tower company with 226,000+ towers, majority-owned "
            "by Bharti Airtel (53%). The Jio-driven 4G/5G rollout creates structural "
            "demand for new sites. Indus has already used an InvIT (Infrastructure "
            "Investment Trust) — India's SEBI-regulated SPV equivalent — and is the "
            "most market-ready Indian candidate for international SPV financing."
        ),
        comparable_deal=(
            "Bharti Airtel / Indus Towers InvIT programme (SEBI-approved, ~₹5,000Cr); "
            "ATC India tower portfolio sale to Brookfield (~$1.9B, 2024)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=1_020,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=3,
            ebitda_margin_pct=52,
            ebitda_margin_3yr_avg_pct=50,
            free_cash_flow_usd_m=380,
            recurring_revenue_pct=98,
            total_debt_usd_m=1_400,
            total_assets_usd_m=5_000,
            equity_usd_m=3_200,
            net_debt_usd_m=800,
            annual_capex_usd_m=380,
            capex_revenue_pct=37,
            asset_value_to_finance_usd_m=2_000,
            net_debt_ebitda=1.5,
            interest_coverage_ratio=6.5,
            debt_equity_ratio=0.44,
            credit_rating=CreditRating.NOT_RATED,  # ~BBB equivalent (CRISIL AAA local)
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=53,  # Airtel majority
            long_term_contract_revenue_pct=95,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=9,
            asset_residual_value_pct=65,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Bharti Airtel (53% shareholder + anchor tenant)",
                "Vodafone Idea",
                "Brookfield Asset Management (established buyer)",
            ],
            industry="Telecom Tower Infrastructure",
            headquarters_country="India",
            publicly_traded=True,
            market_cap_usd_m=10_500,
        ),
    ),

    Company(
        name="CtrlS Datacenters",
        ticker=None,
        description=(
            "India's largest hyperscale data centre operator by owned capacity, "
            "with a 400MW+ expansion programme serving AWS, Microsoft, and Google. "
            "India's data centre market is growing at 20%+ CAGR driven by digital "
            "India initiatives and localization requirements. CtrlS is the "
            "best-positioned private Indian data centre company for a Blackstone-style "
            "forward-funding SPV given its hyperscaler anchor tenants."
        ),
        comparable_deal=(
            "CtrlS / AWS forward-funding programme, Hyderabad (~₹10,000Cr pipeline, 2024); "
            "Blackstone / Lumina CloudInfra data centre acquisition (~$1.5B, India, 2024)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=320,
            revenue_growth_yoy_pct=28,
            revenue_growth_3yr_cagr_pct=35,
            ebitda_margin_pct=48,
            ebitda_margin_3yr_avg_pct=42,
            free_cash_flow_usd_m=-400,
            recurring_revenue_pct=85,
            total_debt_usd_m=1_800,
            total_assets_usd_m=3_200,
            equity_usd_m=1_200,
            net_debt_usd_m=1_600,
            annual_capex_usd_m=900,
            capex_revenue_pct=281,
            asset_value_to_finance_usd_m=1_500,
            net_debt_ebitda=10.4,
            interest_coverage_ratio=1.8,
            debt_equity_ratio=1.5,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=30,  # AWS anchor
            long_term_contract_revenue_pct=80,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=7,
            asset_residual_value_pct=50,
            technology_obsolescence_years=20,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "AWS (anchor tenant)",
                "Microsoft Azure",
                "Google Cloud",
                "Government of Telangana (strategic support)",
            ],
            industry="Hyperscale Data Centres",
            headquarters_country="India",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),

    # ── China / Hong Kong ────────────────────────────────────────────────────

    Company(
        name="China Tower Corporation",
        ticker="0788.HK",
        description=(
            "World's largest tower company by site count with 2.1M+ tower sites, "
            "jointly owned by China Mobile, China Unicom, and China Telecom. "
            "State-owned enterprise structure means sovereign backstop is implicit. "
            "Offshore USD SPV issuance would diversify its funding base away from "
            "onshore CNY bonds and unlock European/US institutional investors."
        ),
        comparable_deal=(
            "China Tower Corp A-share / H-share refinancing (~¥35B/year); "
            "CTIC / CDB infrastructure bond programme (offshore USD SPV, comparable)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=13_300,
            revenue_growth_yoy_pct=4,
            revenue_growth_3yr_cagr_pct=5,
            ebitda_margin_pct=65,
            ebitda_margin_3yr_avg_pct=64,
            free_cash_flow_usd_m=3_500,
            recurring_revenue_pct=98,
            total_debt_usd_m=28_000,
            total_assets_usd_m=70_000,
            equity_usd_m=33_000,
            net_debt_usd_m=24_000,
            annual_capex_usd_m=5_500,
            capex_revenue_pct=41,
            asset_value_to_finance_usd_m=8_000,
            net_debt_ebitda=2.8,
            interest_coverage_ratio=5.2,
            debt_equity_ratio=0.85,
            credit_rating=CreditRating.A,        # Fitch A / Moody's A3
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=42,   # China Mobile
            long_term_contract_revenue_pct=98,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=9,
            asset_residual_value_pct=65,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "China Mobile (shareholder + anchor)",
                "China Unicom (shareholder + anchor)",
                "China Telecom (shareholder + anchor)",
                "Ministry of Finance PRC (ultimate state owner)",
            ],
            industry="Telecom Tower Infrastructure (State-Owned)",
            headquarters_country="China",
            publicly_traded=True,
            market_cap_usd_m=22_000,
        ),
    ),

    Company(
        name="GDS Holdings",
        ticker="GDS / 9698.HK",
        description=(
            "China's second-largest data centre operator by revenue with 100+ facilities. "
            "Expanding internationally via GDS International (Southeast Asia). "
            "Sub-IG credit but strong anchor tenants (Alibaba, ByteDance, Tencent). "
            "High motivation to use international SPV structures to reduce USD "
            "funding costs and diversify away from expensive onshore CNY borrowing."
        ),
        comparable_deal=(
            "GDS International Series A financing ($230M, Hillhouse + Temasek, 2022); "
            "GDS / STT GDC joint venture data centres, Malaysia and Indonesia."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=1_400,
            revenue_growth_yoy_pct=8,
            revenue_growth_3yr_cagr_pct=15,
            ebitda_margin_pct=40,
            ebitda_margin_3yr_avg_pct=38,
            free_cash_flow_usd_m=-500,
            recurring_revenue_pct=88,
            total_debt_usd_m=6_500,
            total_assets_usd_m=10_000,
            equity_usd_m=3_000,
            net_debt_usd_m=5_800,
            annual_capex_usd_m=1_200,
            capex_revenue_pct=86,
            asset_value_to_finance_usd_m=3_000,
            net_debt_ebitda=10.4,
            interest_coverage_ratio=1.8,
            debt_equity_ratio=2.2,
            credit_rating=CreditRating.SUB_INVESTMENT_GRADE,  # B+, improving
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=32,  # Alibaba Cloud
            long_term_contract_revenue_pct=82,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=50,
            technology_obsolescence_years=20,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Alibaba Cloud (anchor + strategic investor)",
                "ByteDance",
                "Tencent Cloud",
                "STT GDC / Temasek (JV partner)",
            ],
            industry="Hyperscale & Colocation Data Centres",
            headquarters_country="China",
            publicly_traded=True,
            market_cap_usd_m=2_500,
        ),
    ),

    # ── Japan ────────────────────────────────────────────────────────────────

    Company(
        name="NTT Communications / e-shelter",
        ticker="9432.T (parent)",
        description=(
            "NTT Ltd's global data centre arm, operating 160+ data centres across "
            "20+ countries including the e-shelter brand in Germany and Gyron in the UK. "
            "Parent NTT Corporation is A-rated. Massive AI-driven expansion plan ($3.3B "
            "IOWN investment). SPV financing would let NTT separate data centre balance "
            "sheet from parent telecoms to access specialised data centre capital."
        ),
        comparable_deal=(
            "NTT DATA Centres EMEA bond programme (~€2B); "
            "NTT / Brookfield data centre JV Singapore ($1.2B, 2023)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=2_800,            # NTT Ltd global data centre segment
            revenue_growth_yoy_pct=12,
            revenue_growth_3yr_cagr_pct=14,
            ebitda_margin_pct=48,
            ebitda_margin_3yr_avg_pct=46,
            free_cash_flow_usd_m=500,
            recurring_revenue_pct=85,
            total_debt_usd_m=8_000,
            total_assets_usd_m=15_000,
            equity_usd_m=6_000,
            net_debt_usd_m=7_000,
            annual_capex_usd_m=2_500,
            capex_revenue_pct=89,
            asset_value_to_finance_usd_m=4_000,
            net_debt_ebitda=5.2,
            interest_coverage_ratio=3.5,
            debt_equity_ratio=1.3,
            credit_rating=CreditRating.A,    # NTT parent = Moody's A3 / S&P A-
            has_investment_grade_aspiration=False,
            top_customer_concentration_pct=12,
            long_term_contract_revenue_pct=80,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=58,
            technology_obsolescence_years=25,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "NTT Corporation (A-rated parent)",
                "Brookfield Asset Management (JV partner)",
                "Japanese Government (strategic infrastructure)",
            ],
            industry="Global Data Centres / Telecoms",
            headquarters_country="Japan",
            publicly_traded=False,           # NTT Ltd is private; parent NTT Corp listed
            market_cap_usd_m=None,
        ),
    ),

    # ── Southeast Asia ───────────────────────────────────────────────────────

    Company(
        name="edotco Group",
        ticker=None,
        description=(
            "Southeast Asia's largest homegrown tower company with 50,000+ towers "
            "across Malaysia, Bangladesh, Pakistan, Myanmar, Cambodia, Sri Lanka, and "
            "the Philippines. Owned by Axiata Group (BBB- rated). Structurally similar "
            "to Helios Towers: sub-IG parent, high-quality long-term MNO leases, "
            "and strong motivation to use SPV structures to access international capital "
            "at investment-grade pricing."
        ),
        comparable_deal=(
            "edotco Bangladesh tower securitisation (~$500M, 2023); "
            "Axiata / Telenor merger creates anchor MNO tenants across markets."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=700,
            revenue_growth_yoy_pct=12,
            revenue_growth_3yr_cagr_pct=15,
            ebitda_margin_pct=58,
            ebitda_margin_3yr_avg_pct=56,
            free_cash_flow_usd_m=120,
            recurring_revenue_pct=97,
            total_debt_usd_m=2_500,
            total_assets_usd_m=4_500,
            equity_usd_m=1_500,
            net_debt_usd_m=2_200,
            annual_capex_usd_m=300,
            capex_revenue_pct=43,
            asset_value_to_finance_usd_m=1_500,
            net_debt_ebitda=5.4,
            interest_coverage_ratio=2.8,
            debt_equity_ratio=1.7,
            credit_rating=CreditRating.NOT_RATED,   # ~BB equivalent
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=30,  # Axiata's own MNOs
            long_term_contract_revenue_pct=95,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.TELECOM_INFRA,
            asset_standardization_score=8,
            asset_residual_value_pct=60,
            technology_obsolescence_years=30,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Axiata Group (BBB- parent)",
                "Telenor (strategic JV partner)",
                "Khazanah Nasional (Malaysian SWF, Axiata shareholder)",
            ],
            industry="Telecom Tower Infrastructure (SE Asia)",
            headquarters_country="Malaysia",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),

    Company(
        name="Bridge Data Centres (Asia)",
        ticker=None,
        description=(
            "Hyperscale data centre developer operating in Malaysia, Indonesia, Thailand, "
            "and India. Backed by Warburg Pincus and Microsoft. Microsoft's anchor tenant "
            "relationships and committed CapEx in Southeast Asia (€3.2B investment "
            "announced 2024) create ideal forward-funding SPV conditions — the lessee "
            "credit is effectively Microsoft, not Bridge."
        ),
        comparable_deal=(
            "Bridge / Microsoft Malaysia hyperscale campus, Cyberjaya (~$1B, 2024); "
            "Bridge Data Centres Indonesia, Jakarta (forward-funded, ~$600M, 2024)."
        ),
        financials=FinancialMetrics(
            revenue_usd_m=400,
            revenue_growth_yoy_pct=50,
            revenue_growth_3yr_cagr_pct=70,
            ebitda_margin_pct=50,
            ebitda_margin_3yr_avg_pct=44,
            free_cash_flow_usd_m=-600,
            recurring_revenue_pct=88,           # Microsoft / hyperscaler pre-leases
            total_debt_usd_m=2_000,
            total_assets_usd_m=4_000,
            equity_usd_m=2_000,
            net_debt_usd_m=1_800,
            annual_capex_usd_m=1_200,
            capex_revenue_pct=300,
            asset_value_to_finance_usd_m=2_500,
            net_debt_ebitda=9.0,
            interest_coverage_ratio=1.8,
            debt_equity_ratio=1.0,
            credit_rating=CreditRating.NOT_RATED,
            has_investment_grade_aspiration=True,
            top_customer_concentration_pct=50,  # Microsoft-dominated
            long_term_contract_revenue_pct=85,
        ),
        operations=OperationalProfile(
            primary_asset_type=AssetType.DATA_CENTER,
            asset_standardization_score=8,
            asset_residual_value_pct=55,
            technology_obsolescence_years=22,
            has_strategic_supplier_relationship=True,
            potential_backstop_entities=[
                "Microsoft (anchor tenant — committed $3.2B SEA investment)",
                "Warburg Pincus (PE sponsor)",
                "Malaysian Government / MDEC (strategic digital infra)",
            ],
            industry="Hyperscale Data Centres (SE Asia)",
            headquarters_country="Malaysia / Singapore",
            publicly_traded=False,
            market_cap_usd_m=None,
        ),
    ),
]
