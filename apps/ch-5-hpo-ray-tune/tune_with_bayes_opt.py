# This has been updated from the book example to work with modern Ray 2.60


from ray import tune
from ray.tune.search.bayesopt import BayesOptSearch

from environment import Environment
from policy import evaluate_policy, train_policy


search_space = {
    'weight': tune.uniform(0, 1),
    'discount_factor': tune.uniform(0, 1),
    'num_episodes': tune.uniform(1, 20)
}

def tune_objective(config):
    environment = Environment()
    policy = train_policy(
        environment,
        weight=config['weight'],
        discount_factor=config['discount_factor'],
        num_episodes=int(config['num_episodes'])
    )
    score = evaluate_policy(environment, policy)
    return {'score': score}


# Warm start the Bayesian optimization with 4 random steps at the beginning
algo = BayesOptSearch(random_search_steps=4)

# tune.Tuner() is the newer API that replaces legacy tune.run()
tuner = tune.Tuner(
    tune_objective,
    param_space=search_space,
    tune_config=tune.TuneConfig(
        metric='score',
        mode='min',
        search_alg=algo,
        num_samples=20
    )
)

results=tuner.fit()
print(results.get_best_result().config)