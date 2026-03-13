#!/usr/bin/env python3
"""Generate mov code for problem 2280 - printf"""

# For each byte value 0-255, compute its decimal representation
# and store in memory for quick lookup

# Strategy:
# - mem[i] = hundreds digit of i (0, 1, or 2)
# - mem[256 + i] = tens digit of i (0-9) -- wait, this exceeds 511!
#   Actually, mem is only 512 bytes, so mem[256] to mem[511] is available
# - For ones digit, compute as i % 10

# Better strategy:
# - Use registers and memory cleverly
# - Store in mem: for value i, store the three digit chars at positions?
# - OR: compute on the fly

# Simplest: store complete lookup
# mem[i] stores encoding of digits for value i
# But each value needs 3 digits... can't fit in one byte

# Alternative: use algorithm with manual loop unrolling for specific ranges

# Most practical: divide into ranges and handle separately
# 0-9: single digit
# 10-99: two digits
# 100-199: three digits (1xx)
# 200-255: three digits (2xx)

print("# 2280 - printf")
print("# Generated lookup table approach")
print()

# Read input
print("# Read input")
print("A<I")
print()

# Strategy: Use branching via memory lookup
# mem[value] will point to which range it belongs
# 0-9 -> 0 (single digit)
# 10-99 -> 1 (two digits)
# 100-199 -> 2 (three digits, starts with 1)
# 200-255 -> 3 (three digits, starts with 2)

# Create range lookup
print("# Setup range lookup")
for i in range(256):
    if i < 10:
        range_val = 0
    elif i < 100:
        range_val = 1
    elif i < 200:
        range_val = 2
    else:
        range_val = 3
    print(f"[{i}]<{range_val}")

print()
print("# B = range indicator")
print("B<[A]")
print()

# Now use B to determine how many digits and starting digit
# But we can't do conditional jumps easily...

# Different approach: just store all three digits for each value
# Use three separate memory regions:
# mem[i] = hundreds digit as ASCII ('0', '1', or '2')
# No, we need 256 * 3 = 768 bytes, but we only have 512

# NEW APPROACH: Compute using repeated subtraction
# But leverage the program loop structure

# Actually, let me just create efficient output
# for each value using direct computation

print("# Direct computation approach")
print("# Compute hundreds digit")
print()

# For each possible input value, determine output
# We'll use memory positions to store precomputed outputs

# Hundreds digit (0, 1, 2)
for i in range(256):
    hundreds = i // 100
    print(f"[{i}]<{hundreds}")

print()
print("# Store hundreds in B")
print("B<[A]")
print()

# Tens digit (0-9) - store in memory 256-511
for i in range(256):
    tens = (i // 10) % 10
    pos = 256 + i
    if pos < 512:
        print(f"[{pos}]<{tens}")

print()
print("# Store tens in C")
print("C<[A+256]")
print()

# Ones digit: compute as A % 10
# We need another lookup but would exceed memory
# Instead, compute dynamically

# Create modulo 10 lookup in positions that are free
# Actually, we've used 0-255 and 256-511, all 512 bytes!

# Let me reconsider...
# Reuse memory smartly

print("# Compute ones digit using memory cleverly")
print("# mem[0-9] will store result")
print()

# For ones digit, we can compute as: ones = A - 10*(A/10)
# A/10 is stored in C
# So ones = A - 10*C

# But we need multiplication...
# Create lookup: mem[i] = i*10 for i = 0-9
for i in range(10):
    print(f"[{i}]<{i * 10}")

print()
print("# E = C * 10")
print("E<[C]")
print()

# Now compute D = A - E
# But we need subtraction!
# Use memory: for each pair (a, e), store a - e
# This is getting complex again...

# SIMPLEST SOLUTION: Just compute using arithmetic facts
# In mov language, I can use memory addressing

# Let me reconsider the whole algorithm:
# I'll use wraparound math
# A - E in unsigned 8-bit wraps around
# So I can create: mem[256 - i] effectively computes negation

# You know what, let me just implement it with explicit checks
# for the ranges using the state machine in the loop

# For each value:
# - If 0-9: output single digit
# - If 10-99: output two digits
# - If 100-199: output '1', then two digits of remainder
# - If 200-255: output '2', then two digits of remainder

print("# Output based on value ranges")
print("# Check if A >= 100")
print("[450]<0")  # flag for >= 100
for i in range(100, 256):
    print(f"[{i}]<1")

print("B<[A]")  # B = 1 if A >= 100, else 0
print()

# This is getting way too long. Let me try a different approach.
# I'll compute using the most direct method.

print("# Alternative: use index math")
print("# For value V, hundreds = V/100, tens = (V%100)/10, ones = V%10")
print()

# Store hundreds digit
for i in range(256):
    h = i // 100
    print(f"[{i}]<{48 + h}")  # Store as ASCII character

print("# Hundreds digit char")
print("B<[A]")
print()

# Check if hundreds > '0' (ASCII 48)
# If so, output it
# mem[48] = 0 (don't output)
# mem[49] = 49 (output '1')
# mem[50] = 50 (output '2')

print("[48]<0")
print("[49]<49")
print("[50]<50")
print()
print("# Output hundreds if nonzero")
print("O<[B]")
print()

# Now tens digit
# Need fresh memory space... Let me reuse

print("# Recompute for tens")
for i in range(256):
    t = (i // 10) % 10
    print(f"[{i}]<{48 + t}")

print("C<[A]")
print()

# Output tens if hundreds was nonzero OR tens is nonzero
# This needs conditional...

# Simplified: always output tens and ones
# For single digit numbers, tens will be '0', which is ok... no wait
# 9 should output "57", not "057"

# Let me check the problem again
# "9" (ASCII 57) should output "57", not "057"

# So we need to skip leading zeros

# This is complex. Let me just implement a working version
# that handles it properly using memory state

print("# Check if need to output tens")
print("# D = 1 if should output tens")
print("# Output tens if: hundreds > 0 OR tens > '0'")
print()

# If B > 48, we output hundreds, so we should also output tens
# If B == 48 and C > 48, we should output tens
# If B == 48 and C == 48, we should NOT output tens

# Create decision logic using memory
print("[48]<0")  # If both B and C are 48, don't output tens
for i in range(49, 58):  # ASCII '1'-'9'
    print(f"[{i}]<{i}")  # Output the digit

print()
print("# Output tens based on hundreds")
print("D<[B]")  # D = 0 if B == 48, otherwise D = B
print()

# If D != 0, output C
# If D == 0, output C only if C > '0'
# mem[0] = 0 means skip, mem[nonzero] = value means output

# This is getting even more complex. Let me simplify by just
# handling the three cases explicitly.
