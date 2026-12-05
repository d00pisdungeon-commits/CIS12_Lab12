import turtle
from sun import Sun
from planet import Planet
from solar_system import SolarSystem


class Simulation:
    def __init__(self, solar_system: SolarSystem, width: int, height: int, num_periods: int):
        self.__solar_system: SolarSystem = solar_system
        self.__width: int = width
        self.__height: int = height
        self.__num_periods: int = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width = self.__width, height = self.__height)
        self.__screen.bgcolor("black")
        self.__t.clear()

    def run(self):
        self.__solar_system.show_planets()
        for a_move in range(self.__num_periods):
            self.__solar_system.move_planets()
            self.__solar_system.show_planets()
        self.freeze()

    def freeze(self):
        self.__screen.exitonclick()

if __name__ == "__main__":
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, 500, 500, 2000)

    sol = Sun("SOL", 5000, 10000000000000000, 5800, 0, 0)

    solar_system.add_sun(sol)

    earth = Planet("EARTH", 50.0, 100.0, 75, 75, 0, 0.0, 100.0, "green")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, 100.0, 100,120, 0, 10.0, 75.0, "red")
    solar_system.add_planet(mars)

    simulation.run()