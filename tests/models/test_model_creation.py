from unittest.mock import MagicMock

from hydra.utils import get_class

from vpg.utils.misc import load_config


def test_model_loading():
    cfg = load_config(config_file="vpg/configs/vpg.yaml")
    get_class(cfg.model._target_)(cfg.model, MagicMock())
