
# Engineering Statistical Analysis of Machine Performance


# Import the required libraries
import numpy as np
import matplotlib.pyplot as plt


# Create the Engineering Dataset

# Setting a random seed so the same data is generated every time
np.random.seed(42)

# Generating 200 random machine measurements
temperature = np.random.uniform(55, 95, 200)
pressure = np.random.uniform(4, 8, 200)
vibration = np.random.uniform(1, 5, 200)
speed = np.random.uniform(1200, 1800, 200)

# Display the calculation of the power consumption of the machine
power = (20 + 0.025 * speed + 0.4 * pressure
         + np.random.normal(0, 1.5, 200))

# Display the calculation of machine efficiency based on operating conditions
efficiency = (92 - 0.10 * (temperature - 70)
              + 0.35 * (pressure - 5)
              - 1.8 * vibration
              - 0.002 * (speed - 1500)
              + np.random.normal(0, 1.5, 200))

# Combine  all measurements into one dataset
data = np.column_stack((
    temperature, pressure, vibration,
    speed, power, efficiency
))

# Assign each column a name
names = ["Temperature", "Pressure", "Vibration",
         "Speed", "Power", "Efficiency"]

# Print the first five observations
print("First five observations:")
print(data[:5])


# Display Descriptive Statistical Analysis

# Calculating the mean, median, standard deviation and variance
# for each engineering variable
print("\nDescriptive Statistics")

for i in range(len(names)):

    print("\n", names[i])

    # Calculating the average value
    print("Mean:", round(np.mean(data[:, i]), 2))

    # Finding the middle value of the measurements
    print("Median:", round(np.median(data[:, i]), 2))

    # Measuring how far the values spread from the mean
    print("Standard Deviation:",
          round(np.std(data[:, i], ddof=1), 2))

    # Measuring the overall variation in the data
    print("Variance:",
          round(np.var(data[:, i], ddof=1), 2))


# Visualize the Histograms

# Creating six graphs to show the distribution of the measurements
plt.figure(figsize=(12, 8))

for i in range(6):

    # Creating a separate graph for each variable
    plt.subplot(2, 3, i + 1)

    # Displaying the frequency of the measurements
    plt.hist(data[:, i], bins=15,
             color='skyblue', edgecolor='black')

    # Adding the variable name as the graph title
    plt.title(names[i])

# Adding a main title to all histograms
plt.suptitle("Distribution of Machine Measurements")
plt.tight_layout()
plt.show()


# Display the Boxplots

# Creating boxplots to compare the engineering measurements
plt.figure(figsize=(10, 6))

# Displaying the median, quartiles and possible outliers
plt.boxplot(data, tick_labels=names)

plt.title("Boxplot of Machine Measurements")
plt.xticks(rotation=25)
plt.ylabel("Measurement Value")
plt.tight_layout()

plt.show()


# Calculate Correlation Analysis

# Calculating the correlation between all engineering variables
correlation = np.corrcoef(data, rowvar=False)

# Printing the correlation matrix
print("\nCorrelation Matrix:")
print(np.round(correlation, 3))

# Creating a heatmap to display the correlation values
plt.figure(figsize=(9, 6))

plt.imshow(correlation, cmap='coolwarm',
           vmin=-1, vmax=1)

# Adding a color scale to the heatmap
plt.colorbar(label="Correlation")

# Adding variable names to the horizontal and vertical axes
plt.xticks(range(6), names, rotation=35)
plt.yticks(range(6), names)

# Displaying the correlation values inside each box
for i in range(6):
    for j in range(6):

        plt.text(j, i, round(correlation[i, j], 2),
                 ha='center', va='center')

plt.title("Correlation Between Engineering Variables")
plt.tight_layout()
plt.show()


# Temperature and Efficiency Analysis

# Creating a scatter plot to study the relationship
# between temperature and machine efficiency
plt.figure(figsize=(8, 5))

plt.scatter(temperature, efficiency, color='blue')

# Adding labels to the graph
plt.xlabel("Temperature (°C)")
plt.ylabel("Efficiency (%)")
plt.title("Temperature vs Machine Efficiency")

# Calculating a linear trend line
line = np.polyfit(temperature, efficiency, 1)

# Displaying the trend line on the scatter plot
plt.plot(temperature, np.polyval(line, temperature),
         color='red')

plt.grid()
plt.show()


# Calculating the Confidence Interval

# Finding the average machine efficiency
mean_eff = np.mean(efficiency)

# Calculating the sample standard deviation
std_eff = np.std(efficiency, ddof=1)

# Finding the total number of observations
n = len(efficiency)

# Calculating the standard error of the mean
se = std_eff / np.sqrt(n)

# Calculating the approximate 95% confidence interval
lower = mean_eff - 1.96 * se
upper = mean_eff + 1.96 * se

# Displaying the confidence interval results
print("\n95% Confidence Interval")
print("Mean Efficiency:", round(mean_eff, 2))
print("Lower Limit:", round(lower, 2))
print("Upper Limit:", round(upper, 2))


# Hypothesis Testing

# Null hypothesis: Average machine efficiency is 90%
# Alternative hypothesis: Average machine efficiency is not 90%

# Setting the target efficiency
target = 90

# Calculating the test statistic
t_stat = (mean_eff - target) / se

# Setting the approximate critical value for 199 degrees of freedom
critical_value = 1.972

# Displaying the hypothesis testing results
print("\nHypothesis Testing")
print("T-statistic:", round(t_stat, 3))
print("Critical Value:", critical_value)

# Comparing the test statistic with the critical value
if abs(t_stat) > critical_value:

    print("Reject the null hypothesis.")

    print("Average efficiency is significantly different from 90%.")

else:

    print("Fail to reject the null hypothesis.")

    print("There is not enough evidence of a difference from 90%.")


# ANOVA Test

# Dividing the temperature measurements into three groups
low = efficiency[temperature < 68.5]

medium = efficiency[
    (temperature >= 68.5) & (temperature < 82)
]

high = efficiency[temperature >= 82]

# Combining the three groups into a list
groups = [low, medium, high]

# Calculating the overall average efficiency
overall_mean = np.mean(efficiency)

# Calculating the variation between the groups
SSB = sum(
    len(group) * (np.mean(group) - overall_mean)**2
    for group in groups
)

# Calculating the variation within each group
SSW = sum(
    np.sum((group - np.mean(group))**2)
    for group in groups
)

# Calculating the degrees of freedom
df_between = len(groups) - 1
df_within = len(efficiency) - len(groups)

# Calculating the mean square between groups
MSB = SSB / df_between

# Calculating the mean square within groups
MSW = SSW / df_within

# Calculating the ANOVA F-statistic
f_stat = MSB / MSW

# Display the ANOVA results
print("\nANOVA Results")
print("F-statistic:", round(f_stat, 3))

# Setting the approximate critical F-value at 5% significance
critical_f = 3.04

print("Critical F-value:", critical_f)

# Checking whether the differences between groups are significant
if f_stat > critical_f:

    print("There is a significant difference between groups.")

else:

    print("There is no significant difference between groups.")


# Multiply Linear Regression

# Selecting temperature, pressure, vibration and speed
# as the independent variables
X = np.column_stack((
    np.ones(200),
    temperature,
    pressure,
    vibration,
    speed
))

# Selecting machine efficiency as the dependent variable
y = efficiency

# Setting the random seed before dividing the dataset
np.random.seed(42)

# Randomly mixing the observation numbers
indices = np.random.permutation(len(y))

# Using 80% of the observations for training
train_size = int(0.8 * len(y))

# Selecting the training and testing observations
train_indices = indices[:train_size]
test_indices = indices[train_size:]

# Separating the independent variables
X_train = X[train_indices]
X_test = X[test_indices]

# Separating the actual efficiency values
y_train = y[train_indices]
y_test = y[test_indices]

# Calculating the regression coefficients using least squares
coefficients = np.linalg.lstsq(
    X_train, y_train, rcond=None
)[0]

# Using the regression model to predict efficiency
prediction = X_test @ coefficients

# Displaying the regression coefficients
print("\nRegression Coefficients")

print("Intercept:", coefficients[0])
print("Temperature:", coefficients[1])
print("Pressure:", coefficients[2])
print("Vibration:", coefficients[3])
print("Speed:", coefficients[4])


# Evaluate the Regression Performance

# Calculating the difference between actual and predicted values
errors = y_test - prediction

# Calculating the residual sum of squares
ss_res = np.sum(errors**2)

# Calculating the total sum of squares
ss_tot = np.sum((y_test - np.mean(y_test))**2)

# Calculating R-squared to measure model performance
r_squared = 1 - ss_res / ss_tot

# Calculating the mean squared error
mse = np.mean(errors**2)

# Calculating the root mean squared error
rmse = np.sqrt(mse)

# Calculating the mean absolute error
mae = np.mean(np.abs(errors))

# Displaying the regression performance results
print("\nRegression Results")

print("R-squared:", round(r_squared, 4))
print("MSE:", round(mse, 4))
print("RMSE:", round(rmse, 4))
print("MAE:", round(mae, 4))


# Display Actual vs Predicted Graph

# Comparing actual machine efficiency with predicted efficiency
plt.figure(figsize=(8, 5))

plt.scatter(y_test, prediction, color='blue')

# Drawing a reference line for perfect predictions
plt.plot(
    [min(y_test), max(y_test)],
    [min(y_test), max(y_test)],
    'r--'
)

# Include the title and labels in the plot
plt.xlabel("Actual Efficiency (%)")
plt.ylabel("Predicted Efficiency (%)")

plt.title("Actual vs Predicted Machine Efficiency")

plt.grid()
plt.show()


# Display Residual Analysis

# Create the graph to examine the prediction errors
plt.figure(figsize=(8, 5))

plt.scatter(prediction, errors, color='purple')

# Drawing a horizontal line at zero
plt.axhline(0, color='red', linestyle='--')

# Display the graph labels
plt.xlabel("Predicted Efficiency")
plt.ylabel("Prediction Errors")

plt.title("Regression Residual Analysis")

plt.grid()
plt.show()

# Check the operating condition of each machine
status = []

for i in range(len(temperature)):

    # Check if the machine is in critical condition
    if temperature[i] > 85 or vibration[i] > 4.5:
        status.append("Critical")

    # Check if the machine needs attention
    elif temperature[i] > 78 or vibration[i] > 3.5:
        status.append("Warning")

    # If neither condition is met, the machine is normal
    else:
        status.append("Normal")

# Display the total number of machines in each condition
print("\nMachine Operating Conditions")
print("Normal:", status.count("Normal"))
print("Warning:", status.count("Warning"))
print("Critical:", status.count("Critical"))



# Print Project Results

# Displaying the main results from the project
print("\nFinal Project Results")
print("Number of observations:", len(data))
print("Average efficiency:", round(mean_eff, 2))
print("Standard deviation:", round(std_eff, 2))
print("R-squared:", round(r_squared, 4))
print("RMSE:", round(rmse, 4))





