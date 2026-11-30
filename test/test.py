
# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting ALU 4-bit tests")

    # Clock: 10 us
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
    await Timer(1, unit="ns")

    async def check_operation(a, b, opcode, expected, name):

        # A goes to upper nibble, B to lower nibble
        dut.ui_in.value = (a << 4) | b

        # Opcode goes to lower four bits
        dut.uio_in.value = opcode

        # Wait for the registered result
        await ClockCycles(dut.clk, 1)

        # Allow non-blocking assignments to update
        await Timer(1, unit="ns")

        result = int(dut.uo_out.value)

        dut._log.info(
            f"{name}: A={a}, B={b}, "
            f"Result={result}, Expected={expected}"
        )

        assert result == expected, (
            f"{name} FAILED: Expected {expected}, got {result}"
        )

    # Arithmetic operations
    await check_operation(3, 2, 0b0000, 5, "ADD")
    await check_operation(5, 2, 0b0001, 3, "SUB")
    await check_operation(3, 2, 0b0010, 6, "MUL")
    await check_operation(8, 2, 0b0011, 4, "DIV")

    # Logical operations
    await check_operation(12, 10, 0b0100, 8, "AND")
    await check_operation(12, 10, 0b0101, 14, "OR")
    await check_operation(12, 10, 0b0110, 6, "XOR")
    await check_operation(3, 0, 0b0111, 12, "NOT")

    # Encryption
    await check_operation(3, 5, 0b1000, 158, "ENC")

    dut._log.info("ALL ALU TESTS PASSED")
