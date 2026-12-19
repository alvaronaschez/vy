"""
MVC or TEA?
"""
from contextlib import AbstractContextManager

class Model:
    __slots__ = ("quit",)
    def __init__(self):
        self.quit = False

class Terminal(AbstractContextManager):
    def __init__(self):
        pass
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        pass

class Message:
    pass

class View:
    pass

def render(view: View, terminal: Terminal) -> None:
    pass

def view(model: Model):
    return View()

def read_message(terminal: Terminal) -> Message:
    return Message()

def update(model: Model, msg: Message):
    return Model()


def main():
    print("Hi there!")

    model = Model()
    while model.quit:
        with Terminal() as terminal:
            v = view(model)
            render(v, terminal)
            msg = read_message(terminal)
            model = update(model, msg)
        model.quit = True # avoid an infinit loop, remove later

    print("bye!")


if __name__ == "__main__":
    main()

