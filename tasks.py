# tasks.py
import json
from crewai import Task
from agents import *

# Load KB
with open("data/legal_knowledge_base.json") as f:
    KB = json.load(f)

def create_classifier_task(victim_input: str):
    return Task(
        description=f"Classify as 'civil' or 'criminal': {victim_input}",
        expected_output="One word: 'civil' or 'criminal'",
        agent=CLASSIFIER_AGENT
    )

def create_civil_tasks(victim_input: str):
    return [
        Task(
            description=f"Extract civil facts: {victim_input}",
            expected_output="Parties, dispute type (e.g., divorce, property), timeline, relief sought",
            agent=civil_fact_interpreter
        ),
        Task(
            description="Map to Indian civil laws (CPC, HMA, etc.) and court procedures",
            expected_output="Relevant acts, sections, limitation period, and court type",
            agent=civil_law_mapper
        ),
        Task(
            description=f"Find similar civil cases. Use examples like: {', '.join(KB['sample_cases']['civil'])}",
            expected_output="2 case citations with court, year, and legal principle",
            agent=civil_precedent_finder
        )
    ]

def create_criminal_tasks(victim_input: str):
    return [
        Task(
            description=f"Extract criminal facts: {victim_input}",
            expected_output="Offense, accused, injuries, threats, location, date",
            agent=criminal_fact_interpreter
        ),
        Task(
            description="Identify IPC sections and CrPC procedures (e.g., FIR, bail)",
            expected_output="IPC sections, bailable status, and key CrPC steps",
            agent=criminal_law_mapper
        ),
        Task(
            description=f"Find similar criminal cases. Use examples like: {', '.join(KB['sample_cases']['criminal'])}",
            expected_output="2 case citations with court, year, and outcome",
            agent=criminal_precedent_finder
        )
    ]

def create_shared_tasks(track_output: str, case_type: str):
    const_principles = KB["constitutional_principles"][case_type]
    procedures = KB["civil_procedures"].get("default", KB["civil_procedures"]["family"]) if case_type == "civil" else KB["criminal_procedures"]["default"]
    
    return [
        Task(
            description=f"Validate against Indian Constitution. Focus on: {const_principles}",
            expected_output="Compliance status and relevant Articles (e.g., Art. 21)",
            agent=constitutional_validator
        ),
        Task(
            description=f"Provide next steps. Use procedure guide: {procedures}",
            expected_output="Numbered list of 3-5 actionable steps in simple English",
            agent=legal_pathway_advisor
        ),
        Task(
            description=(
                f"Synthesize a victim-friendly legal report.\n"
                f"Include: 1) Summary, 2) Laws, 3) Case studies, 4) Constitutional note, 5) Next steps.\n"
                f"Use simple language. Avoid legalese."
            ),
            expected_output="One-page report in plain English with clear sections",
            agent=report_synthesizer
        )
    ]