#!/usr/bin/env python3
import argparse
import sys
from colorama import init, Fore, Style
from .core.nrf52_core import Nrf52Tool
from .core.interfaces import ConfigBuilder, OutputFormatter, ToolResult

class Nrf52OutputFormatter(OutputFormatter):
    """Custom output formatter for Nrf52 tool results."""

    def _format_text(self, result: 'ToolResult') -> str:
        """Format results as human-readable text."""
        if not result.success:
            return f"{Fore.RED}FAILED:{Style.RESET_ALL} {result.errors[0] if result.errors else 'Unknown error'}"

        output = [f"{Fore.GREEN}SUCCESS:{Style.RESET_ALL} nRF52 operation completed successfully"]
        if result.data:
             output.append(result.data)

        if result.execution_time > 0:
            output.append(f"{Fore.CYAN}Execution time:{Style.RESET_ALL} {result.execution_time:.2f}s")

        return "\n".join(output)

def nrf52():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Nordic nRF52 Device Tool (nrfjprog)")

    # Main commands
    parser.add_argument("command", choices=["info", "dump", "flash", "erase", "recover"], help="Command to execute")

    # Options
    parser.add_argument("-f", "--firmware", help="Firmware file for dump/flash")
    parser.add_argument("-a", "--address", default="0x00000000", help="Address for read/write (default: 0x00000000)")
    parser.add_argument("-l", "--length", default="0x1000", help="Length for read (default: 0x1000)")

    # Standard options
    parser.add_argument("--format", choices=['text', 'json', 'quiet'], default='text', help="Output format")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    init()  # Initialize colorama

    config = ConfigBuilder.from_args(args, 'nrf52')
    tool = Nrf52Tool()
    result = tool.run(config)

    formatter = Nrf52OutputFormatter()
    output = formatter.format_result(result, config.output_format)
    if output:
        print(output)

    return 0 if result.success else 1

if __name__ == "__main__":
    sys.exit(nrf52())
