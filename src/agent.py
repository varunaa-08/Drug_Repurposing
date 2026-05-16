from src.query_engine import find_related
from src.llm import ask_llm


def run_agent(user_input: str, graph) -> str:
    """
    Main agent pipeline:
    1. Extract relevant entities from graph
    2. Build clinical reasoning prompt
    3. Call LLM
    4. Return structured response
    """

    try:
        # Step 1: Get related graph data
        related_data = find_related(user_input, graph)

        # If nothing found, still proceed (LLM fallback intelligence)
        if not related_data:
            related_data = "No direct graph matches found. Use general medical knowledge."

        # Step 2: Build intelligent clinical prompt
        analysis_prompt = f"""
You are an advanced Clinical Decision Support AI.

Patient Query:
{user_input}

Knowledge Graph Context:
{related_data}

Instructions:
- Identify symptoms and possible conditions
- Suggest relevant medications (generic names preferred)
- Check for drug interactions (if any drugs mentioned)
- Provide dosage guidance ONLY if safe and general
- Suggest precautions and warnings
- Clearly mention when to consult a doctor
- Avoid hallucinations
- If unsure, say "consult a healthcare professional"

Output Format:

### 🧠 Analysis
(what is happening medically)

### 💊 Suggested Medications
(list with purpose)

### ⚠️ Drug Interactions
(check based on input drugs)

### 🛡️ Precautions
(safety advice)

### 👨‍⚕️ When to See a Doctor
(clear conditions)

Be medically responsible and structured.
"""

        # Step 3: Call LLM
        response = ask_llm(analysis_prompt)

        return response

    except Exception as e:
        return f"⚠️ Agent Error: {str(e)}"