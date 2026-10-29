class Player:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def get_move(self, game):
        raise NotImplementedError

    def __str__(self):
        return self.__name
