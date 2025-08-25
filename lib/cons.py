"""This module contains a Scheme-styled `cons` cell implementation as an
introduction to the object-oriented (OO) paradigm.

We leveraged first-class functions and closures to encapsulate the state,
demonstrating a common OO programming pattern, the getter-setting pattern,
using functional features in Python.
"""


def cons(car, cdr):
    """`cons` is a pair of objects containing two fields, `car` and `y`.

    The function `cons` can be viewed as a constructor that creates a class
    instance with the following interface:
    - `car`: returns the first element of the pair
    - `cdr`: returns the second element of the pair
    - `pair?`: checks if the object is a pair
    - `set-car!`: updates the first element of the pair
    - `set-cdr!`: updates the second element of the pair

    ...

    Detail
    ------
    On calling the function `cons`, it constructs a `cell` instance, which is
    a closure with the value of `car` and `y` captured in its environment, and
    instantiates the `cell` object with subsequent class methods for the object.


    The class method is implemented in the way of message passing, where the
    first argument specifies the method name to be invoked, and the subsequent
    arguments are passed as parameters to the method.
    """

    def change_car(new_car):
        nonlocal car
        car = new_car

    def change_cdr(new_cdr):
        nonlocal cdr
        cdr = new_cdr

    def cell(msg, *args):
        match msg:
            case "car":
                return car
            case "cdr":
                return cdr
            case "pair?":
                return True
            case "set-car!":
                if not args:
                    raise TypeError("`set-car!` expects 1 argument")
                change_car(args[0])
                return None
            case "set-cdr!":
                if not args:
                    raise TypeError("`set-cdr!` expects 1 argument")
                change_cdr(args[0])
                return None
            case _:
                raise ValueError("Unknown message: " + repr(msg))

    return cell


def car(self):
    return self("car")


def cdr(self):
    return self("cdr")


def is_pair(self):
    return self("pair?")


def set_car(self, new_car):
    return self("set-car!", new_car)


def set_cdr(self, new_cdr):
    return self("set-cdr!", new_cdr)
