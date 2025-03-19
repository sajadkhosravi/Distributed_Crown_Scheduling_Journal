from src.main import run
from data.configs.runners.IndependentTaskGraphs.static_dynamic import run_configs as reg_conf
from data.configs.runners.IndependentTaskGraphs.symmetric import run_configs as sym_conf

import time
import sys

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(
            "Please specify method (REGULAR, SYMMETRIC, BOTH), start_index, and end_index!")
        sys.exit(1)

    method = sys.argv[1]
    start_index = int(sys.argv[2])
    end_index = int(sys.argv[3])

    ids = range(start_index, end_index)
    timestamp = int(time.time())

    if method == "SYMMETRIC":
        run_configs = sym_conf
    elif method == "REGULAR":
        run_configs = reg_conf
    else:
        run_configs = reg_conf + sym_conf

    for run_config in run_configs:
        output_dir = run_config["output_dir"]
        for idx in ids:
            run_config["output_dir"] = output_dir + str(timestamp) + "/" + run_config["env_size"] + "/" + run_config[
                "deadline"] + "/" + run_config["env"] + "_" + run_config["method"] + "/tg_" + str(idx) + "/" + \
                                       run_config["id"] + "/"
            for step in range(len(run_config["task_graphs"])):
                for tg_idx in range(len(run_config["task_graphs"][step])):
                    run_config["task_graphs"][step][tg_idx]["path"] = run_config["task_graphs"][step][tg_idx][
                        "path"].format(ID=idx)

            run(run_config)


