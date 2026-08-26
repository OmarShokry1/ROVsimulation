import math
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

class Rover:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
        self.xh=[x]
        self.yh=[y]

    def move(self,d,a):
        a=math.radians(a)
        self.x=self.x+d*math.cos(a)
        self.y=self.y+d*math.sin(a)
        self.xh.append(self.x)
        self.yh.append(self.y)


class RoverRandomizer:
    def __init__(self):
        self.minD=1
        self.maxD=15
        self.minA=0
        self.maxA=360

    def generate_movement(self):
        d=random.uniform(self.minD,self.maxD)
        a=random.uniform(self.minA,self.maxA)
        return d,a


class RoverSimulation:
    def __init__(self):
        self.r=Rover()
        self.random=RoverRandomizer()

        self.fig,self.ax=plt.subplots()

        self.ax.set_title("Rover Grid Navigation")
        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.grid()

        self.path,=self.ax.plot([],[],"b-",label="Path")
        self.pos,=self.ax.plot([],[],"ro",label="Rover")
        self.ax.legend()

    def manual(self):
        print("\nManual mode")
        print("enter quit to stop")

        while True:
            s=input("distance,angle: ")

            if s.lower()=="quit":
                break

            try:
                x=s.split(",")
                d=float(x[0])
                a=float(x[1])

                self.r.move(d,a)

                print("position:",round(self.r.x,2),round(self.r.y,2))

            except:
                print("bad input")

        self.path.set_data(self.r.xh,self.r.yh)
        self.pos.set_data([self.r.x],[self.r.y])

        self.ax.relim()
        self.ax.autoscale_view()
        plt.show()

    def update(self,i):
        d,a=self.random.generate_movement()
        self.r.move(d,a)

        self.path.set_data(self.r.xh,self.r.yh)
        self.pos.set_data([self.r.x],[self.r.y])

        x1=min(self.r.xh)
        x2=max(self.r.xh)
        y1=min(self.r.yh)
        y2=max(self.r.yh)

        self.ax.set_xlim(x1-10,x2+10)
        self.ax.set_ylim(y1-10,y2+10)

        return self.path,self.pos

    def random_mode(self):
        print("random mode running...")

        ani=animation.FuncAnimation(
            self.fig,
            self.update,
            frames=200,
            interval=500,
            blit=False
        )

        plt.show()


if __name__=="__main__":

    sim=RoverSimulation()

    print("Rover Control System")
    print("1. manual")
    print("2. random")

    c=input("choice: ")

    if c=="1":
        sim.manual()
    elif c=="2":
        sim.random_mode()
    else:
        print("invalid")