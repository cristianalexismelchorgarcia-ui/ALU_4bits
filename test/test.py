
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting ALU 4-bit tests")

    # Start clock
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Initialize inputs
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    # Reset
    await ClockCycles(dut.clk, 2)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)

    # Function to test an ALU operation
    async def check_operation(a, b, opcode, expected, name):

        dut.ui_in.value = (a << 4) | b
        dut.uio_in.value = opcode

        await ClockCycles(dut.clk, 1)

        result = int(dut.uo_out.value)

        dut._log.info(
            f"{name}: A={a}, B={b}, Result={result}, Expected={expected}"
        )

        assert result == expected, (
            f"{name} FAILED: Expected {expected}, got {result}"
        )

    # Arithmetic operations

    await check_operation(3, 2, 0b0000, 5, "ADD")

    await check_operation(5, 2, 0b0001, 3, "SUB")

    await check_operation(3, 2, 0b0010, 6, "MUL")

    # Division: upper nibble = remainder, lower nibble = quotient
    await check_operation(8, 2, 0b0011, 4, "DIV")

    # Logical operations

    await check_operation(12, 10, 0b0100, 8, "AND")

    await check_operation(12, 10, 0b0101, 14, "OR")

    await check_operation(12, 10, 0b0110, 6, "XOR")

    await check_operation(3, 0, 0b0111, 12, "NOT")

    # Encryption operation
    # (A concatenated with B) XOR 0xAB = 0x9E

    await check_operation(3, 5, 0b1000, 0x9E, "ENC")

    dut._log.info("All ALU tests completed successfully!")
