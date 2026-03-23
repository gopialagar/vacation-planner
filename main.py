import os
import sys
import argparse
from core.debate import run_harmony_debate

def main():
    parser = argparse.ArgumentParser(description="FamilyHarmony_AI orchestrator")
    parser.add_argument("prompt", type=str, help="The initial family travel request")
    args = parser.parse_args()

    # Safety check for API key
    if not os.environ.get("GEMINI_API_KEY"):
        print("ERROR: Please set GEMINI_API_KEY environment variable.", file=sys.stderr)
        print("Example: export GEMINI_API_KEY='AIzaSy...'", file=sys.stderr)
        sys.exit(1)

    config_path = os.path.join(os.path.dirname(__file__), "config", "agents.yaml")
    
    try:
        result = run_harmony_debate(args.prompt, config_path)
    except Exception as e:
        print(f"An error occurred during debate: {e}", file=sys.stderr)
        sys.exit(1)
        
    print("\n\n=============== FINAL HARMONY ITINERARY ===============")
    print(result)

if __name__ == "__main__":
    main()
