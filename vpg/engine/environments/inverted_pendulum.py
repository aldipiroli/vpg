from vpg.engine.environments.base_environment import BaseEnvironment


class InvertedPendulum(BaseEnvironment):
    def __init__(self, config, logger):
        super().__init__(config, logger)
        self.config = config
        self.logger = logger
