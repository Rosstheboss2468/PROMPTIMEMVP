"""Entry point — start the agent in CLI or server mode."""

import asyncio
import sys

import structlog

from twin.config import get_settings
from twin.orchestration import Agent

structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.dev.ConsoleRenderer(),
    ],
)
log = structlog.get_logger()


async def cli_loop(agent: Agent):
    """Interactive CLI for development and testing."""
    print("\n=== Feargall's Digital Twin ===")
    print(f"Entity context: {agent.entity_context.value}")
    print("Type 'quit' to exit, 'briefing' for morning briefing,")
    print("'health' for system status, 'credentials' for integration check,")
    print("'approvals' for pending writes, 'schema' for Airtable schema audit,")
    print("'sync' for full Airtable sync.\n")

    while True:
        try:
            user_input = input(f"[{agent.entity_context.value}] > ")
        except (EOFError, KeyboardInterrupt):
            break

        if not user_input.strip():
            continue

        if user_input.strip().lower() == "quit":
            break

        if user_input.strip().lower() == "health":
            health = await agent.health_check()
            for k, v in health.items():
                print(f"  {k}: {v}")
            continue

        if user_input.strip().lower() == "credentials":
            creds = settings.validate_credentials()
            print("\n  Integration Credentials Status")
            print("  " + "-" * 34)
            for name, configured in creds.items():
                status = "OK" if configured else "MISSING"
                symbol = "+" if configured else "-"
                print(f"  [{symbol}] {name:<12} {status}")
            print()
            continue

        if user_input.strip().lower() == "approvals":
            pending = agent.pending_approvals
            if not pending:
                print("  No pending approvals.")
            else:
                for i, p in enumerate(pending):
                    print(f"  [{i}] {p.connector_name}: {p.operation} on {p.target}")
                    print(f"      Fields: {p.fields}")
                    print(f"      Rationale: {p.rationale}")
                approve = input("  Approve which? (number or 'skip'): ")
                if approve.isdigit():
                    result = await agent.approve_write(int(approve))
                    print(f"  {result}")
            continue

        if user_input.strip().lower() == "briefing":
            from twin.briefing import BriefingGenerator
            from twin.integrations.airtable import AirtableCache
            cache = AirtableCache()
            generator = BriefingGenerator(cache)
            briefing = generator.generate()
            import json
            print(json.dumps(briefing.to_dict(), indent=2))
            cache.close()
            continue

        response = await agent.process(user_input)
        print(f"\n{response}\n")

    await agent.shutdown()
    print("Goodbye.")


def main():
    settings = get_settings()
    agent = Agent(settings)
    log.info("starting_cli", model=settings.default_model)
    asyncio.run(cli_loop(agent))


if __name__ == "__main__":
    main()
