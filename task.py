## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier
from tools import search_tool, pdf_tool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Analyze the financial document to answer the user's query: {query}\n\
Read the financial document carefully and extract relevant financial metrics.\n\
Provide accurate analysis based on the data in the document.\n\
Identify key financial indicators and trends.\n\
Base all conclusions on factual information from the document.",

    expected_output="""Provide a comprehensive financial analysis including:
- Key financial metrics and ratios
- Revenue and profitability trends
- Balance sheet highlights
- Cash flow analysis
- Market position and competitive insights
All information must be factual and sourced from the document.""",

    agent=financial_analyst,
    tools=[pdf_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Analyze the financial data and provide investment recommendations based on the query: {query}\n\
Review key financial metrics and ratios from the document.\n\
Assess the company's financial health and growth potential.\n\
Provide evidence-based investment insights.",

    expected_output="""Provide investment analysis including:
- Financial strength assessment
- Growth opportunities and risks
- Valuation considerations
- Investment recommendation with supporting rationale
All recommendations must be based on factual financial data.""",

    agent=financial_analyst,
    tools=[pdf_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Conduct risk assessment based on the financial document for query: {query}\n\
Identify financial risks and market vulnerabilities.\n\
Assess liquidity, solvency, and operational risks.\n\
Provide evidence-based risk evaluation.",

    expected_output="""Provide comprehensive risk assessment:
- Key financial risks identified
- Market and industry risks
- Operational and liquidity risks
- Risk mitigation recommendations
All assessments must be based on factual data from the document.""",

    agent=financial_analyst,
    tools=[pdf_tool],
    async_execution=False,
)

    
verification = Task(
    description="Verify that the document is a valid financial document and contains proper financial data.\n\
Check for required financial statements and disclosures.\n\
Validate data completeness and format.",

    expected_output="Verification report confirming document type, completeness, and data quality.\n\
List any missing or incomplete sections.",

    agent=verifier,
    tools=[pdf_tool],
    async_execution=False
)