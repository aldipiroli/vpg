from vpg.engine.environments.base_environment import BaseEnvironment


class InvertedPendulum(BaseEnvironment):
    def __init__(self, config, logger):
        super().__init__(config, logger)
        self.config = config
        self.logger = logger

    def reset(self):
        state, _ = self.env.reset(seed=self.config.optim.random_seed)
        return state

    def step(self, action):
        next_state, reward, terminated, truncated, info = self.env.step(action)
        done = terminated or truncated
        return next_state, reward, done
