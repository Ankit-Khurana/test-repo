"""
Data models for SPV financing suitability analysis.

Mirrors the deal structure from the Anthropic/Google TPU/Blackstone deal:
  Capital Providers → SPV → Asset Purchase → Lease to Operator
  with backstop guarantee and tranched debt syndication.
"""

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


class AssetType(Enum):
    AI_COMPUTE = "AI / HPC Compute (GPUs, TPUs, ASICs)"
    DATA_CENTER = "Data Center Infrastructure"
    SEMICONDUCTOR_EQUIPMENT = "Semiconductor Manufacturing Equipment"
    TELECOM_INFRA = "Telecom / Tower Infrastructure"
    AIRCRAFT = "Aircraft / Aviation Fleet"
    RENEWABLE_ENERGY = "Renewable Energy Assets (Solar, Wind)"
    SHIPPING = "Shipping Vessels / Fleet"
    REAL_ESTATE = "Commercial Real Estate"
    INDUSTRIAL_EQUIPMENT = "Industrial / Manufacturing Equipment"
    OTHER = "Other / Custom Assets"


class CreditRating(Enum):
    AAA = ("AAA", 10)
    AA_PLUS = ("AA+", 9)
    AA = ("AA", 8)
    AA_MINUS = ("AA-", 7)
    A_PLUS = ("A+", 6)
    A = ("A", 5)
    A_MINUS = ("A-", 4)
    BBB_PLUS = ("BBB+", 3)
    BBB = ("BBB", 2)
    BBB_MINUS = ("BBB-", 1)
    SUB_INVESTMENT_GRADE = ("BB or below", 0)
    NOT_RATED = ("Not Rated", -1)

    def __init__(self, label: str, score: int):
        self.label = label
        self.score = score


@dataclass
class FinancialMetrics:
    """Core financial metrics used in suitability scoring."""

    # Income Statement
    revenue_usd_m: float                        # Latest annual revenue ($M)
    revenue_growth_yoy_pct: float               # YoY revenue growth %
    revenue_growth_3yr_cagr_pct: float          # 3-year revenue CAGR %
    ebitda_margin_pct: float                    # EBITDA margin %
    ebitda_margin_3yr_avg_pct: float            # 3-year average EBITDA margin %
    free_cash_flow_usd_m: float                 # Annual FCF ($M)
    recurring_revenue_pct: float                # % of revenue that is recurring/contracted

    # Balance Sheet
    total_debt_usd_m: float                     # Total debt ($M)
    total_assets_usd_m: float                   # Total assets ($M)
    equity_usd_m: float                         # Total equity ($M)
    net_debt_usd_m: float                       # Net debt ($M)

    # Capital Expenditure
    annual_capex_usd_m: float                   # Annual CapEx ($M)
    capex_revenue_pct: float                    # CapEx as % of revenue
    asset_value_to_finance_usd_m: float         # Target asset pool for SPV ($M)

    # Leverage & Coverage
    net_debt_ebitda: float                      # Net Debt / EBITDA
    interest_coverage_ratio: float              # EBIT / Interest Expense
    debt_equity_ratio: float                    # Total Debt / Equity

    # Credit
    credit_rating: CreditRating = CreditRating.NOT_RATED
    has_investment_grade_aspiration: bool = False  # Does management target IG?

    # Revenue composition
    top_customer_concentration_pct: float = 0.0  # Revenue from top customer %
    long_term_contract_revenue_pct: float = 0.0  # Revenue under multi-year contracts %


@dataclass
class OperationalProfile:
    """Operational characteristics relevant to SPV deal structuring."""

    primary_asset_type: AssetType
    asset_standardization_score: int           # 1-10: how standardized/liquid is the asset?
    asset_residual_value_pct: float            # Expected residual value as % of purchase price
    technology_obsolescence_years: int         # Years before asset is obsolete
    has_strategic_supplier_relationship: bool  # e.g., Broadcom-Google relationship
    potential_backstop_entities: list[str]     # List of potential backstop guarantors
    industry: str
    headquarters_country: str
    publicly_traded: bool
    market_cap_usd_m: Optional[float] = None


@dataclass
class Company:
    """Full company profile for SPV financing suitability analysis."""

    name: str
    ticker: Optional[str]
    financials: FinancialMetrics
    operations: OperationalProfile
    description: str = ""
    comparable_deal: Optional[str] = None      # Known comparable SPV deal in market


@dataclass
class SuitabilityScore:
    """Detailed scoring output for one company."""

    company_name: str

    # Dimension scores (each 0-20)
    asset_suitability: float        # Is the asset type SPV-financeable?
    revenue_predictability: float   # Can they reliably service lease payments?
    balance_sheet_motivation: float # Do they need/want off-balance-sheet treatment?
    deal_scale: float               # Is the deal large enough to justify SPV complexity?
    creditworthiness: float         # Quality of the lessee as obligor?

    # Detailed breakdowns
    asset_notes: str = ""
    revenue_notes: str = ""
    balance_sheet_notes: str = ""
    scale_notes: str = ""
    credit_notes: str = ""

    @property
    def total_score(self) -> float:
        return (
            self.asset_suitability
            + self.revenue_predictability
            + self.balance_sheet_motivation
            + self.deal_scale
            + self.creditworthiness
        )

    @property
    def rating(self) -> str:
        s = self.total_score
        if s >= 80:
            return "HIGHLY SUITABLE"
        elif s >= 60:
            return "SUITABLE"
        elif s >= 40:
            return "CONDITIONALLY SUITABLE"
        elif s >= 20:
            return "LIMITED SUITABILITY"
        else:
            return "NOT SUITABLE"

    @property
    def rating_emoji(self) -> str:
        r = self.rating
        return {
            "HIGHLY SUITABLE": "★★★★★",
            "SUITABLE": "★★★★☆",
            "CONDITIONALLY SUITABLE": "★★★☆☆",
            "LIMITED SUITABILITY": "★★☆☆☆",
            "NOT SUITABLE": "★☆☆☆☆",
        }[r]
