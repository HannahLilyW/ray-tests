# Convert naive implementation with Ray Core to Tune

from ray import tune

from environment import Environment
from policy import evaluate_policy, train_policy


search_space = {
    'weight': tune.uniform(0, 1),
    'discount_factor': tune.uniform(0, 1),
    'num_episodes': tune.choice([i for i in range(1, 10)])
}

def tune_objective(config):
    environment = Environment()
    policy = train_policy(
        environment,
        weight=config['weight'],
        discount_factor=config['discount_factor'],
        num_episodes=config['num_episodes']
    )
    score = evaluate_policy(environment, policy)
    return {'score': score}


analysis = tune.run(tune_objective, config=search_space, num_samples=10)
print(analysis.get_best_config(metric='score', mode='min'))
