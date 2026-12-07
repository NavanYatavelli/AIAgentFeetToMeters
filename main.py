"""Command-line interface for the conversion agent."""
import argparse
from agent import ConversionAgent

def main():
    parser = argparse.ArgumentParser(description="Feet-to-meters conversion agent")
    parser.add_argument("request", nargs="*", help="Natural language request")
    args = parser.parse_args()
    agent = ConversionAgent()
    if args.request:
        print(agent.run(" ".join(args.request)))
        return
    print("Feet-to-meters agent. Type 'quit' to exit.")
    while True:
        try:
            request = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if request.lower() in {"quit", "exit"}:
            break
        print(agent.run(request))

if __name__ == "__main__":
    main()
