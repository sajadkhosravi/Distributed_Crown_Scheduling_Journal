from src.main import run
from data.configs.runners.RandomDAGs.static_dynamic import run_configs

import time
import copy

timestamp = int(time.time())

ids = range(0, 10)
sizes = ["small", "medium", "large"]
sizes_path = ["Small", "Medium", "Large"]



for s in range(len(sizes)):
    run_configs_copy = copy.deepcopy(run_configs)
    for run_config in run_configs_copy:
        output_dir = run_config["output_dir"]
        for idx in ids:
            run_config["output_dir"] = output_dir + str(timestamp) + "/RANDOM_DAG/" + sizes_path[s] + "Graph/" + run_config["env"] + "_" + run_config["method"] + "/tg_" + str(idx) + "/" + run_config["id"] + "/"
            for step in range(len(run_config["task_graphs"])):
                for tg_idx in range(len(run_config["task_graphs"][step])):
                    run_config["task_graphs"][step][tg_idx]["path"] = run_config["task_graphs"][step][tg_idx]["path"].format(SIZE_PATH=sizes_path[s], ID= idx, SIZE=sizes[s])

            run(run_config)
