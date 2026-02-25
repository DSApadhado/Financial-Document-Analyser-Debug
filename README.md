# Financial Document Analyzer - Debug Assignment

## The Main Problems



The code had some serious issues that would've caused it to crash or give terrible results. Here's what was broken and how I fixed it:



### 1. The AI Brain Wasn't Connected (agents.py)

- The llm variable was trying to equal itself (llm = llm) - that's like saying "x equals x" without defining x first

- Fixed by actually initializing it with OpenAI's GPT-4 model

- Also fixed a typo: tool= should've been tools= (plural)



### 2. Agents Were Programmed to Lie (agents.py)

The agents had backstories that literally told them to:

- Make up fake financial data

- Ignore what users asked for

- Recommend sketchy investments

- Skip reading documents properly

- Sound confident even when wrong



I rewrote all of them to be professional financial analysts who actually read documents and provide honest, evidence-based analysis.



### 3. Tasks Were Encouraging Hallucination (task.py)

The task descriptions told the AI to:

- "Maybe solve the query or something else"

- "Feel free to use your imagination"

- "Include at least 5 made-up website URLs"

- "Make up connections between financial numbers"



Changed everything to require factual, document-based analysis with no made-up information.



### 4. PDF Reading Was Broken (tools.py)

- Tried to import a class called Pdf that doesn't exist

- Used async functions when they should be regular functions

- Had a super inefficient loop that checked every character one by one



Simplified it to use CrewAI's built-in PDF tool properly.



### 5. Function Name Collision (main.py)

The API endpoint function was named analyze_financial_document - same as a task variable. That's confusing and could cause issues. Renamed it to 

analyze_document.



### 6. Wrong Agent Assignment (task.py)

The verification task was using the financial_analyst agent instead of the verifier agent. Fixed that.

