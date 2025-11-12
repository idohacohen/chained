from typing import Any, Callable


class Chained:
    """create an object that has all the original one's methods
        but they act on the recieved object, not the new one
        and they can be chained"""
    def __init__(self, obj: Any) -> None:
        self.obj = obj
        for attribute_name in dir(obj):
            attribute = getattr(obj, attribute_name)
            if callable(attribute) and attribute_name != '__class__':
                setattr(self, attribute_name, self.chain_method(attribute))

    def chain_method(self, attribute: Callable) -> Callable:
        """set a method that acts on the object and returns self if it returns None"""
        def new_method(*args: Any, **kwargs: Any) -> Any:
            ret = attribute(*args, **kwargs)
            if ret:
                return ret
            return self
        return new_method


def main() -> None:
    x = [1, 2]
    y = {1, 2, 3, 4}
    Chained(x).append(1).append(2)
    Chained(y).remove(1).remove(2)
    print(x, y)


if __name__ == '__main__':
    main()
