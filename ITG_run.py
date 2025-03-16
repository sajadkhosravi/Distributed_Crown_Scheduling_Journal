from src.main import run
from data.configs.runners.IndependentTaskGraphs.static_dynamic import run_configs as reg_conf
from data.configs.runners.IndependentTaskGraphs.symmetric import run_configs as sym_conf

import time
import sys

timestamp = int(time.time())

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(
            "Please specify method (REGULAR, or SYMMETRIC) and number of test cases!")
        sys.exit(1)

    method = sys.argv[1]
    number_of_test_cases = int(sys.argv[2])

    ids = range(number_of_test_cases)

    if method == "SYMMETRIC":
        run_configs = sym_conf
    else:
        run_configs = reg_conf

    for run_config in run_configs:
        output_dir = run_config["output_dir"]
        for idx in ids:
            run_config["output_dir"] = output_dir + str(timestamp) + "/IndependentTaskGraphs/" + run_config["env"] + "_" + \
                                       run_config["method"] + "/tg_" + str(idx) + "/" + run_config["id"] + "/"
            for step in range(len(run_config["task_graphs"])):
                for tg_idx in range(len(run_config["task_graphs"][step])):
                    run_config["task_graphs"][step][tg_idx]["path"] = run_config["task_graphs"][step][tg_idx][
                        "path"].format(ID=idx)

            run(run_config)


