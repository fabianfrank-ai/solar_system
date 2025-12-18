from matplotlib import pyplot as plt
import math
from matplotlib.animation import FuncAnimation
plt.style.use('dark_background')

from objects import Planet, Moons, Suns


def log_scale(x, y , epsilon=1e-10, scale=1e11):
    # scale positions for better visualization, prevent log(0) with epsilon

    # convert to polar coordinates
    r = math.sqrt(x**2 + y**2)
    # apply logarithmic scaling
    scaled_r = math.log10(r/scale + epsilon)

    # convert back to Cartesian coordinates
    angle = math.atan2(y, x)
    scaled_x = scaled_r * math.cos(angle)
    scaled_y = scaled_r * math.sin(angle)
    return scaled_x, scaled_y


# ====================================================================================
# create planets
# ====================================================================================
# turn the sun into a moveable object, as Jupiter and Saturn will have an impact on it ( marginal and negligible but for completeness )
Sun = Suns(weight=1.989e30, pos_x=0, pos_y=1, Jupiter = None, Saturn = None)

# create planets, with jupiter included for its impact on others
Jupiter = Planet(weight=1.898e27, pos_x=778, pos_y=0, Jupiter = None, Sun = Sun)  
Earth = Planet(weight=5.972e24, pos_x=151, pos_y=0, Jupiter = Jupiter, Sun = Sun)
Mars = Planet(weight=6.39e23, pos_x=228, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Venus = Planet(weight=4.867e24, pos_x=108, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Mercury = Planet(weight=3.285e23, pos_x=58, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Saturn = Planet(weight=5.683e26, pos_x=1434, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Uranus = Planet(weight=8.681e25, pos_x=2871, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Neptune = Planet(weight=1.024e26, pos_x=4495, pos_y=0, Jupiter=Jupiter, Sun=Sun)

Sun.jupiter = Jupiter
Sun.saturn = Saturn

# create dwarf planets
Pluto = Planet(weight=1.31e22, pos_x=5906.4, pos_y=0, Jupiter=Jupiter, Sun=Sun)
Ceres = Planet(weight=9.39e20, pos_x=414.0, pos_y=0, Jupiter=Jupiter, Sun=Sun)

# create moons
Earth_moon = Moons(weight=7.35e22, pos_x=151, pos_y=0, planet=Earth)


# ====================================================================================
# setup plot
# ====================================================================================
fig, (ax) = plt.subplots(1, 1, figsize=(16, 16))

ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-4.6, 4.6)
ax.spines['left'].set_position('center')
ax.spines['bottom'].set_position('center')
ax.axis("off")

# ====================================================================================
# animation function
# ====================================================================================

# scatter sun and planets
Sun_data = ax.scatter(*log_scale(Sun.pos_x, Sun.pos_y), s = 2000, color="orange", edgecolors="red")
Earth_data = ax.scatter(*log_scale(Earth.pos_x, Earth.pos_y), s = 20, color="blue", edgecolors="green")
Mars_data = ax.scatter(*log_scale(Mars.pos_x, Mars.pos_y), s = 15, color="red", edgecolors="darkred")
Venus_data = ax.scatter(*log_scale(Venus.pos_x, Venus.pos_y), s = 18, color="yellow", edgecolors="gold")
Jupiter_data = ax.scatter(*log_scale(Jupiter.pos_x, Jupiter.pos_y), s = 200, color="brown", edgecolors="saddlebrown")
Mercury_data = ax.scatter(*log_scale(Mercury.pos_x, Mercury.pos_y), s = 10, color="grey", edgecolors="darkgrey")
Saturn_data = ax.scatter(*log_scale(Saturn.pos_x, Saturn.pos_y), s = 150, color="goldenrod", edgecolors="darkgoldenrod")
Uranus_data = ax.scatter(*log_scale(Uranus.pos_x, Uranus.pos_y), s = 70, color="lightblue", edgecolors="deepskyblue")
Neptune_data = ax.scatter(*log_scale(Neptune.pos_x, Neptune.pos_y), s = 70, color="darkblue", edgecolors="navy")
Pluto_data = ax.scatter(*log_scale(Pluto.pos_x, Pluto.pos_y), s = 5, color="white", edgecolors="lightgrey")
Ceres_data = ax.scatter(*log_scale(Ceres.pos_x, Ceres.pos_y), s = 5, color="lightgrey", edgecolors="grey")

# scatter moons
#Earth_moon_data = ax.scatter(*log_scale(Earth_moon.pos_x, Earth_moon.pos_y), s = 5, color="lightgrey", edgecolors="grey")

text = ax.text(-4.5, 4.2, "Solar System Simulation", fontsize=12, color="white")


# ====================================================================================
# update function for animation
# ====================================================================================
def update(i):
    Sun.move(steps=60)
    
    # move planets
    Earth.move(steps=60)
    Mars.move(steps=60)
    Venus.move(steps=60)
    Jupiter.move(steps=60)
    Mercury.move(steps=60)
    Saturn.move(steps=60)
    Neptune.move(steps=60)
    Uranus.move(steps=60)
    
    Pluto.move(steps=60)
    Ceres.move(steps=60)

    #Earth_moon.move(steps=60)

    Sun_data.set_offsets([*log_scale(Sun.pos_x, Sun.pos_y)])
    Earth_data.set_offsets([*log_scale(Earth.pos_x, Earth.pos_y)])
    Mars_data.set_offsets([*log_scale(Mars.pos_x, Mars.pos_y)])
    Venus_data.set_offsets([*log_scale(Venus.pos_x, Venus.pos_y)])
    Jupiter_data.set_offsets([*log_scale(Jupiter.pos_x, Jupiter.pos_y)])
    Mercury_data.set_offsets([*log_scale(Mercury.pos_x, Mercury.pos_y)])
    Saturn_data.set_offsets([*log_scale(Saturn.pos_x, Saturn.pos_y)])
    Uranus_data.set_offsets([*log_scale(Uranus.pos_x, Uranus.pos_y)])
    Neptune_data.set_offsets([*log_scale(Neptune.pos_x, Neptune.pos_y)])
    Pluto_data.set_offsets([*log_scale(Pluto.pos_x, Pluto.pos_y)])
    #Earth_moon_data.set_offsets([*log_scale(Earth_moon.pos_x, Earth_moon.pos_y)])
    Ceres_data.set_offsets([*log_scale(Ceres.pos_x, Ceres.pos_y)])

   

    return Earth_data, Mars_data, Venus_data, Jupiter_data, Mercury_data, Saturn_data, Uranus_data, Neptune_data, Pluto_data#, Earth_moon_data

#==================================================================================
# run animation
# ====================================================================================
anim = FuncAnimation(fig, update, frames=365, interval= 20 , blit=False, repeat = True)


plt.show()