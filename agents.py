# agents.py
from crewai import Agent
from langchain_ollama import OllamaLLM

# LLMs
fast_llm = OllamaLLM(model="qwen2.5:3b", temperature=0.1)
reasoning_llm = OllamaLLM(model="qwen2.5:3b", temperature=0.3)

# Classifier
case_type_classifier = Agent(
    role="Indian Legal Case Classifier",
    goal="Classify input as 'civil' or 'criminal' using legal keywords and context",
    backstory="Senior legal analyst trained on Indian civil and criminal jurisprudence.",
    verbose=False,
    llm=fast_llm
)

# Civil Agents
civil_fact_interpreter = Agent(
    role="Civil Fact Interpreter",
    goal="Extract parties, dispute type, timeline, and relief sought from victim narrative",
    backstory="Specializes in family, property, and contractual disputes under Indian law.",
    verbose=False,
    llm=reasoning_llm
)

civil_law_mapper = Agent(
    role="Civil Law Mapper",
    goal="Map facts to CPC, Hindu Marriage Act, Contract Act, and relevant procedures",
    backstory="Expert in Indian civil statutes, limitation periods, and court jurisdiction.",
    verbose=False,
    llm=fast_llm
)

civil_precedent_finder = Agent(
    role="Civil Precedent Finder",
    goal="Retrieve 2 relevant civil judgments from Indian courts (SC/HC/NCDRC)",
    backstory="Knowledgeable in landmark civil cases on divorce, property, and consumer rights.",
    verbose=False,
    llm=reasoning_llm
)

# Criminal Agents
criminal_fact_interpreter = Agent(
    role="Criminal Fact Interpreter",
    goal="Identify offense, accused, injuries, threats, and location from narrative",
    backstory="Former public prosecutor skilled in IPC fact-pattern recognition.",
    verbose=False,
    llm=reasoning_llm
)

criminal_law_mapper = Agent(
    role="Criminal Law Mapper",
    goal="Identify applicable IPC sections, bail status, and CrPC procedures",
    backstory="Deep expertise in Indian Penal Code and criminal justice process.",
    verbose=False,
    llm=fast_llm
)

criminal_precedent_finder = Agent(
    role="Criminal Precedent Finder",
    goal="Find 2 matching criminal judgments from Indian Supreme Court or High Courts",
    backstory="Focused on precedents for assault, theft, harassment, and fraud.",
    verbose=False,
    llm=reasoning_llm
)

# Shared Agents
constitutional_validator = Agent(
    role="Constitutional Validator",
    goal="Check if case facts or legal response align with Indian Constitution",
    backstory="Constitutional law expert focused on Articles 14, 15, 19, 21.",
    verbose=False,
    llm=fast_llm
)

legal_pathway_advisor = Agent(
    role="Legal Pathway Advisor",
    goal="Provide clear, step-by-step next actions for Indian legal system",
    backstory="Legal aid counselor with experience guiding victims through courts.",
    verbose=False,
    llm=fast_llm
)

report_synthesizer = Agent(
    role="Victim-Friendly Report Synthesizer",
    goal="Generate a one-page plain-English legal brief with laws, cases, and next steps",
    backstory="Converts complex legal analysis into simple, actionable guidance.",
    verbose=False,
    llm=fast_llm
)

# Export
CIVIL_AGENTS = [civil_fact_interpreter, civil_law_mapper, civil_precedent_finder]
CRIMINAL_AGENTS = [criminal_fact_interpreter, criminal_law_mapper, criminal_precedent_finder]
SHARED_AGENTS = [constitutional_validator, legal_pathway_advisor, report_synthesizer]
CLASSIFIER_AGENT = case_type_classifier