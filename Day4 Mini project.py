
# IoT Temperature Data Logger

temperatures = []

# Collect five readings
for i in range(5):
    print("\nReading", i + 1)

    temperature = float(input("Enter temperature: "))

    temperatures.append(temperature)

# Display all readings
print("\nAll temperature readings:")

for temperature in temperatures:
    print(temperature, "°C")

# Calculate statistics
average = sum(temperatures) / len(temperatures)

print("\nAverage temperature:", average, "°C")
print("Highest temperature:", max(temperatures), "°C")
print("Lowest temperature:", min(temperatures), "°C")
