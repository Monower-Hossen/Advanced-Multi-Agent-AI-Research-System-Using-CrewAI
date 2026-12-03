#!/usr/bin/env python
import sys
from pathlib import Path

from dotenv import load_dotenv

from multi_research.crew import MultiResearchCrew


def run():
    """Run the Multi-Agent Research AI."""

    load_dotenv()

    print("\n" + "=" * 60)
    print("       MULTI-AGENT RESEARCH AI SYSTEM")
    print("=" * 60)

    topic = input("\nEnter your research topic: ").strip()

    if not topic:
        print("Error: Research topic cannot be empty.")
        sys.exit(1)

    inputs = {"topic": topic}

    try:
        print(f"\nStarting research on: {topic}")
        print("Please wait while the agents collaborate...\n")

        result = MultiResearchCrew().crew().kickoff(
            inputs=inputs
        )

        print("\n" + "=" * 60)
        print("           RESEARCH COMPLETED")
        print("=" * 60)

        print("\nFinal Research Report:\n")
        print(result)

        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)

        report_path = output_dir / "research_report.md"

        if not report_path.exists():
            report_path.write_text(
                str(result),
                encoding="utf-8",
            )

        print(f"\nReport saved to: {report_path.resolve()}")

    except KeyboardInterrupt:
        print("\nResearch interrupted by user.")
        sys.exit(1)

    except Exception as error:
        print(f"\nResearch execution failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    run()