from src.main import run
from data.configs.runners.SDE.static_dynamic import run_configs as reg_conf
from data.configs.runners.SDE.symmetric import run_configs as sym_conf

import time
import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(
            "Please specify method (REGULAR, SYMMETRIC, BOTH)!")
        sys.exit(1)

    method = sys.argv[1]
    timestamp = int(time.time())

    if method == "SYMMETRIC":
        run_configs = sym_conf
    elif method == "REGULAR":
        run_configs = reg_conf
    else:
        run_configs = reg_conf + sym_conf

    for run_config in run_configs:
        run_config["output_dir"] = run_config["output_dir"] + str(timestamp) + "/" + run_config["env_size"] + "/" + \
                                   run_config["deadline"] + "/" + run_config["env"] + "_" + run_config["method"] + "/" + \
                                   run_config["id"] + "/"
        run(run_config)
