"""A _class_ is defined by a `make-<type>` procedure, which provides
- local state variables (class fields),
- a message handler to implement methods,
- and specifies what superclasses and methods are inherited.

Our type system will be implemented based on a special function called `TYPE`
that specialized for every class implementation.
"""


def make_named_object(name):
    def handler(msg: str, *args):
        def change_name(new_name: str):
            nonlocal name
            name = new_name

        match msg.lower():
            case "type":
                return lambda: "named_object"
            case "name":
                return lambda: name
            case "change-name":
                change_name(args[0])
                return None
    return handler


def name(self):
    return self("name")


def change_name(self, new_name):
    return self("change-name", new_name)


# The code below can be seen as a demonstration of inheritance, where the base
# class is `named_object`, and the derived class is `book`.
def make_book(name, copyright):
    named_object_part = make_named_object(name)

    def handler(msg: str, *args):
        match msg.lower():
            case "type":
                return lambda: "book_" + named_object_part("type")()
            case "year":
                return lambda: copyright
            case _:
                named_object_part(msg, args)
    return handler


book = make_book("sicp", "1996")
print(book("type")())
