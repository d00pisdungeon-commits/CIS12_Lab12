import turtle

class Sun:
    def __init__(self, name: str, radius: float, mass: float, temp: float, x: float = 0.0, y: float = 0.0):
        self.__name: str = name
        self.__radius: float = radius
        self.__mass: float = mass
        self.__temp: float = temp
        self.__x: float = x
        self.__y: float = y
        self.__t = turtle.Turtle()
        self.__t.color("yellow")
        self.__t.shape("circle")
        self.__t.penup()
        self.__t.goto(self.__x, self.__y)
        self.__t.pendown()

    def get_mass(self) -> float:
        return self.__mass

    def get_x_pos(self) -> float:
        return self.__x

    def get_y_pos(self) -> float:
        return self.__y

    def __str__(self) -> str:
        return f"Sun(name={self.__name}, radius={self.__radius}, mass={self.__mass}, temp={self.__temp}, pos=({self.__x}, {self.__y}))"