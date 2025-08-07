import math

class Pen:
    def __init__(self, x: float = 100.0, y: float = 100.0, angle: float = 0.0):
        self.x = x
        self.y = y
        self.angle = angle
        self.path = [(x, y)]
    
    def forward(self, distance: float = 20.0):
        rad = math.radians(self.angle)
        self.x = self.x + distance * math.cos(rad)
        self.y = self.y + distance * math.sin(rad)
        print(f"→ Forward to ({self.x:.1f}, {self.y:.1f})")
        self.path.append((self.x, self.y))
        
    def turn_left(self, degrees: float = 90.0):
        self.angle = (self.angle + degrees) % 360
        print(f"→ Turn left to {self.angle:.0f}°")
        
    def turn_right(self, degrees: float = 90.0):
        self.angle = (self.angle - degrees) % 360
        print(f"→ Turn right to {self.angle:.0f}°")
        
    def reset(self):
        self.__init__()


class DrawingApp:
    def __init__(self, distance: float = 20.0, angle: float = 90.0):
        self.pen = Pen()
        self.distance = distance
        self.angle = angle
        self.patterns = {
            "square": "F-F-F-F",
            "zigzag": "F-F+F-F+F",
            "triangle": "F-F-F",
            "star": "F+F+F+F+F"
        }
        
    def execute(self, pattern: str):
        for cmd in pattern:
            if cmd == 'F':
                self.pen.forward(self.distance)
            elif cmd == '+':
                self.pen.turn_right(self.angle)
            elif cmd == '-':
                self.pen.turn_left(self.angle)
            else:
                print(f"Unknown command '{cmd}' ignored.")
            
    def run(self):
        print("\n**********************  Pen Drawing System  **********************\n")
        print("Draw predefined patterns or enter your own command string.")
        print("\nAvailable commands:")
        print("F -> Forward\n+ -> Turn Right\n- -> Turn Left")
        print("\nType 'quit' to exit the application.\n")
        print("Predefined patterns:", ', '.join(self.patterns.keys()))
        
        while True:
            try:
                user_input = input("\nEnter pattern name or command string: ").strip()
                if user_input.lower() == 'quit':
                    print("\nExiting. Goodbye!")
                    break
                
                self.pen.reset()
                
                pattern = self.patterns.get(user_input.lower(), user_input)
                if pattern not in self.pchatterns.values():
                    print(f"\nDrawing custom pattern: {user_input}")
                else:
                    print(f"\nDrawing a {user_input}")
                
                print(f"Move to: ({self.pen.x:.1f}, {self.pen.y:.1f})")
                self.execute(pattern)
                print(f"\nFinal position: ({self.pen.x:.1f}, {self.pen.y:.1f}), with angle: {self.pen.angle:.0f}°")
            except ValueError:
                print("Invalid input. Please enter a valid command or pattern name.")

def main():
    app = DrawingApp()
    app.run()


if __name__ == "__main__":
    main()
