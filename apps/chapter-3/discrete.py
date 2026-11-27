import random


class Discrete:
    def __init__(self, num_actions: int):
        """
        Discrete action space for num_actions.
        Discrete(4) can be used as encoding moving in one of the cardinal directions.
        """
        self.n = num_actions

    def sample(self):
        return random.randint(0, self.n - 1)


# space = Discrete(4)
# print(space.sample())

# Say 0 is down, 1 is left, 2 is up, 3 is right.