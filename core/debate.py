import yaml
import asyncio
from .persona import Persona
from .orchestrator import Orchestrator

def run_harmony_debate(scenario_prompt: str, config_path: str):
    with open(config_path, 'r') as f:
        cfg = yaml.safe_load(f)

    personas = [Persona(p) for p in cfg['personas']]
    orchestrator = Orchestrator(cfg['orchestrator'])

    print(f"=== Scenario: {scenario_prompt} ===\n")
    
    # We will build a transcript to keep the context across turns
    transcript_blocks = []
    
    # Round 1: Initial feedback
    for p in personas:
        print(f"[{p.id}] formulates initial position...")
        feedback = p.evaluate_proposal(current_proposal=scenario_prompt, context="")
        transcript_blocks.append(f"[{p.id} - Round 1]:\n{feedback}")
        print(f" -> {feedback.strip()[:100]}...\n")
        
    context_so_far = "\n\n".join(transcript_blocks)
    
    # Round 2: Harmony-First Cross-Evaluation (Multi-turn)
    print("\n=== Harmony-First Cross-Evaluation ===")
    print("Agents are reviewing everyone's round 1 thoughts to find compromises...\n")
    
    for p in personas:
        print(f"[{p.id}] is reviewing others and suggesting compromises...")
        feedback = p.evaluate_proposal(
            current_proposal="Find a compromise! Do not back down on absolute constraints but try to meet halfway.",
            context=context_so_far
        )
        transcript_blocks.append(f"[{p.id} - Round 2]:\n{feedback}")
        print(f" -> {feedback.strip()[:100]}...\n")
        
    full_transcript = "\n\n".join(transcript_blocks)

    # Final Synthesis
    print("\n=== Julian_Consensus is synthesizing the final itinerary... ===\n")
    final_result = orchestrator.synthesize(
        original_request=scenario_prompt,
        debate_transcript=full_transcript
    )
    
    return final_result
