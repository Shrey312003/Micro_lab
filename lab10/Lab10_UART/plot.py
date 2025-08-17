import matplotlib.pyplot as plt
import numpy as np

file = open('lab10.txt', 'r')

# Read the contents of the file
lines = file.readlines()

# Store the lines in an array
array = []
i =0 
for line in lines:
    array.append(line)
    i+=1

# Close the file
file.close()

int_array = [int(x) for x in array]

xpoints = np.arange(i)
ypoints = np.array(int_array)

plt.plot(xpoints, ypoints)
plt.show()