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



# The body class handles the states of each body in our system. Body class only holds state and a method to manipulate movement of objects locally
class Body:
    #intializing function
    def __init__(self, name, mass, position, velocity):
        self.name = name
        self.mass = mass
        self.position = position
        self.velocity = velocity
        self.force = 0
        pass



# function that applies acceleration onto body ( creating new velocity and new position)
def velocity_comp():

    for body in bodies:
        mass = body.mass
        dt = 0.01
        mass = body.mass
        current_velocity = np.array(body.velocity)
        acceleration = body.force/mass
        velocity_new = current_velocity + (acceleration * dt)

        position_comp(body, velocity_new, dt)
    
    pass

def position_comp(body, velocity, dt):
    velocity = velocity

    body.position = body.position + (velocity*dt)

    print(f"the {body.name}'s position is now {body.position}")
    body.force = 0
    print(body.force)
    pass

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

            print(f"{body1.name}'s gravitational force on it is: {body1.force}")
            print(f"{body2.name} is gravitationally attracted by thsi force: {body2.force}")
    # # F = G[m1xm2/r^2]rhat
    # m1 = body1.mass
    # m2 = body2.mass
    # grav_const = 6.67e-11
    
    # m1_pos = body1.position
    # m2_pos = body2.position
    # r_ar2 = m1_pos - m2_pos
    # r_ar1 = m2_pos - m1_pos
    # r = abs(r)
    # rhat1 = r_ar1/r
    # rhat2 = r_ar2/r

    # calc1 = (m1*m2/r)*grav_const*rhat1
    # calc2 = (m1*m2/r)*grav_const*rhat2

    # body1.acceleration(body1, calc1)
    # body2.acceleration(body2, calc2)

Earth = Body("Earth", 5.972e24, [0.0,1.5e11], [0.0, 1.07e8])
Sun = Body("Sun", 1.9891e30, [0.0,0.0], [0.0, 0])
bodies = [Earth, Sun]

force_comp()
velocity_comp()
force_comp()
velocity_comp()
force_comp()
velocity_comp()

# loop that runs functions
# while True:
#     force_comp()
#     velocity_comp()






# infinite running loop except if problems



