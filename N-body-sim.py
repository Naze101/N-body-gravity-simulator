# N-body-sim


#F = G((M1 x M2)/r^2)hat r 

# G = grav constance
# M1 and M2 = bodies of mass
# r = distance between each other
# hat r = directional vector (for telling us direction of force)


# we want to be able to put different object:

# - different mass
# - different positions
# - different velocities

# and have them orbit each other

# import libraries: 
# numpy for doing vector math and creating arrays
# matplotlib for graphing out orbit
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider
from matplotlib.widgets import Button
# The body class handles the states of each body in our system. Body class only holds state and a method to manipulate movement of objects locally
class Body:
    #intializing function
    def __init__(self, name, mass, position, velocity):
        self.name = name
        self.mass = mass
        self.position = position
        self.velocity = velocity
        self.force = np.zeros(2)
        self.history = [self.position.copy()]
        pass



# function that applies acceleration onto body ( creating new velocity and new position)
def velocity_comp(dt):
    for body in bodies:
        mass = body.mass
        current_velocity = np.array(body.velocity)
        acceleration = body.force/mass
        velocity_new = current_velocity + (acceleration * dt)
        body.velocity = velocity_new
        # position_comp(body, velocity_new, dt)
    
    pass
# Function that computes position and applies to body
def position_comp(dt):

    # body.position = body.position + (velocity*dt)
    # body.force = np.zeros(2)
    # body.history.append(body.position.copy())


    for body in bodies:
        body.position = body.position + (body.velocity*dt)
        body.force = np.zeros(2)
        if len(body.history) > 500:
            body.history.pop(0)
        body.history.append(body.position.copy())

# Force Computation: Compute acceleration of each body and then return
def force_comp():
    
    for i in range(len(bodies)):
        body1 = bodies[i]
        for j in range(i+1, len(bodies)):
            body2 = bodies[j]
            m1 = body1.mass
            m2 = body2.mass
            G = 6.67e-11
            m1_pos = np.array(body1.position)
            m2_pos = np.array(body2.position)
            r = m2_pos - m1_pos # calculating radius
            r_mag = np.linalg.norm(r) # turning the array into a scalar quanitity
            rhat = r/r_mag
            calc = (G*m1*m2/r_mag**2)*rhat
            body1.force = body1.force + calc
            body2.force = body2.force - calc
# Calculates total energy in a system to check for energy error in orbits           
def total_energy():
    G = 6.67e-11
    KE = 0
    PE = 0

    # Kinetic Energy

    for body in bodies:

        vmag = np.linalg.norm(body.velocity)
        KE += 0.5 * body.mass * vmag**2

    for i in range(len(bodies)):
        body1 = bodies[i]
        for j in range(i+1, len(bodies)):
            body2 = bodies[j]
            rmag = np.linalg.norm(body2.position - body1.position)
            PE -= (G*body1.mass*body2.mass/rmag)
    return KE + PE

# Function to plot energy error over time
def plot_experiment(delta_E, time):
    
    plt.figure(2)
    plt.plot(time, delta_E)
    plt.xlabel("Time (s)")
    plt.ylabel("Total Energy (J)" )
    plt.title("Energy Error over time")
    plt.grid(True)
    plt.show()

#Plotting figures statically
# def plot_points():
#     plt.figure(1)
#     for body in bodies:
#         history = np.array(body.history)
#         plt.plot(history[:, 0], history[:,1], label = body.name)

#     plt.scatter(0,0, color = "yellow", label = "Bary Center")
#     plt.legend()
#     plt.xlabel("positions: x-axis (meters)")
#     plt.ylabel("positions: y-axis (meters)")
#     plt.title("Orbital Simulation")
#     plt.axis("equal")

#     plt.show()
#pausing animation function

def pause(event):
    global but_pause
    if but_pause:
        ani.event_source.start()
    else:
        ani.event_source.stop()
    but_pause = not but_pause
    

# Update function for Animation
def update(frame):
    dt = 1000
    steps_per_frame = int(speed_slider.val)
    if but_pause:
        return lines + points
    
    for _ in range(steps_per_frame):
        force_comp()
        velocity_comp(dt)
        position_comp(dt)

        E = total_energy()
        energy.append(E)
        time.append(dt*_)
    # Enumerate is holder for the position within bodies. ie: p1 in bodies = [A, B, C]
    for i, body in enumerate(bodies):
        x_pos = [p[0] for p in body.history]
        y_pos = [p[1] for p in body.history]
        # --- This is to get x and y values if not using numpy
        x1_pos = x_pos[199]
        y1_pos = y_pos[199]
        print(x1_pos)
        print(y1_pos)
        # #Numpy:
        # x_pos = body.history[:,0]
        # y_pos = body.history[:, 1]
        lines[i].set_data(x_pos,y_pos)
        points[i].set_data([x_pos[-1]], [y_pos[-1]])
    return lines



# Bodies:   
Earth = Body("Earth", 5.972e24, [0.0,1.5e8], [29740.31, 0.0])
Earth1 = Body("Earth1", 5.972e29, [0.0,1.8e11], [29740.31, 0.0])
Sun = Body("Sun",1.9891e30, [0,0.0], [0.0, 0.0])
Star1 = Body("Star1", 1.9891e30, [-1e11,0.0], [0.0, 25755.87])
Star2 = Body("Star2", 1.9891e30, [1e11,0.0], [0.0,-25755.87] )
Asteroid = Body("Asteroid", 1e20, [2.2e11, 0], [0, -24000])
# Body class:
bodies = [Star1, Star2] 


dt = 1000
steps = int(126760) # @dt = 1000, steps = 31690 = 1 orbit

energy = []
time = []
# for step in range(steps):
#     force_comp()
#     velocity_comp(dt)
#     position_comp(dt)

#     E = total_energy()
#     energy.append(E)
#     time.append(step*dt)

# The code below is for testing orbits without animation
# E0 = energy[0]
# delta_E = [E-E0 for E in energy]
# plot_points()
# plot_experiment(delta_E, time)

# -- Declaring steps per frame for update() to use
steps_per_frame = 200
figure, axes = plt.subplots()
figure.set_facecolor("black")
axes.set_title("Movement through space")
axes.set_xlabel("x")
axes.set_ylabel("y")
axes.set_xlim(-7e11,7e11)
axes.set_ylim(-7e11,7e11)
axes.set_facecolor("black")
for spine in axes.spines.values():
    spine.set_visible(False)
    spine.set_linewidth(2)
axes.tick_params(color = "white", labelcolor = "white")
axes.tick_params(top = True, labeltop = True, right = True, labelright = True)
axes.set_aspect("equal", adjustable = "datalim")
axes.set_autoscale_on(False)
axes.scatter(0,0, color = "yellow", label = "Bary Center")


# creation of a list, "lines" to put multiple plotted lines
lines = []
points = []
for body in bodies:
    x,y = body.position
    line, = axes.plot([x],[y], label = body.name)
    point, = axes.plot([x],[y], 'o', markersize = 2)
    points.append(point)
    lines.append(line)
# defining the slider and button widgets
ax_slider = plt.axes([0.2, 0.02, 0.6, 0.03])
speed_slider = Slider(ax_slider, "Speed", 1, 1000, valinit = 200)

but_ax_slider = plt.axes([0.1,0.05, 0.1, 0.1 ])
stop_button = Button(but_ax_slider, "Stop Sim", )
but_pause = False
stop_button.on_clicked(pause)

axes.legend()


ani = FuncAnimation(fig=figure, func=update, frames=2548, interval=10, repeat = False)
plt.show()
# plot_points()
