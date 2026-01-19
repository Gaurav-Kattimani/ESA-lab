import sys
import math

if len(sys.argv) == 2:
    radius = float(sys.argv[1])
else:
    radius=5

area=math.pi * radius * radius
circum= 2 * math.pi * radius

print(f"Area :", {area})
print(f"Circumference :", {circum})
