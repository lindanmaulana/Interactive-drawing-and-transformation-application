import matplotlib.pyplot as plt

class Canvas:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(7, 7))
        self.shapes = []
        self._setup_axis()

    def _setup_axis(self):
        self.ax.set_title("Interactive Drawing and Transformation Application", pad=15)
        
        self.ax.set_xlim(-10, 10)
        self.ax.set_ylim(-10, 10)
        
        self.ax.grid(True, which='both', linestyle='-', color='gray', alpha=0.5)
        
        self.ax.axhline(y=0, color='black', linewidth=1)
        self.ax.axvline(x=0, color='black', linewidth=1)
        
        self.ax.set_xlabel("X-axis")
        self.ax.set_ylabel("Y-axis")
        
        ticks = [-10.0, -7.5, -5.0, -2.5, 0.0, 2.5, 5.0, 7.5, 10.0]
        self.ax.set_xticks(ticks)
        self.ax.set_yticks(ticks)
        
        self.ax.set_aspect('equal')

    def add(self, shape):
        self.shapes.append(shape)
        self.render()

    def clear(self):
        self.shapes.clear()
        self.render()

    def render(self):
        self.ax.cla()
        self._setup_axis()
        for s in self.shapes:
            s.draw(self.ax)
        plt.draw()