<img width="842" height="537" alt="image" src="https://github.com/user-attachments/assets/8b8cdf5d-8a13-433e-9cea-2e9e3f10a7de" /><!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

The 4-bit Arithmetic Logic Unit (ALU) is a digital circuit designed using Verilog that performs arithmetic and logical operations on two 4-bit binary inputs, called A and B.

The circuit uses a 4-bit control signal, known as an opcode, to select which operation will be performed. Depending on the selected opcode, the ALU can execute nine different operations.

The arithmetic operations include addition (ADD), which adds the values of A and B; subtraction (SUB), which subtracts B from A; multiplication (MUL), which multiplies both inputs; and division (DIV), which divides A by B.

The logical operations include AND, which produces a 1 when both corresponding bits are 1; OR, which produces a 1 when at least one of the corresponding bits is 1; XOR, which produces a 1 when the corresponding bits are different; and NOT, which inverts the bits of input A.

Additionally, the circuit includes an encryption operation (ENC), which applies an XOR operation using a fixed key (0xAB) to process the input data.

The ALU provides its results through an 8-bit output bus, allowing it to represent the results of arithmetic operations and logical calculations. It also includes carry and overflow signals to indicate specific arithmetic conditions.

The design uses a clock signal to synchronize its internal operations and an active-low reset signal to initialize its registers. This allows the circuit to operate in a controlled and organized manner.

Overall, this project demonstrates how a digital circuit can process binary information by combining arithmetic, logical and encryption operations within a single hardware unit.

## How to test

To test the ALU, follow these steps:
1. Apply a 4-bit binary value to input A.
2. Apply a 4-bit binary value to input B.
3. Select the desired operation using the 4-bit opcode.
4. Apply the clock signal to execute the operation.
5. Observe the 8-bit result at the output bus.
6. Check the carry and overflow signals when performing addition or subtraction.
Example test cases:
- ADD: A = 0011, B = 0010. Expected result = 00000101.
- SUB: A = 0101, B = 0010. Expected result = 00000011.
- MUL: A = 0011, B = 0010. Expected result = 00000110.
- DIV: A = 1000, B = 0010. Expected result = 00100000.
The reset signal can be activated to initialize the circuit and clear its registered outputs.

Division by zero returns zero.

## External hardware

The following equipment can be used to test and observe the circuit:
- Digital oscilloscope to observe signals.
- Logic analyzer to monitor binary inputs and outputs.
- Digital switches to configure inputs A, B and the operation code.
- LEDs to visualize the output values and status signals.
- Clock signal generator to synchronize the circuit.
A digital simulation environment can also be used to verify the functionality of all supported operations.
