import subprocess
import time
import os
from .interfaces import ToolInterface, ToolConfig, ToolResult

class Nrf52Tool(ToolInterface):
    """Tool for interacting with Nordic nRF52 devices via nrfjprog."""

    @property
    def name(self) -> str:
        return "nrf52"

    @property
    def description(self) -> str:
        return "Nordic nRF52 device tool (nrfjprog)"

    def run(self, config: ToolConfig) -> ToolResult:
        """Execute the tool."""
        command = config.custom_args.get("command")
        firmware = config.custom_args.get("firmware")
        address = config.custom_args.get("address", "0x00000000")
        length = config.custom_args.get("length", "0x1000") # Default size for dump

        start_time = time.time()

        if not command:
            return ToolResult(False, errors=["Command not specified. Use --command <cmd>"], execution_time=time.time() - start_time)

        try:
            if command == "info":
                 return self._run_nrfjprog(["--deviceversion"], start_time)

            elif command == "dump":
                if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for dump. Use --firmware <file>"], execution_time=time.time() - start_time)
                # nrfjprog --readcode <file> --addr <addr> --length <length>
                return self._run_nrfjprog(["--readcode", firmware, "--addr", address, "--length", length], start_time)

            elif command == "flash":
                 if not firmware:
                    return ToolResult(False, errors=["Firmware file not specified for flash. Use --firmware <file>"], execution_time=time.time() - start_time)
                 # nrfjprog --program <file> --sectorerase --verify
                 return self._run_nrfjprog(["--program", firmware, "--sectorerase", "--verify"], start_time)

            elif command == "erase":
                 return self._run_nrfjprog(["--eraseall"], start_time)

            elif command == "recover":
                 return self._run_nrfjprog(["--recover"], start_time)

            else:
                return ToolResult(False, errors=[f"Unknown command: {command}"], execution_time=time.time() - start_time)

        except Exception as e:
            return ToolResult(False, errors=[str(e)], execution_time=time.time() - start_time)

    def _run_nrfjprog(self, args, start_time):
        """Run nrfjprog command."""
        try:
            cmd = ["nrfjprog"] + args

            # Check if nrfjprog is in PATH
            try:
                subprocess.run(["nrfjprog", "--version"], capture_output=True, check=False)
            except FileNotFoundError:
                 return ToolResult(False, errors=["nrfjprog (nRF5x Command Line Tools) not found. Please install it from Nordic Semiconductor website."], execution_time=time.time() - start_time)

            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                return ToolResult(True, data=result.stdout, execution_time=time.time() - start_time)
            else:
                return ToolResult(False, errors=[result.stderr], execution_time=time.time() - start_time)

        except Exception as e:
             return ToolResult(False, errors=[str(e)], execution_time=time.time() - start_time)
