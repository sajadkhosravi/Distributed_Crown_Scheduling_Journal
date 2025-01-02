from src.optimizer.optimizer import Optimizer
from src.optimizer.ilp.strictOptimizer import StrictOptimizer
from src.component.architecture.ecc import ECC
from data.configs.strict.strict_medium import env
from src.component.tasks.taskGraph import TaskGraph
import igraph

tg = igraph.load("..\\data\\workflows\\SDE\\hautalatg_2_ewmod.graphml")
resources = env

ecc = ECC(resources)
task_graph = TaskGraph(tg)
optimizer = StrictOptimizer(task_graph, ecc, 15*60)
deadline = optimizer.compute_deadline()
print(deadline)

opt_info = optimizer.optimize()
print(opt_info)
opt_result = optimizer.get_results(opt_info["status"], opt_info["opt_time"])
optimizer.print_results(opt_result, "..\\output")

