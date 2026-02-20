#!/usr/bin/env python3
import argparse
import sys
from colorama import init, Fore, Style
from .core.esp32_core import Esp32Tool
from .core.interfaces import ConfigBuilder, OutputFormatter, ToolResult

class Esp32OutputFormatter(OutputFormatter):
    """Custom output formatter for ESP32 tool results."""

    def _format_text(self, result: 'ToolResult') -> str:
        """Format results as human-readable text."""
        if not result.success:
            return f"{Fore.RED}FAILED:{Style.RESET_ALL} {result.errors[0] if result.errors else 'Unknown error'}"

        output = [f"{Fore.GREEN}SUCCESS:{Style.RESET_ALL} ESP32 operation completed successfully"]
        if result.data:
             output.append(result.data)

        if result.execution_time > 0:
            output.append(f"{Fore.CYAN}Execution time:{Style.RESET_ALL} {result.execution_time:.2f}s")

        return "\n".join(output)

def esp32():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="Espressif Device Tool (ESP32/ESP8266)")

    # Main commands
    parser.add_argument("command", choices=["info", "dump", "flash", "erase"], help="Command to execute")

    # Options
    parser.add_argument("-p", "--port", default="/dev/ttyUSB0", help="Serial port (default: /dev/ttyUSB0)")
    parser.add_argument("-b", "--baud", type=int, default=115200, help="Baud rate (default: 115200)")
    parser.add_argument("-f", "--firmware", help="Firmware file for dump/flash")
    parser.add_argument("--flash-size", default="4MB", help="Flash size for dumping (default: 4MB)")

    # Standard options
    parser.add_argument("--format", choices=['text', 'json', 'quiet'], default='text', help="Output format")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    init()  # Initialize colorama

    config = ConfigBuilder.from_args(args, 'esp32')
    tool = Esp32Tool()
    result = tool.run(config)

    formatter = Esp32OutputFormatter()
    output = formatter.format_result(result, config.output_format)
    if output:
        print(output)

    return 0 if result.success else 1

if __name__ == "__main__":
    sys.exit(esp32())
