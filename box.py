

class Box:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    @property
    def left(self):
        return self.x

    @property
    def right(self):
        return self.x + self.width

    @property
    def top(self):
        return self.y

    @property
    def bottom(self):
        return self.y + self.height

    def contains(self, px, py):
        return (self.left <= px <= self.right and
                self.top <= py <= self.bottom)

    def intersects(self, other):
        return not (
            self.right < other.left or
            self.left > other.right or
            self.bottom < other.top or
            self.top > other.bottom
        )

    def move(self, dx, dy):
        self.x += dx
        self.y += dy


