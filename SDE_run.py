from data.configs.optimizer_config import CONFIG
from data.test_cases.SDE.same_arch.STRICT.test_case_static_dynamic import config as same_arch_strict_static_dynamic
from data.test_cases.SDE.same_arch.STRICT.test_case_symmetric import config as same_arch_strict_symmetric
from data.test_cases.SDE.same_arch.RELAXED.test_case_static_dynamic import config as same_arch_relaxed_static_dynamic
from data.test_cases.SDE.same_arch.RELAXED.test_case_symmetric import config as same_arch_relaxed_symmetric
from data.test_cases.SDE.add_edge.STRICT.test_case_static_dynamic import config as add_edge_strict_static_dynamic
from data.test_cases.SDE.add_edge.STRICT.test_case_symmetric import config as add_edge_strict_symmetric
from data.test_cases.SDE.add_edge.RELAXED.test_case_static_dynamic import config as add_edge_relaxed_static_dynamic
from data.test_cases.SDE.add_edge.RELAXED.test_case_symmetric import config as add_edge_relaxed_symmetric

import time
import sys

from src.runner import Runner

if __name__ == "__main__":
    if len(sys.argv) < 6:
        print("Please specify system architecture (SAME|ADD_EDGE), env (STRICT|RELAXED), deadline (LOOSE|MODERATE|TIGHT), deadline type (CONST|DYNAMIC), and method (ILP|SAST)!")
        sys.exit(1)

    sys_arch = sys.argv[1]
    env = sys.argv[2]
    deadline = sys.argv[3]
    deadline_type = sys.argv[4]
    method = sys.argv[5]


    configs = {
        "SAME": {
            "STRICT": {
                "STATIC_DYNAMIC": same_arch_strict_static_dynamic,
                "SYMMETRIC": same_arch_strict_symmetric
            },
            "RELAXED": {
                "STATIC_DYNAMIC": same_arch_relaxed_static_dynamic,
                "SYMMETRIC": same_arch_relaxed_symmetric
            }
        },
        "ADD_EDGE": {
            "STRICT": {
                "STATIC_DYNAMIC": add_edge_strict_static_dynamic,
                "SYMMETRIC": add_edge_strict_symmetric
            },
            "RELAXED": {
                "STATIC_DYNAMIC": add_edge_relaxed_static_dynamic,
                "SYMMETRIC": add_edge_relaxed_symmetric
            }
        }
    }

    timestamp = int(time.time())

    method_types = ["STATIC_DYNAMIC", "SYMMETRIC"]


    for method_type in method_types:

        config = configs[sys_arch][env][method_type]
        config.deadline = deadline
        config.deadline_type = deadline_type
        config.method = method

        for run_config in config.run_configs:
            run_config["output_dir"] = run_config["output_dir"].format(TIME=str(timestamp),
                                                                       DEADLINE_TYPE=run_config["deadline_type"],
                                                                       DEADLINE=run_config["deadline"],
                                                                       ENV=run_config["env"],
                                                                       METHOD=run_config["method"],
                                                                       METHOD_TYPE=run_config["method_type"])
            runner = Runner(CONFIG, run_config["env"], run_config["deadline"], run_config["deadline_type"])
            runner.initialize_sys_arch(run_config["sys_arch"])
            runner.run(run_config)

