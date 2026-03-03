# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 07:22:56 2026
@author: EDGE
"""

from abc import ABC, abstractmethod
import math


# ==================================================
# Task 1 & 7: Point Class
# ==================================================
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"({self.x}, {self.y})"


# ==================================================
# Task 2: Abstract Shape Class
# ==================================================
class Shape(ABC):
    def __init__(self, leftTop):
        self.leftTop = leftTop
        # self.points = []
        
    @abstractmethod
    def calculatePoints(self):
        pass

    @abstractmethod
    def calculateArea(self):
        pass
    
    @abstractmethod
    def calculatePerimeter(self):
        pass
    
    @abstractmethod
    def move(self, newLeftTop):
        pass


# ==================================================
# Task 3,4,5: Rectangle Class
# ==================================================
class Rectangle(Shape):
    def __init__(self, leftTop, height, width):
        super().__init__(leftTop)
        self.height = height
        self.width = width
        self.calculatePoints()

    def calculatePoints(self):
        x = self.leftTop.x
        y = self.leftTop.y

        self.points = [
            Point(x, y),
            Point(x + self.width, y),
            Point(x + self.width, y + self.height),
            Point(x, y + self.height)
        ]

    # Task 4
    def calculateArea(self):
        return self.height * self.width
    
    def calculatePerimeter(self):
        return 2 * (self.height + self.width)
    
    # Task 5
    def move(self, newLeftTop):
        self.leftTop = newLeftTop
        self.calculatePoints()
    
    def __str__(self):
        pts = ", ".join(str(p) for p in self.points)
        return (f"--Rectangle --\n"
                f"Height: {self.height}\n"
                f"Width: {self.width}\n"
                f"Left Top Point: {self.leftTop}\n"
                f"Area: {self.calculateArea():.2f}\n"
                f"Perimeter: {self.calculatePerimeter():.2f}\n"
                f"Points: {pts}")


# ==================================================
# Task 6: Circle Class
# ==================================================
class Circle(Shape):
    def __init__(self, leftTop, radius):
        super().__init__(leftTop)
        self.radius = radius
        self.calculatePoints()

    def calculatePoints(self):
        x = self.leftTop.x
        y = self.leftTop.y

        self.points = [
            Point(x, y),
            Point(x + 2*self.radius, y + 2*self.radius)
        ]

    def calculateArea(self):
        return math.pi * self.radius**2
    
    def calculatePerimeter(self):
        return 2 * math.pi * self.radius
    
    def move(self, newLeftTop):
        self.leftTop = newLeftTop
        self.calculatePoints()
    
    def __str__(self):
        pts = ", ".join(str(p) for p in self.points)
        return (f"--Circle --\n"
                f"Radius: {self.radius}\n"
                f"Left Top Point: {self.leftTop}\n"
                f"Area: {self.calculateArea():.2f}\n"
                f"Perimeter: {self.calculatePerimeter():.2f}\n"
                f"Points: {pts}")


# ==================================================
# Console Interface (Task 8)
# ==================================================
if __name__ == "__main__":
    
    s1 = Point(3,4)
    print(s1)
    

    # Testing Point (Task 1 & 7)
    # x = 0
    # y = 4
    # p = Point(x, y)
    # print(p)
    # ss= Shape(p)

    while True:
        cmd = input("Type of Shape (q for exit): ").lower()

        if cmd == "q":
            break

        elif cmd == "r":
            x, y, h, w = map(int, input(
                "Coordinate(leftTop), height and width: ").split())
            
            PP=Point(x, y)
            print(PP)
            rect = Rectangle(PP, h, w)
            print(rect)

            nx, ny = map(int, input(
                "Move object to the new coordinate(leftTop): ").split())

            rect.move(Point(nx, ny))
            print(rect)

        elif cmd == "c":
            x, y, r = map(int, input(
                "Coordinates(leftTop) and radius: ").split())

            circle = Circle(Point(x, y), r)
            print(circle)

            nx, ny = map(int, input(
                "Move object to the new coordinate(leftTop): ").split())

            circle.move(Point(nx, ny))
            print(circle)