# Electrical and Mathematical Engineering Calculations In Python

# Ohm's Law Calculator


# Display Values

V = 120       # Voltage (Volts)
R = 20        # Resistance (Ohms)

# Calculate the current
I = V / R

# Calculate the power and display calcuations
P = V * I

print("Voltage =", V, "V")
print("Resistance =", R, "Ohms")
print("Current =", I, "A")
print("Power =", P, "W")

# Resistance Calculations

# Dsiplay Resistor Valaues in Ohms (Ω) of the voltage divider circuit
R1 = 10
R2 = 20
R3 = 30

# Display the Series resistance calculation
R_series = R1 + R2 + R3

# Display the Parallel resistance calculation 
R_parallel = 1 / (1/R1 + 1/R2 + 1/R3)

print("Series Resistance =", R_series, "Ohms")
print("Parallel Resistance =", R_parallel, "Ohms")

# AC Electircal Calculations

# Import Libaries
import numpy as np

# AC circuit parameters
V = 230
I = 10
PF = 0.85

# Calculate the Apparent Power Equation 
S = V * I

# Calculate the Real Power Equation 
P = V * I * PF

# Caculate the Reactive Power Equation 
Q = V * I * np.sqrt(1 - PF**2)

print("Apparent Power =", S, "VA")
print("Real Power =", P, "W")
print("Reactive Power =", Q, "VAR")


# Transformer Calculations

# Display the given variables

Vp = 2400
Vs = 240
Np = 1000

# Calculate the turns ration
ratio = Vp / Vs

# Calculate secondary turns
Ns = Np / ratio

print("Turns Ratio =", ratio)
print("Primary Turns =", Np)
print("Secondary Turns =", Ns)


# Engineering Mathematics using Spyder

#Import Libraries

import numpy as np

# Dsiplay numpy arrays 

A = np.array([[2, 3],
              [4, 5]])

B = np.array([[1, 2],
              [3, 4]])

# Print the operations

print("Addition:")
print(A + B)

print("Multiplication:")
print(np.dot(A, B))

print("Determinant:")
print(np.linalg.det(A))

print("Inverse:")
print(np.linalg.inv(A))

# Solving simultaneous equations using NumPy

# Import the NumPy library for numerical calculations
import numpy as np

# Display the coefficients of x and y in the equations:
# 2x + 3y = 12
# 4x +  y = 10
A = np.array([[2, 3],
              [4, 1]])

# Print the constant values on the right-hand side
B = np.array([12, 10])

# Solve the simultaneous equations using NumPy's solve() function
# The function calculates the values of x and y
solution = np.linalg.solve(A, B)

# Display the calculated value of x
print("x =", solution[0])

# Print the calculated value of y
print("y =", solution[1])



# Plotting mathematical functions

# Import the required libraries
import numpy as np
import matplotlib.pyplot as plt

# Generate 200 equally spaced values of x between -10 and 10
x = np.linspace(-10, 10, 200)

# Define the quadratic mathematical function
# y = x² + 2x + 1
y = x**2 + 2*x + 1

# Plot the quadratic function and label specifies the name displayed in the legend
plt.plot(x, y, label="y = x² + 2x + 1")

# Show the label to the horizontal (X) axis
plt.xlabel("X values")

# Include the label to the vertical (Y) axis
plt.ylabel("Y values")

# Display the title to the graph
plt.title("Quadratic Function")

# Display grid lines on the graph
plt.grid(True)

# Display the legend on the graph
plt.legend()

# Display the final plotted graph
plt.show()

# Import SymPy for symbolic mathematical calculations
import sympy as sp

# Display  x as a symbolic mathematical variable
x = sp.symbols('x')

# Differentiation and Integration Calculations 

# Define function
f = 3*x**3 + 2*x**2 + 5*x + 7

# Display the Differentiation calculation
derivative = sp.diff(f, x)

# Display the Integration calculation
integral = sp.integrate(f, x)

# Print the variables

print("Function =", f)
print("Derivative =", derivative)
print("Integral =", integral)

# Mathematical Limits using SymPy

# Import SymPy for symbolic calculations
import sympy as sp

# Define x as a symbolic variable
x = sp.symbols('x')

# Define the mathematical function
f = (x**2 - 4) / (x - 2)

# Calculate the limit as x approaches 2
limit_value = sp.limit(f, x, 2)

# Display the results
print("Function =", f)
print("Limit as x approaches 2 =", limit_value)


# Kirchhoff's Voltage Law (KVL)

# Display the supply voltage and voltage drops
V_supply = 24
V1 = 5
V2 = 8
V3 = 6

# Calculate the remaining voltage drop
V4 = V_supply - (V1 + V2 + V3)

# Print the voltage values
print("Supply Voltage =", V_supply, "V")
print("Voltage Drop 1 =", V1, "V")
print("Voltage Drop 2 =", V2, "V")
print("Voltage Drop 3 =", V3, "V")
print("Voltage Drop 4 =", V4, "V")

# Check that all voltage drops equal the supply voltage
Total_Voltage = V1 + V2 + V3 + V4

print("Total Voltage Drops =", Total_Voltage, "V")


# Kirchhoff's Current Law (KCL)

# Display the total current entering the circuit
I_total = 10

# Display the current flowing through each branch
I1 = 3
I2 = 4

# Calculate the remaining branch current
I3 = I_total - I1 - I2

# Print the current values
print("Total Current =", I_total, "A")
print("Branch Current 1 =", I1, "A")
print("Branch Current 2 =", I2, "A")
print("Branch Current 3 =", I3, "A")

# Check the total current flowing through the branches
Total_Current = I1 + I2 + I3

print("Total Branch Current =", Total_Current, "A")

# Solving Quadratic Equations

# Import NumPy for mathematical calculations
import numpy as np

# Display the coefficients of the quadratic equation
# x^2 - 5x + 6 = 0

a = 1
b = -5
c = 6

# Calculate the solutions using NumPy
roots = np.roots([a, b, c])

# Display the quadratic equation and its solutions
print("Quadratic Equation: x^2 - 5x + 6 = 0")
print("First Root =", roots[0])
print("Second Root =", roots[1])

# Electrical Energy Calculations

# Display the power and time values
P = 1500
t = 2

# Calculate the electrical energy used
E = P * t

# Convert the energy from Wh to kWh
E_kWh = (P / 1000) * t

# Print the calculated energy values
print("Power =", P, "W")
print("Time =", t, "Hours")
print("Electrical Energy =", E, "Wh")
print("Electrical Energy =", E_kWh, "kWh")
