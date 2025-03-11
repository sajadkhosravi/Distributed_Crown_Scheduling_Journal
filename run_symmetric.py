from src.main import run
# from data.configs.runners.SDE.SDE1 import run_configs
# from data.configs.runners.SDE.SDE2 import run_configs
# from data.configs.runners.SDE.SDE3 import run_configs
from data.configs.runners.SDE.SDE_SYMMETRIC import run_configs

import time

timestamp = int(time.time())

for run_config in run_configs:
    run_config["output_dir"] = run_config["output_dir"] + str(timestamp) + "/" + run_config["env"] + "_" + run_config[
        "method"] + "/" + run_config["id"] + "/"
    run(run_config)
