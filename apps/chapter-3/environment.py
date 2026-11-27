import subprocess
import time

from discrete import Discrete

import random


class Environment:
    def __init__(self, *args, **kwargs):
        self.seeker: tuple[int, int] = self.random_position()  # seeker gets initialized in random position
        self.goal: tuple[int, int] = (4,4)  # goal in bottom right of maze
        self.info = {'seeker': self.seeker, 'goal': self.goal}

        # Say 0 is down, 1 is left, 2 is up, 3 is right.
        self.action_space = Discrete(4)  # seeker can move down, left, up, and right

        self.observation_space = Discrete(5*5)  # can be a total of 25 states, one for each position on grid

    ### helper functions

    def random_position(self):
        return (0,0)
        # return (random.randint(0, 4), random.randint(0, 4))

    def reset(self):
        """Reset seeker position and return observations"""
        self.seeker = self.random_position()
        return self.get_observation()

    def get_observation(self):
        """Encode the seeker position as integer"""
        return 5 * self.seeker[0] + self.seeker[1]

    def get_reward(self):
        """Reward finding the goal"""
        reward = 1 if self.seeker == self.goal else 0
        if self.seeker == (4, 0):
            reward = -1
        return reward

    def is_done(self):
        """We're done if we found the goal"""
        return self.seeker == self.goal

    def step(self, action):
        """Take a step in a direction and return all available information"""
        if action == 0:  # Move down
            self.seeker = (min(self.seeker[0] + 1, 4), self.seeker[1])
        elif action == 1:  # Move left
            self.seeker = (self.seeker[0], max(self.seeker[1] - 1, 0))
        elif action == 2:  # Move up
            self.seeker = (max(self.seeker[0] - 1, 0), self.seeker[1])
        elif action == 3:  # Move right
            self.seeker = (self.seeker[0], min(self.seeker[1] + 1, 4))
        else:
            raise ValueError('Invalid action')

        obs = self.get_observation()
        rew = self.get_reward()
        done = self.is_done()
        return obs, rew, done, self.info

    def render(self, *args, **kwargs):
        """Render the environment by printing its representation"""
        # subprocess.run(['clear'])
        grid = [['| ' for _ in range(5)] + ['|\n'] for _ in range(5)]
        grid[self.goal[0]][self.goal[1]] = '|G'
        grid[self.seeker[0]][self.seeker[1]] = '|S'
        print(''.join([''.join(grid_row) for grid_row in grid]))
