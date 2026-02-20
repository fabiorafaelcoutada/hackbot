import subprocess
import time
import os
from .interfaces import ToolInterface, ToolConfig, ToolResult

class Esp32Tool(ToolInterface):
    """Tool for interacting with Espressif devices (ESP32/ESP8266)."""

    @property
    def name(self) -> str:
        return "esp32"

    @property
    def description(self) -> str:
        return "Espressif device tool (ESP32/ESP8266)"

    def run(self, config: ToolConfig) -> ToolResult:
        """Execute the tool."""
        command = config.custom_args.get("command")
        port = config.custom_args.get("port", "/dev/ttyUSB0")
        baud = config.custom_args.get("baud", 115200)
        firmware = config.custom_args.get("firmware")
        flash_size = config.custom_args.get("flash_size", "4MB")

        start_time = time.time()

        if not command:
            return ToolResult(False, errors=["Command not specified. Use --command <cmd>"], execution_time=time.time() - start_time)

        try:
            if command == "info":
                return self._run_esptool(["--port", port, "--baud", str(baud), "chip_id"], start_time)

            elif command == "dump":
                if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for dump. Use --firmware <file>"], execution_time=time.time() - start_time)
                return self._run_esptool(["--port", port, "--baud", str(baud), "read_flash", "0x00000", flash_size, firmware], start_time)

            elif command == "flash":
                 if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for flash. Use --firmware <file>"], execution_time=time.time() - start_time)
                 return self._run_esptool(["--port", port, "--baud", str(baud), "write_flash", "-z", "0x1000", firmware], start_time)

            elif command == "erase":
                 return self._run_esptool(["--port", port, "--baud", str(baud), "erase_flash"], start_time)

            else:
                return ToolResult(False, errors=[f"Unknown command: {command}"], execution_time=time.time() - start_time)

        except Exception as e:
            return ToolResult(False, errors=[str(e)], execution_time=time.time() - start_time)

    def _run_esptool(self, args, start_time):
        """Run esptool.py command."""
        try:
            cmd = ["esptool.py"] + args

            # Check if esptool.py is in PATH, if not try python -m esptool
            try:
                subprocess.run(["esptool.py", "--version"], capture_output=True, check=False)
            except FileNotFoundError:
                 # Try python module
                 cmd = ["python3", "-m", "esptool"] + args

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                return ToolResult(True, data=result.stdout, execution_time=time.time() - start_time)
            else:
                return ToolResult(False, errors=[result.stderr], execution_time=time.time() - start_time)

        except FileNotFoundError:
             return ToolResult(False, errors=["esptool.py not found. Please install it with 'pip install esptool'"], execution_time=time.time() - start_time)
