# Drug Discovery using Graph Neural Networks

## Overview
This project builds a heterogeneous biomedical graph using:
- Drug–Protein interactions
- Drug–Disease relationships (CTD)
- Drug–Drug interactions

A Graph Neural Network (GCN) is used for link prediction to:
- Discover new drug-disease relationships
- Predict drug interactions

## Tech Stack
- PyTorch Geometric
- NetworkX
- Pandas
- Python
- Streamlit
- Groq (LLaMA 3.1)
- CSV-based data processing

Clinical AI Drug Recommendation Agent

An agentic AI-powered clinical decision support system that analyzes patient symptoms and suggests relevant drugs, potential interactions, and clinical insights.

The system combines natural language understanding, a lightweight knowledge graph, and a large language model to generate contextual medical recommendations.

Features
Natural language input for symptom-based queries
Knowledge graph-driven drug mapping (no hardcoded rules)
LLM-based reasoning for contextual responses
Interactive Streamlit-based user interface
Modular and scalable architecture
Architecture

User Input → Agent → Query Engine → Knowledge Graph → LLM → Response

Setup Instructions
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/drug-recommendation-agent.git
cd drug-recommendation-agent
2. Create a virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Add API key

Create a .env file in the root directory:

GROQ_API_KEY=your_api_key_here
5. Run the application
streamlit run app.py
Example Prompts
I have fever and body pain, currently taking paracetamol
Patient with hypertension and diabetes, suggest treatment
What drugs interact with metformin

Disclaimer
This project is a prototype clinical decision support system and is not intended to replace professional medical advice, diagnosis, or treatment.

Future Improvements
Integration with drug interaction APIs
Multi-agent orchestration
Enhanced medical datasets
Visualization dashboards

Author
L Varuna