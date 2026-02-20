import subprocess
import time
import os
from .interfaces import ToolInterface, ToolConfig, ToolResult

class Stm32Tool(ToolInterface):
    """Tool for interacting with STM32 devices via ST-Link or UART."""

    @property
    def name(self) -> str:
        return "stm32"

    @property
    def description(self) -> str:
        return "STM32 device tool (ST-Link/UART)"

    def run(self, config: ToolConfig) -> ToolResult:
        """Execute the tool."""
        command = config.custom_args.get("command")
        firmware = config.custom_args.get("firmware")
        address = config.custom_args.get("address", "0x08000000")
        length = config.custom_args.get("length", "0x1000") # Default size for dump

        start_time = time.time()

        if not command:
            return ToolResult(False, errors=["Command not specified. Use --command <cmd>"], execution_time=time.time() - start_time)

        try:
            # We prioritize ST-Link tools (st-flash) as they are common
            if command == "info":
                 return self._run_stflash(["--probe"], start_time)

            elif command == "dump":
                if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for dump. Use --firmware <file>"], execution_time=time.time() - start_time)
                # st-flash read <file> <addr> <size>
                return self._run_stflash(["read", firmware, address, length], start_time)

            elif command == "flash":
                 if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for flash. Use --firmware <file>"], execution_time=time.time() - start_time)
                 # st-flash write <file> <addr>
                 return self._run_stflash(["write", firmware, address], start_time)

            elif command == "erase":
                 return self._run_stflash(["erase"], start_time)

            else:
                return ToolResult(False, errors=[f"Unknown command: {command}"], execution_time=time.time() - start_time)

        except Exception as e:
            return ToolResult(False, errors=[str(e)], execution_time=time.time() - start_time)

    def _run_stflash(self, args, start_time):
        """Run st-flash command."""
        try:
            cmd = ["st-flash"] + args

            # Check if st-flash is in PATH
            try:
                subprocess.run(["st-flash", "--version"], capture_output=True, check=False)
            except FileNotFoundError:
                 return ToolResult(False, errors=["st-flash (stlink-tools) not found. Please install it (e.g., 'apt install stlink-tools')."], execution_time=time.time() - start_time)

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                return ToolResult(True, data=result.stdout, execution_time=time.time() - start_time)
            else:
                return ToolResult(False, errors=[result.stderr], execution_time=time.time() - start_time)

        except Exception as e:
             return ToolResult(False, errors=[str(e)], execution_time=time.time() - start_time)
