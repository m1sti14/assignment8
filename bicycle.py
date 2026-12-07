import numpy as np
import matplotlib.pyplot as plt


class bicycle:
    def __init__(self):
        self.v0 = 4
        self.m = 70
        self.P = 400
        self.Cd = 0.9
        self.A = 0.33
        self.density = 1.2 # Density of air
        self.viscosity = 2E-5
        self.h = 2
        self.dt = 0.1
        self.force = 0
        self.t = np.arange(0,200,self.dt)
        self.v = self.v0


    def dvdt(self):
        self.calcForces()
        return self.force / self.m * self.dt

    def calcVelocities(self):
        self.vLog = [self.v0]
        for i in range(len(self.t)-1):
            dv = self.dvdt()
            self.v = self.vLog[-1] + dv
            self.vLog.append(self.v)

    def dragFirstTerm(self):
        return -self.viscosity * self.A * self.v * 1 / self.h

    def dragSecondTerm(self):
        return -0.5 * self.Cd * self.density * self.A * self.v**2

    def calcForces(self):
        driving = self.P / self.v
        drag1 = self.dragFirstTerm()
        drag2 = self.dragSecondTerm()
        self.force = driving + drag1 + drag2

    def main(self):
        self.calcVelocities()
        plt.plot(self.t, self.vLog, c="r")
        plt.xlabel("Time (sec)")
        plt.ylabel("Velocity (m/s)")
        plt.title("Velocity (m/s) vs Time (sec)")
        plt.savefig("images/bike.png")


if __name__ == "__main__":
    bike = bicycle()
    bike.main()