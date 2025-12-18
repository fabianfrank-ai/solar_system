import numpy as np
from colorama import Fore
class Suns:
    def __init__(self, weight, pos_x, pos_y, Jupiter, Saturn):
        self.weight = weight
        # position in meters
        self.pos_x = pos_x * 1e11
        self.pos_y = pos_y * 1e11
        self.G = 6.674e-11

        self.jupiter = Jupiter
        self.saturn = Saturn

        # take Jupiter and Saturn, as they have the biggest impact on the sun 
    def jupiter_impact(self):
        # calculate distance to jupiter in meters
        delta_x = self.pos_x - self.jupiter.pos_x
        delta_y = self.pos_y - self.jupiter.pos_y
        self.distance_to_jupiter = np.sqrt(delta_x ** 2 + delta_y ** 2)

        # calculate acceleration components due to jupiter
        self.acceleration_x_jupiter = - self.G * self.jupiter.weight * delta_x / (self.distance_to_jupiter ** 3)
        self.acceleration_y_jupiter = - self.G * self.jupiter.weight * delta_y / (self.distance_to_jupiter ** 3)
        
    def saturn_impact(self):
        # calculate distance to saturn in meters
        delta_x = self.pos_x - self.saturn.pos_x
        delta_y = self.pos_y - self.saturn.pos_y
        self.distance_to_saturn = np.sqrt(delta_x ** 2 + delta_y ** 2)

        # calculate acceleration components due to saturn
        self.acceleration_x_saturn = - self.G * self.saturn.weight * delta_x / (self.distance_to_saturn ** 3)
        self.acceleration_y_saturn = - self.G * self.saturn.weight * delta_y / (self.distance_to_saturn ** 3)

    def calculate_speed(self):
        speed_x = 0
        speed_y = 0
        # include jupiter impact if applicable
        if self.jupiter is not None:
            self.jupiter_impact()
            speed_x += self.acceleration_x_jupiter
            speed_y += self.acceleration_y_jupiter
        if self.saturn is not None:
            self.saturn_impact()
            speed_x += self.acceleration_x_saturn
            speed_y += self.acceleration_y_saturn
        return speed_x, speed_y
    
    def move(self, steps):
        for _ in range(steps):
            speed_x, speed_y = self.calculate_speed()
            self.pos_x += speed_x * 24 * 3600  
            self.pos_y += speed_y * 24 * 3600
           

class Planet:
    def __init__(self, weight, pos_x, pos_y, Jupiter, Sun):
        self.weight = weight
        # position in meters
        self.pos_x = pos_x * 1e11
        self.pos_y = pos_y * 1e11
        self.speed_x = 0
        self.speed_y = 0
        self.jupiter = Jupiter
        # take the sun as center of the system
        self.weight_sun = Sun.weight
        self.pos_x_sun = Sun.pos_x
        self.pos_y_sun = Sun.pos_y
        self.initialisation = True
        # gravitational forces 
        self.G = 6.674e-11
        self.dt = 24 * 3600  # time step in seconds (1 day) 
        
    def calculate_speed(self):
        # calculate distance to sun in meters
        self.distance_to_sun = np.sqrt((self.pos_x - self.pos_x_sun) ** 2 + (self.pos_y - self.pos_y_sun) ** 2)

        # calculate acceleration components
        self.acceleration_x_sun = - self.G * self.weight_sun * self.pos_x / (self.distance_to_sun ** 3) 
        self.acceleration_y_sun = - self.G * self.weight_sun * self.pos_y / (self.distance_to_sun ** 3)
        # include jupiter impact if applicable
        self.jupiter_impact() 
        
        # only calculate initial orbital speed once at the beginning
        if self.distance_to_sun != 0 and self.initialisation:
            self.speed_y = np.sqrt((self.G * self.weight_sun) / self.distance_to_sun)
            self.speed_x = 0
            self.initialisation = False
        
        # Update speed based on acceleration
        self.speed_x += self.acceleration_x * self.dt
        self.speed_y += self.acceleration_y * self.dt
    
    def jupiter_impact(self):
        # specific function to simulate jupiter impact on other planets
        
        if self.jupiter is not None:
            # calculate distance to jupiter in meters
            delta_x = self.pos_x - self.jupiter.pos_x
            delta_y = self.pos_y - self.jupiter.pos_y
            self.distance_to_jupiter = np.sqrt(delta_x ** 2 + delta_y ** 2)
            
            # calculate acceleration components due to jupiter
            self.acceleration_x_jupiter = - self.G * self.jupiter.weight * delta_x / (self.distance_to_jupiter ** 3)
            self.acceleration_y_jupiter = - self.G * self.jupiter.weight * delta_y / (self.distance_to_jupiter ** 3)
            
            # add jupiter's acceleration to sun's acceleration
            self.acceleration_x = self.acceleration_x_sun + self.acceleration_x_jupiter
            self.acceleration_y = self.acceleration_y_sun + self.acceleration_y_jupiter
        else:
            # if it is jupiter itself, no impact from jupiter
            self.acceleration_x = self.acceleration_x_sun
            self.acceleration_y = self.acceleration_y_sun
    
    def move(self, steps):
        for _ in range(steps):
            self.calculate_speed()
            self.pos_x += self.speed_x * self.dt
            self.pos_y += self.speed_y * self.dt

    def vectors(self):
        tangent_vector = np.array([-self.speed_y, self.speed_x])
        sun_vector = np.array([self.pos_x - self.pos_x_sun, self.pos_y - self.pos_y_sun])
        return tangent_vector, sun_vector


# TODO: implement moons class, work on it and make it work
class Moons: 
    def __init__(self, weight, pos_x, pos_y, planet):
        self.weight = weight
        # position in meters
        self.pos_x = pos_x * 1e11
        self.pos_y = pos_y * 1e11
        self.speed_x = 0
        self.speed_y = 0
        self.planet = planet
        self.initialisation = True
        # gravitational forces 
        self.G = 6.674e-11
        self.dt = 3600 * 24  # time step in seconds (1 day)

    def calculate_speed(self):
        # calculate distance to planet in meters
        print (Fore.WHITE + "Moon Position", self.pos_x, self.pos_y)
        print (Fore.GREEN + "Planet Position", self.planet.pos_x, self.planet.pos_y)
        delta_x = self.pos_x - self.planet.pos_x
        delta_y = self.pos_y - self.planet.pos_y
        self.distance_to_planet = np.sqrt(delta_x ** 2 + delta_y ** 2)
        print (Fore.RED + "Distance",self.distance_to_planet)
        # calculate acceleration components
        self.acceleration_x = - self.G * self.planet.weight * delta_x / (self.distance_to_planet ** 3)
        self.acceleration_y = - self.G * self.planet.weight * delta_y / (self.distance_to_planet ** 3)
        # only calculate initial orbital speed once at the beginning
        if self.distance_to_planet != 0 and self.initialisation:
            v = np.sqrt(self.G * self.planet.weight / self.distance_to_planet)
            angle = np.arctan2(delta_y, delta_x)
            self.speed_x = -v * np.sin(angle)
            self.speed_y = v * np.cos(angle)
            self.initialisation = False
        # Update speed based on acceleration
        self.speed_x += self.acceleration_x * self.dt
        self.speed_y += self.acceleration_y * self.dt
        print(Fore.CYAN + "Moon Speed", self.speed_x, self.speed_y)

    def move(self, steps):
        for _ in range(steps):
            self.calculate_speed()
            self.pos_x += self.speed_x * self.dt
            self.pos_y += self.speed_y * self.dt