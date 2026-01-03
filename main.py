# main.py
from crewai import Crew

# Compatibility shim: some versions of crewai/langchain expect tool _run to accept
# a required keyword-only `config` argument. If a StructuredTool implementation
# doesn't receive it, calls can fail. Monkeypatch StructuredTool._run to provide
# a harmless default when `config` is missing.
try:
    from crewai.tools import agent_tools, cache_tools

    for mod in (agent_tools, cache_tools):
        if hasattr(mod, 'StructuredTool'):
            current = mod.StructuredTool._run
            # Avoid double-wrapping
            if getattr(current, '__is_shim__', False):
                continue

            orig = current

            def _run_wrapper(self, *args, config=None, **kwargs):
                if config is None:
                    class _DummyConfig:
                        pass

                    config = _DummyConfig()
                return orig(self, *args, config=config, **kwargs)

            # mark to avoid re-wrapping
            _run_wrapper.__is_shim__ = True
            mod.StructuredTool._run = _run_wrapper
except Exception:
    pass
from agents import CIVIL_AGENTS, CRIMINAL_AGENTS, SHARED_AGENTS, CLASSIFIER_AGENT
from tasks import create_classifier_task, create_civil_tasks, create_criminal_tasks, create_shared_tasks

def run_legal_crew(victim_input: str):
    # Step 1: Classify
    classifier_task = create_classifier_task(victim_input)
    classifier_crew = Crew(agents=[CLASSIFIER_AGENT], tasks=[classifier_task], verbose=False)
    result = str(classifier_crew.kickoff()).strip().lower()
    case_type = "civil" if "civil" in result else "criminal"
    print(f"✅ Case Type: {case_type.upper()}\n")

    # Step 2: Track-specific analysis
    if case_type == "civil":
        track_agents = CIVIL_AGENTS
        track_tasks = create_civil_tasks(victim_input)
    else:
        track_agents = CRIMINAL_AGENTS
        track_tasks = create_criminal_tasks(victim_input)
    
    track_crew = Crew(agents=track_agents, tasks=track_tasks, verbose=False)
    track_result = track_crew.kickoff()

    # Step 3: Shared analysis
    shared_tasks = create_shared_tasks(str(track_result), case_type)
    shared_crew = Crew(agents=SHARED_AGENTS, tasks=shared_tasks, verbose=False)
    final_report = shared_crew.kickoff()

    return final_report

if __name__ == "__main__":
    print("⚖️  Multi-Agent Legal Assistant (India)")
    print("Describe your issue in simple English (e.g., 'My husband abused me and left'):\n")
    
    victim_story = input("> ")
    print("\n⏳ Analyzing your case...\n")
    
    report = run_legal_crew(victim_story)
    print("\n" + "="*60)
    print("📄 YOUR LEGAL REPORT")
    print("="*60)
    print(report)