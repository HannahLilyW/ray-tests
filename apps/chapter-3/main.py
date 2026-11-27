import ray

from environment import Environment
from policy import Policy, evaluate_policy, update_policy
from simulation import Simulation


ray.init()


@ray.remote
class SimulationActor(Simulation):
    """Ray actor for a Simulation"""
    def __init__(self):
        env = Environment()
        super().__init__(env)


def train_policy_parallel(env, num_episodes=4, num_simulations=4):
    policy = Policy(env)
    simulations = [SimulationActor.remote() for _ in range(num_simulations)]
    policy_ref = ray.put(policy)
    for _ in range(num_episodes):
        experiences = [
            sim.rollout.remote(policy_ref)  # type: ignore
            for sim in simulations
        ]

        while len(experiences) > 0:
            finished, experiences = ray.wait(experiences)
            for xp in ray.get(finished):
                update_policy(policy, xp)
    return policy


environment = Environment()
parallel_policy = train_policy_parallel(environment)
evaluate_policy(environment, parallel_policy)
