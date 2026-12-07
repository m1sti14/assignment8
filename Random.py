import numpy as np
import random
import matplotlib.pyplot as plt

steps = 1
meanLog = []
meanSquaredLog = []
walkerLog = np.zeros((2, 500))
for i in range(500):
    walkerLog[1,:] = random.randint(-1,1) # Fill second row with the step for each walker
    walkerLog[0,:] += walkerLog[1,:] # Step
    mean = np.mean(walkerLog[0,:])
    meanSquared = np.mean(walkerLog[0,:]**2)
    meanLog.append(mean)
    meanSquaredLog.append(meanSquared)

plt.plot(np.linspace(0,500,500),meanSquaredLog)
plt.xlabel("Number of Steps")
plt.ylabel("Mean Displacement Squared")
plt.title("Mean Displacement Squared vs Number of Steps")
plt.savefig("./images/meanSquared.png")
plt.close()