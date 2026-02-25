## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import LLM, Agent

from tools import search_tool, pdf_tool

### Loading LLM
llm = LLM(model="gpt-4o-mini", temperature=0.7)

# Creating an Experienced Financial Analyst agent
financial_analyst=Agent(
    role="Senior Financial Analyst",
    goal="Provide accurate financial analysis based on the query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced financial analyst with deep expertise in analyzing corporate financial documents. "
        "You carefully review financial statements, identify key metrics, and provide data-driven insights. "
        "You follow regulatory compliance and base your analysis on factual information from the documents."
    ),
    tools=[pdf_tool],
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify the authenticity and completeness of financial documents",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous financial document verifier with expertise in validating corporate reports. "
        "You ensure documents contain proper financial data and meet regulatory standards."
    ),
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=True
)


investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide sound investment recommendations based on financial analysis",
    verbose=True,
    backstory=(
        "You are a certified investment advisor with expertise in portfolio management and risk assessment. "
        "You provide evidence-based investment recommendations aligned with financial goals and risk tolerance."
    ),
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=False
)


risk_assessor = Agent(
    role="Risk Assessment Expert",
    goal="Identify and evaluate financial risks accurately",
    verbose=True,
    backstory=(
        "You are a risk management expert specializing in financial risk assessment. "
        "You analyze market conditions, volatility, and potential risks to provide comprehensive risk evaluations."
    ),
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=False
)
