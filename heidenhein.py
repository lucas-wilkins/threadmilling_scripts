class TMCState:
    """ State of the machine """
    def __init__(self, x: float, y: float, z: float, f: float,
                 cx: float = 0.0, cy: float = 0.0,
                 display_points_per_rev = 100):
        self.x = x
        self.y = y
        self.z = z

        self.f = f

        self.cx = cx
        self.cy = cy

        self.color = 'k'
        self.display_points_per_rev = display_points_per_rev

        self.history = [(x,y,z,f,self.color)]

    def push_state_to_history(self):
        self.history.append((self.x, self.y, self.z, self.f, self.color))

class Block:
    """ Heidenhein Conversational Code "Block" """

    def apply(self, machine: TMCState):
        pass

    def text(self):
        pass

class L(Block):
    """ Line Move """
    def __init__(self,
                 x: float | None = None,
                 y: float | None = None,
                 z: float | None = None,
                 f: float | None = None,
                 color: str | tuple[float, float, float] | None = None):
        self.x = x
        self.y = y
        self.z = z
        self.f = f
        self.color = color

    def apply(self, machine: TMCState):
        machine.x = machine.x if self.x is None else self.x
        machine.y = machine.y if self.y is None else self.y
        machine.z = machine.z if self.z is None else self.z
        machine.f = machine.f if self.f is None else self.f

        machine.color = machine.color if self.color is None else self.color

        machine.push_state_to_history()

    def text(self):
        s = "L "
        if self.x is not None:
            s += f"X{hhformat(self.x)} "
        if self.y is not None:
            s += f"Y{hhformat(self.y)} "
        if self.z is not None:
            s += f"Z{hhformat(self.z)} "
        if self.f is not None:
            s += f"F{hhformat(self.f)} "

        return s

class CC(Block):
    """ Set circle centre"""

    def __init__(self,
                 x: float | None = None,
                 y: float | None = None):
        self.x = x
        self.y = y

    def apply(self, machine: TMCState):
        machine.cx = self.x
        machine.cy = self.y

class CR(Block):
    pass

class CT(Block):
    pass

class C(Block):
    pass