Temperature = [22.5,55.6,48.32,46.25,25.5]
average = sum(Temperature)/len(Temperature)
print("average of the Temperature : ", average, "°C")
Temperature.append(36.5)
print(Temperature)
print(Temperature[2])
print(len(Temperature))

for temperature in Temperature:
    print(temperature) #To print the readings from the list

    for i in range(len(Temperature)):
        print("Reading",i+1,":",Temperature[i],"°C")