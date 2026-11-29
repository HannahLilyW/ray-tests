import random

from environment import Environment
import ray

from policy import evaluate_policy, train_policy


search_space = []

for i in range(10):
    random_choice = {
        'weight': random.uniform(0, 1),
        'discount_factor': random.uniform(0, 1)
    }
    search_space.append(random_choice)


@ray.remote
def objective(config):
    environment = Environment()
    policy = train_policy(
        environment,
        weight=config['weight'],
        discount_factor=config['discount_factor']
    )
    score = evaluate_policy(environment, policy)
    return [score, config]


result_objects = [objective.remote(choice) for choice in search_space]
results = ray.get(result_objects)

# The lowest score is best in this case.
results.sort(key=lambda x: x[0])
print(results[-1])