from matplotlib import pyplot as plt
import math
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider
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
fig, (ax) = plt.subplots(1, 1, figsize=(8, 8), subplot_kw={'projection': '3d'})

ax.set_title("Solar System Simulation", fontsize=20, pad=20)

ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-4.6, 4.6)
ax.set_zlim(-4.6, 4.6)
ax.set_box_aspect([1,1,1])  # equal aspect ratio
ax.spines['left'].set_position('center')
ax.spines['bottom'].set_position('center')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.set_xlabel("X Position (log scale)", labelpad=15)
ax.set_ylabel("Y Position (log scale)", labelpad=15)
ax.set_zlabel("Z Position (log scale)", labelpad=15)

# adjust the main plot to make room for the sliders
fig.subplots_adjust(left=0.25, bottom=0.25)

speed_slider_ax = fig.add_axes([0.25, 0.1, 0.65, 0.03], facecolor='lightgoldenrodyellow')
speed_slider = Slider(
    ax=speed_slider_ax,
    label='Simulation Speed',
    valmin=10,
    valmax=1000,
    valinit=60,
)


# ====================================================================================
# animation function
# ====================================================================================

# scatter sun and planets
Sun_data = ax.scatter(*log_scale(Sun.pos_x, Sun.pos_y), s = 3000, color="yellow", edgecolors="gold")
Earth_data = ax.scatter(*log_scale(Earth.pos_x, Earth.pos_y), s = 30, color="blue", edgecolors="lightblue")
Mars_data = ax.scatter(*log_scale(Mars.pos_x, Mars.pos_y), s = 20, color="red", edgecolors="lightcoral")
Venus_data = ax.scatter(*log_scale(Venus.pos_x, Venus.pos_y), s = 28, color="orange", edgecolors="gold")
Jupiter_data = ax.scatter(*log_scale(Jupiter.pos_x, Jupiter.pos_y), s = 300, color="brown", edgecolors="sandybrown")
Mercury_data = ax.scatter(*log_scale(Mercury.pos_x, Mercury.pos_y), s = 15, color="grey", edgecolors="darkgrey")
Saturn_data = ax.scatter(*log_scale(Saturn.pos_x, Saturn.pos_y), s = 180, color="goldenrod", edgecolors="khaki")
Uranus_data = ax.scatter(*log_scale(Uranus.pos_x, Uranus.pos_y), s = 150, color="lightblue", edgecolors="deepskyblue")
Neptune_data = ax.scatter(*log_scale(Neptune.pos_x, Neptune.pos_y), s = 150, color="darkblue", edgecolors="royalblue")

# scatter dwarf planets
Pluto_data = ax.scatter(*log_scale(Pluto.pos_x, Pluto.pos_y), s = 8, color="lightgrey", edgecolors="grey")
Ceres_data = ax.scatter(*log_scale(Ceres.pos_x, Ceres.pos_y), s = 6, color="lightgrey", edgecolors="grey")

# scatter moons
#Earth_moon_data = ax.scatter(*log_scale(Earth_moon.pos_x, Earth_moon.pos_y), s = 5, color="lightgrey", edgecolors="grey")



# ====================================================================================
# update function for animation
# ====================================================================================
def update(i):
    # convert days to steps based on slider value, use int for whole number of steps
    Sun.move(steps=int(speed_slider.val))

    # move planets
    Earth.move(steps=int(speed_slider.val))
    Mars.move(steps=int(speed_slider.val))
    Venus.move(steps=int(speed_slider.val))
    Jupiter.move(steps=int(speed_slider.val))
    Mercury.move(steps=int(speed_slider.val))
    Saturn.move(steps=int(speed_slider.val))
    Neptune.move(steps=int(speed_slider.val))
    Uranus.move(steps=int(speed_slider.val))

    Pluto.move(steps=int(speed_slider.val))
    Ceres.move(steps=int(speed_slider.val))

    #Earth_moon.move(steps=60)

    # update scatter plot data
    Sun_data._offsets3d = ([log_scale(Sun.pos_x, Sun.pos_y)[0]], [log_scale(Sun.pos_x, Sun.pos_y)[1]], [0])
    Earth_data._offsets3d = ([log_scale(Earth.pos_x, Earth.pos_y)[0]], [log_scale(Earth.pos_x, Earth.pos_y)[1]], [0])
    Mars_data._offsets3d = ([log_scale(Mars.pos_x, Mars.pos_y)[0]], [log_scale(Mars.pos_x, Mars.pos_y)[1]], [0])
    Venus_data._offsets3d = ([log_scale(Venus.pos_x, Venus.pos_y)[0]], [log_scale(Venus.pos_x, Venus.pos_y)[1]], [0])
    Jupiter_data._offsets3d = ([log_scale(Jupiter.pos_x, Jupiter.pos_y)[0]], [log_scale(Jupiter.pos_x, Jupiter.pos_y)[1]], [0])
    Mercury_data._offsets3d = ([log_scale(Mercury.pos_x, Mercury.pos_y)[0]], [log_scale(Mercury.pos_x, Mercury.pos_y)[1]], [0])
    Saturn_data._offsets3d = ([log_scale(Saturn.pos_x, Saturn.pos_y)[0]], [log_scale(Saturn.pos_x, Saturn.pos_y)[1]], [0])
    Uranus_data._offsets3d = ([log_scale(Uranus.pos_x, Uranus.pos_y)[0]], [log_scale(Uranus.pos_x, Uranus.pos_y)[1]], [0])
    Neptune_data._offsets3d = ([log_scale(Neptune.pos_x, Neptune.pos_y)[0]], [log_scale(Neptune.pos_x, Neptune.pos_y)[1]], [0])
    Pluto_data._offsets3d = ([log_scale(Pluto.pos_x, Pluto.pos_y)[0]], [log_scale(Pluto.pos_x, Pluto.pos_y)[1]], [0])
    Ceres_data._offsets3d = ([log_scale(Ceres.pos_x, Ceres.pos_y)[0]], [log_scale(Ceres.pos_x, Ceres.pos_y)[1]], [0])  

    return Earth_data, Mars_data, Venus_data, Jupiter_data, Mercury_data, Saturn_data, Uranus_data, Neptune_data, Pluto_data#, Earth_moon_data

#==================================================================================
# run animation
# ====================================================================================
anim = FuncAnimation(fig, update, frames=365, interval= 20 , blit=False, repeat = True)


plt.show()