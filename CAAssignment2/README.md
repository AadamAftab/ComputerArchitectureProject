# IAS Sum of Array Simulator

## Overview

This project implements a simple IAS (Institute for Advanced Study)
computer simulator in Python.
It includes: -
1. An assembler to convert IAS assembly into binary.
2. A simulator that executes the binary.
3. A program that computes the sum of an array stored in memory.

The program demonstrates: 
1. - Indirect addressing 
2. - Looping using conditional jumps 
3. - Register-level execution tracing

------------------------------------------------------------------------

## Files in the Project

  File           Description
  -------------- ----------------------------------------------
  assembly.txt   IAS assembly program (sum of array)
  assembler.py   Converts assembly into binary
  ias.py         IAS simulator that executes the binary
  binary.txt     Generated machine code (output of assembler)
  README.md      Instructions to run the project

------------------------------------------------------------------------

## System Requirements

-   Python 3.8 or higher
-   Any operating system (Windows/Linux/Mac)

Check Python version:

    python --version

------------------------------------------------------------------------

## How to Run the Program

### Step 1: Assemble the program

Run the assembler:

    python assembler.py

This generates:

    binary.txt

### Step 2: Run the simulator

Execute the IAS simulator:

    python ias.py

### Step 3: View output

You will see: 
1. Cycle-by-cycle register trace
 2. Final register state
3. Final sum stored in memory

Example:

    --- FINAL RESULT ---
    SUM @ M(36) = 99

------------------------------------------------------------------------

## Memory Layout

  Address Range   Purpose
  --------------- ----------------------------------
  0 -- 8          Instructions
  35 -- 37        Variables (sum, index, etc.)
  38 -- 47        Array elements
  48              Constant 1 (for index increment)
  49              Last index value
  50              Base address of array

------------------------------------------------------------------------

## Program Logic (High-Level)

1.  Initialize sum and index.
2.  Access array element using indirect addressing.
3.  Add element to sum.
4.  Increment index.
5.  Repeat until end of array.
6.  Store final sum in memory location M(36).

------------------------------------------------------------------------

## Output Interpretation

  Register   Meaning at end
  ---------- --------------------------------
  AC         Result of final loop condition
  M(36)      Final computed sum
  IR = 255   HALT instruction executed

Note: The accumulator (AC) may not contain the sum at the end because it
holds the final comparison result.

------------------------------------------------------------------------

## Custom Instruction Used

    ADD* M(X)

Performs indirect addition:

    AC = AC + M(M(X))

------------------------------------------------------------------------

## How to Modify the Array

Edit the data values in 'assembly.txt':

    38: 10
    39: 10
    ...
    47: 10

Then run:

    python assembler.py
    python ias.py

------------------------------------------------------------------------

## Author
Aadam Aftab Tamboli
IC2025001
IAS Sum of Array Simulation
