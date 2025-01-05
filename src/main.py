from src.optimizer.ilp.strictOptimizer import StrictOptimizer
from src.optimizer.ilp.relaxedOptimizer import RelaxedOptimizer
from src.component.architecture.ecc import ECC
from src.component.architecture.relaxed_ecc import RelaxedECC
from data.configs.strict.strict_medium import env as env_strict
from data.configs.relaxed.relaxed_medium import env as env_relaxed
from src.component.tasks.task_graph import TaskGraph
from src.component.tasks.relaxed_task_graph import RelaxedTaskGraph
import igraph

tg = igraph.load("..\\data\\workflows\\SDE\\hautalatg_4_ewmod.graphml")
resources = env_strict

ecc = ECC(resources)
task_graph = TaskGraph(tg)
optimizer = StrictOptimizer(task_graph, ecc, 15*60)
deadline = optimizer.compute_deadline()
print(deadline)

opt_info = optimizer.optimize()
print(opt_info)
opt_result = optimizer.get_results(opt_info["status"], opt_info["opt_time"])
optimizer.print_results(opt_result, "..\\output\\strict")



tg = igraph.load("..\\data\\workflows\\SDE\\hautalatg_4_ewmod.graphml")
resources = env_relaxed

relaxed_ecc = RelaxedECC(resources)
task_graph = RelaxedTaskGraph(tg)
relaxed_optimizer = RelaxedOptimizer(task_graph, relaxed_ecc, 15*60)
deadline = relaxed_optimizer.compute_deadline()
print(deadline)

opt_info = relaxed_optimizer.optimize()
print(opt_info)
opt_result = relaxed_optimizer.get_results(opt_info["status"], opt_info["opt_time"])
optimizer.print_results(opt_result, "..\\output\\relaxed")
