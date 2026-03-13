#!/usr/bin/env python3
"""Generate mov code for printf (2280)"""

# Output the complete program
lines = []

lines.append("# 2280 - printf - generated code")
lines.append("# Read ASCII character and output its decimal code")
lines.append("")

# Read input
lines.append("A<I")
lines.append("")

# Build lookup tables
# Hundreds lookup at 0-255
lines.append("# Hundreds digit lookup (0-255)")
for i in range(256):
    h = 48 + (i // 100)  # ASCII '0', '1', or '2'
    lines.append(f"[{i}]<{h}")

lines.append("")
lines.append("B<[A]")
lines.append("")

# Output hundreds if > '0'
lines.append("# Output hundreds (skip if '0')")
lines.append("[48]<0")
lines.append("[49]<49")
lines.append("[50]<50")
lines.append("O<[B]")
lines.append("")

# Tens lookup at 256-511
lines.append("# Tens digit lookup (256-511)")
for i in range(256):
    t = 48 + ((i // 10) % 10)  # ASCII digit
    pos = 256 + i
    if pos <= 511:
        lines.append(f"[{pos}]<{t}")

lines.append("")
lines.append("C<[A+256]")
lines.append("")

# Whether to output tens
lines.append("# Check if should output tens digit")
lines.append("[460]<0")
lines.append("[461]<1")
lines.append("[462]<1")
lines.append("E<[B+412]")
lines.append("")

# Offset for conditional output
lines.append("[0]<0")
lines.append("[1]<10")
lines.append("F<[E]")
lines.append("")

# Output decision table for tens
lines.append("# Tens output decision")
for c in range(48, 58):  # '0'-'9'
    if c == 48:
        lines.append(f"[{c}]<0")  # Don't output leading zero tens
    else:
        lines.append(f"[{c}]<{c}")

for c in range(48, 58):
    lines.append(f"[{c+10}]<{c}")  # Always output when hundreds exist

lines.append("O<[C+F]")
lines.append("")

# Ones digit lookup (reuse 0-255, overwriting hundreds lookup)
lines.append("# Ones digit lookup (overwriting)")
for i in range(256):
    o = 48 + (i % 10)
    lines.append(f"[{i}]<{o}")

lines.append("")
lines.append("O<[A]")
lines.append("")

# Halt
lines.append("Z<1")

# Write to file
with open('/workspace/problem_008/code/2280.mv', 'w') as f:
    f.write('\n'.join(lines) + '\n')

print(f"Generated {len(lines)} lines")
