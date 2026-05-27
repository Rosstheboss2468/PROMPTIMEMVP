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
    print("'briefing-sample' for sample briefing, 'health' for system status,")
    print("'credentials' for integration check, 'approvals' for pending writes,")
    print("'schema' for Airtable schema audit, 'sync' for full Airtable sync.\n")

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
            creds = get_settings().validate_credentials()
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
            print(briefing.format_text())
            cache.close()
            continue

        if user_input.strip().lower() == "briefing-sample":
            from twin.briefing import BriefingGenerator
            briefing = BriefingGenerator.generate_sample()
            print(briefing.format_text())
            continue

        if user_input.strip().lower() == "schema":
            from twin.integrations.airtable import AirtableClient
            from twin.integrations.base import ApprovalGate
            settings = get_settings()
            gate = ApprovalGate()
            client = AirtableClient(
                pat=settings.airtable_pat,
                base_id=settings.airtable_base_id,
                approval_gate=gate,
            )
            try:
                results = await client.validate_schema()
                print("\n  Airtable Schema Audit")
                print("  " + "-" * 60)
                for table_name, info in results.items():
                    status_icon = "+" if info["status"] == "ok" else "!"
                    print(f"  [{status_icon}] {table_name:<20} "
                          f"expected={info['expected']}  actual={info['actual']}  "
                          f"status={info['status']}")
                    if info["missing_key_fields"]:
                        print(f"        missing key fields: {', '.join(info['missing_key_fields'])}")
                print()
            finally:
                await client.close()
            continue

        if user_input.strip().lower() == "sync":
            from twin.integrations.airtable import AirtableClient, AirtableCache, AirtableSync
            from twin.integrations.base import ApprovalGate
            settings = get_settings()
            gate = ApprovalGate()
            client = AirtableClient(
                pat=settings.airtable_pat,
                base_id=settings.airtable_base_id,
                approval_gate=gate,
            )
            cache = AirtableCache()
            syncer = AirtableSync(client=client, cache=cache, settings=settings)
            try:
                results = await syncer.full_sync()
                print("\n  Airtable Full Sync Results")
                print("  " + "-" * 40)
                for table_name, count in results.items():
                    print(f"  {table_name:<20} {count} records")
                print()
            finally:
                await client.close()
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
