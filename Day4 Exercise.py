temperature = [21.5, 23.0, 24.5, 22.0]
temperature.append(25.5)

for i in temperature:
    print(i, "°C")

average = sum(temperature)/ len(temperature)
print("Average of Temperature : " , average, "°C")


print(temperature)
print(temperature[0])
print(temperature[-1])