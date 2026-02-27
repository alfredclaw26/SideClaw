#!/usr/bin/env python3
"""
SideClaw - Personal AI Assistant
Main entry point
"""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))


async def main():
    """Main entry point for SideClaw."""
    print("🎩 SideClaw is starting up...")
    print("Version: 0.1.0 (Implementation Phase)")
    print("")
    print("This is a placeholder main module.")
    print("Full implementation coming in the next phase.")
    print("")
    print("To configure SideClaw:")
    print("  1. Copy config.yaml.example to config/config.yaml")
    print("  2. Edit with your API keys and settings")
    print("  3. See QUICKSTART.md for full setup instructions")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🎩 SideClaw shutting down. Goodbye!")
        sys.exit(0)
