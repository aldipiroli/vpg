import gym_pusht
import gymnasium as gym

from vpg.engine.train.trainer_base import TrainerBase


class TrainPolicy(TrainerBase):
    def __init__(self, cfg, logger):
        super().__init__(cfg, logger)
        self.env = gym.make("gym_pusht/PushT-v0", obs_type="state", render_mode=None)
        self.logger.info(f"Loaded {self.env}, {gym_pusht}")

    def train(self):
        self.logger.info("Started training..")
        start_epoch = self.epoch
        for epoch in range(start_epoch, self.cfg.optim.epochs):
            self.epoch = epoch
            self.train_one_epoch()
            self.evaluate_and_save(epoch)
        self.env.close()
        self.exp_logger.close()

    def evaluate_and_save(self, epoch):
        if epoch % 100 == 0:
            self.evaluate_one_epoch()
            self.save_checkpoint()
            self.model.train()

    def train_one_epoch(self, mode="train"):
        self.model.train()
        # pbar = tqdm(total=self.cfg.optim.steps_per_epoch, desc=mode)
        # state = self.env.reset()
        # for _batch_idx in pbar:
        #     with self.autocast():
        #         self.env.step()
        #         state = state.to(self.device)
        #         actions = actions.to(self.device)
        #         pred = self.model(state)
        #     loss, loss_dict = self.loss_fn(pred, actions)
        #     self.exp_logger.write_dict(loss_dict, self.total_iters_train, prefix=mode)
        #     self.optimize_step(loss)
        #     self.update_pbar(pbar, mode, loss)
        #     self.exp_logger.write_float(self.get_lr(), self.total_iters_train, f"{mode}/lr")
        #     self.total_iters_train += 1
        # self.exp_logger.write_float(self.get_epoch_time(), self.epoch, f"{mode}/epoch_time")
