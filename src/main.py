from src.optimizer.ilp.strictOptimizer import StrictOptimizer
from src.optimizer.ilp.relaxedOptimizer import RelaxedOptimizer
from src.optimizer.sast.strictHeuristic import StrictSAST
from src.optimizer.sast.relaxedHeuristic import RelaxedSAST
from src.component.architecture.ecc import ECC
from src.component.architecture.relaxed_ecc import RelaxedECC
from data.configs.strict.strict_medium import env as env_strict
from data.configs.strict.strict_medium_symmetric_2 import env as env_strict_symmetric_2
from data.configs.strict.strict_medium_symmetric_4 import env as env_strict_symmetric_4
from data.configs.relaxed.relaxed_medium import env as env_relaxed
from data.configs.relaxed.relaxed_medium_symmetric_2 import env as env_relaxed_symmetric_2
from data.configs.relaxed.relaxed_medium_symmetric_4 import env as env_relaxed_symmetric_4
from src.component.tasks.task_graph import TaskGraph
from src.component.tasks.relaxed_task_graph import RelaxedTaskGraph
from src.optimizer.optimizerStatus import Status as OPT_STATUS
from data.configs.optimizer_config import CONFIG

import pandas as pd
import igraph


def run(run_conf):
    print(f'{run_conf["id"]=}')
    if "SYMMETRIC" in run_conf["id"]:
        if run_conf["level"] == 2 and run_conf["env"] == "RELAXED":
            env = env_relaxed_symmetric_2
        elif run_conf["level"] == 4 and run_conf["env"] == "RELAXED":
            env = env_relaxed_symmetric_4
        elif run_conf["level"] == 2 and run_conf["env"] == "STRICT":
            env = env_strict_symmetric_2
        elif run_conf["level"] == 4 and run_conf["env"] == "STRICT":
            env = env_strict_symmetric_4
        else:
            env = env_strict
    else:
        if run_conf["env"] == "RELAXED":
            env = env_relaxed
        else:
            env = env_strict
    if run_conf["env"] == "RELAXED":
        ecc = RelaxedECC(env)
        task_graph = RelaxedTaskGraph()
    else:
        ecc = ECC(env)
        task_graph = TaskGraph()

    opt_result = {
        "mapping_df": pd.DataFrame(),
        "links_mapping_df": pd.DataFrame(),
        "node_status_df": pd.DataFrame()
    }
    for step in range(len(run_conf["task_graphs"])):
        print(f'{step=}')
        for i in range(len(run_conf["task_graphs"][step])):
            for j in range(run_conf["task_graphs"][step][i]["instances"]):
                tg = igraph.load(run_conf["task_graphs"][step][i]["path"])
                task_graph.add_tasks(tg)

        if run_conf["method"] == "ILP" and run_conf["env"] == "RELAXED":
            optimizer = RelaxedOptimizer(task_graph, ecc, CONFIG["timeout"])
        elif run_conf["method"] == "ILP" and run_conf["env"] == "STRICT":
            optimizer = StrictOptimizer(task_graph, ecc, CONFIG["timeout"])
        elif run_conf["method"] == "SAST" and run_conf["env"] == "RELAXED":
            optimizer = RelaxedSAST(task_graph, ecc)
        else:
            optimizer = StrictSAST(task_graph, ecc)

        deadline = optimizer.set_deadline()
        print(f'{deadline=}')
        optimizer.initialize_variables(opt_result)
        opt_info = optimizer.optimize()

        if "SYMMETRIC" in run_conf["id"]:
            opt_result = optimizer.get_symmetrical_results(opt_info["status"], opt_info["opt_time"], run_conf["level"])
            optimizer.print_results(opt_result, run_conf["output_dir"] + "STEP" + str(step) + "/")
        else:
            opt_result = optimizer.get_results(opt_info["status"], opt_info["opt_time"])
            optimizer.print_results(opt_result, run_conf["output_dir"] + "STEP" + str(step) + "/")

        if opt_info["status"] == OPT_STATUS.INFEASIBLE:
            opt_result = {
                "mapping_df": pd.DataFrame(),
                "links_mapping_df": pd.DataFrame(),
                "node_status_df": pd.DataFrame()
            }


run({
    "id": "SYMMETRIC/STEP1",
    "env": "STRICT",
    "output_dir": "../output/",
    "method": "ILP",
    "task_graphs": [
        [
            {
                "path": "../data/workflows/SDE/hautalatg_1_SDE.graphml",
                "instances": 4
            }
        ]
    ],
    "level": 4
}, )
