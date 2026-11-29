import random

import numpy as np

from simulation import Simulation


class Policy:
    def __init__(self, env):
        """
        A Policy suggests actions based on the current state.
        We do this by tracking the value of each state-action pair.
        """
        self.state_action_table = [
            [0 for _ in range(env.action_space.n)]
            for _ in range(env.observation_space.n)
        ]
        self.action_space = env.action_space

    def get_action(self, state, explore=True, epsilon=0.1):
        """
        Explore randomly or exploit the best value currently available.
        """

        # 10% of the time, take a random action.
        if explore and random.uniform(0, 1) < epsilon:
            return self.action_space.sample()

        # The rest of the time, take the best action you know of in this state.
        return np.argmax(self.state_action_table[state])


def update_policy(policy, experiences, weight=0.1, discount_factor=0.9):
    """
    Updates a given policy with a list of (state, action, reward, next_state) experiences.
    """
    for state, action, reward, next_state in experiences:
        next_max = np.max(policy.state_action_table[next_state])
        value = policy.state_action_table[state][action]
        new_value = (1 - weight) * value + weight * (reward + discount_factor * next_max)
        policy.state_action_table[state][action] = new_value


def train_policy(env, num_episodes=1000, weight=0.1, discount_factor=0.9):
    policy = Policy(env)
    sim = Simulation(env)
    for _ in range(num_episodes):
        experiences = sim.rollout(policy)
        update_policy(policy, experiences, weight, discount_factor)
    return policy


def evaluate_policy(env, policy, num_episodes=10):
    """Evaluate a trained policy through rollouts"""
    simulation = Simulation(env)
    steps = 0
    for _ in range(num_episodes):
        experiences = simulation.rollout(
            policy,
            # render=True,
            # explore=False
        )
        steps += len(experiences)
    print(f'{steps / num_episodes} on average')
    return steps / num_episodes
