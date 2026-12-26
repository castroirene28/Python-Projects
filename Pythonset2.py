
# Name: Irene Castro

# Coding Exercise A-1 
 
 # Given Inputs and Equation Setup
 
 # Time Spent : 4 Hours
 
 # Collaborators: None

# Enter Variables of Yearly Salary, Saved Portion, and Cost of Dream Home as floats

yearly_salary = float(input("Enter your yearly salary to start: "))
portion_saved = float(input("Enter portion of salary required to save as a decimal: "))
cost_of_dream_home = float(input("Enter the cost of your dream home: "))

# Enter the given values
portion_down_payment = 0.25
amount_saved = 0
r = 0.05
months = 0

# Calculate how much money is needed for a down payment
down_payment = cost_of_dream_home * portion_down_payment

# Calculate the amount of salary saved each month
monthly_salary = yearly_salary / 12
monthly_savings = monthly_salary * portion_saved

# Keep increasing money until enough is saved
while amount_saved < down_payment :
    
    # Calculate the interest earned from the money already saved
    monthly_return = amount_saved * (r / 12)

    # Add the monthly savings and interest to the total
    amount_saved = amount_saved + monthly_savings + monthly_return

    # Count each month
    months = months + 1

# Display the number of months needed
print("Number of months:", months)


# Coding Exercise A-2
 
# While Loop Logic

# Time Spent : 4 Hours

# Collaborators: None

# Enter Variables of Yearly Salary, Saved Portion, and Cost of Dream Home as floats
yearly_salary = float(input("Enter your yearly salary to start "))
portion_saved = float(input("Enter portion of salary required to save as a decimal: "))
cost_of_dream_home = float(input("Enter the cost of your dream home: "))

# Enter the given values
portion_down_payment = 0.25
amount_saved = 0
r = 0.05
months = 0

# Find the down payment amount that is required
down_payment = cost_of_dream_home * portion_down_payment

# Find how much is saved from the salary each month
monthly_salary = yearly_salary / 12
monthly_savings = monthly_salary * portion_saved

# Keep saving until the down payment is reached
while amount_saved < down_payment :
    
    # Include  monthly interest
    monthly_return = amount_saved * (r / 12)

    # Include savings and interest to the total amount saved
    amount_saved = amount_saved + monthly_savings + monthly_return

    # Increase the number of months
    months = months + 1

# Show the result
print("Number of months:", months)


# Coding Exercise B-1

# Time Spent : 4 Hours

# Collaborators: None


# Enter the given rate values
annual_return = 0.05
portion_down_payment = 0.25

# Enter Variables of Yearly Salary, Saved Portion, Semi Annual Raise, and  Cost of Dream Home

yearly_salary = float(input("Enter your yearly salary to start: "))
portion_saved = float(input("Enter the percent of your salary requires to save, as a decimal: "))
cost_of_dream_home = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

# Find out the amount of money required for the down payment
down_payment = cost_of_dream_home * portion_down_payment

# Enter 0 for current savings and months
current_savings = 0
months = 0

# Savings amount until down payment goal is suceeded

while current_savings < down_payment:
    
    # Calculate the monthly salary
    monthly_salary = yearly_salary / 12

    # Calculate the monthly investment return
    current_savings += current_savings * (annual_return / 12)

    # Calculate the amount saved from the monthly salary
    current_savings += monthly_salary * portion_saved

    # Count the number of months
    months += 1

    # Add the yearly salary every 6 months
    if months % 6 == 0:
        yearly_salary = yearly_salary * (1 + semi_annual_raise)

# Print the number of months needed
print("Number of months:", months)
