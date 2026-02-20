#!/usr/bin/env python3
import argparse
import sys
from colorama import init, Fore, Style
from .core.stm32_core import Stm32Tool
from .core.interfaces import ConfigBuilder, OutputFormatter, ToolResult

class Stm32OutputFormatter(OutputFormatter):
    """Custom output formatter for STM32 tool results."""

    def _format_text(self, result: 'ToolResult') -> str:
        """Format results as human-readable text."""
        if not result.success:
            return f"{Fore.RED}FAILED:{Style.RESET_ALL} {result.errors[0] if result.errors else 'Unknown error'}"

        output = [f"{Fore.GREEN}SUCCESS:{Style.RESET_ALL} STM32 operation completed successfully"]
        if result.data:
             output.append(result.data)

        if result.execution_time > 0:
            output.append(f"{Fore.CYAN}Execution time:{Style.RESET_ALL} {result.execution_time:.2f}s")

        return "\n".join(output)

def stm32():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="STM32 Device Tool (ST-Link/UART)")

    # Main commands
    parser.add_argument("command", choices=["info", "dump", "flash", "erase"], help="Command to execute")

    # Options
    parser.add_argument("-f", "--firmware", help="Firmware file for dump/flash")
    parser.add_argument("-a", "--address", default="0x08000000", help="Address for read/write (default: 0x08000000)")
    parser.add_argument("-l", "--length", default="0x1000", help="Length for read (default: 0x1000)")

    # Standard options
    parser.add_argument("--format", choices=['text', 'json', 'quiet'], default='text', help="Output format")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    init()  # Initialize colorama

    config = ConfigBuilder.from_args(args, 'stm32')
    tool = Stm32Tool()
    result = tool.run(config)

    formatter = Stm32OutputFormatter()
    output = formatter.format_result(result, config.output_format)
    if output:
        print(output)

    return 0 if result.success else 1

if __name__ == "__main__":
    sys.exit(stm32())
