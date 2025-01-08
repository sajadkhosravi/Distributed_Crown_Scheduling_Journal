from src.optimizer.ilp.strictOptimizer import StrictOptimizer
from src.optimizer.ilp.relaxedOptimizer import RelaxedOptimizer
from src.component.architecture.ecc import ECC
from src.component.architecture.relaxed_ecc import RelaxedECC
from data.configs.strict.strict_medium import env as env_strict
from data.configs.relaxed.relaxed_medium import env as env_relaxed
from src.component.tasks.task_graph import TaskGraph
from src.component.tasks.relaxed_task_graph import RelaxedTaskGraph
from src.component.architecture.node import Node

import time
import pandas as pd
import igraph


STEPS_TASK_GRAPH_INSTANCES = [2, 2]

SDE_task_graph = igraph.load("..\\data\\workflows\\SDE\\hautalatg_1_SDE.graphml")
resources = env_strict

ecc = ECC(resources)
task_graph = TaskGraph()


output_dir = "..\\output\\strict\\SDE\\" + str(int(time.time())) + "\\"
for step in range(len(STEPS_TASK_GRAPH_INSTANCES)):
    print("Step: ", step)
    for i in range(STEPS_TASK_GRAPH_INSTANCES[step]):
        task_graph.add_tasks(SDE_task_graph)

    optimizer = StrictOptimizer(task_graph, ecc, 15*60)
    deadline = optimizer.compute_deadline()
    print(deadline)

    optimizer.initialize_variables()
    opt_info = optimizer.optimize()
    print(opt_info)
    opt_result = optimizer.get_results(opt_info["status"], opt_info["opt_time"])
    optimizer.print_results(opt_result, output_dir + "step" + str(step) + "\\")

# first_device_idx = len(ecc.get_node_ids_by_layer("DEVICE"))
# edge_nodes = ecc.get_node_ids_by_layer("EDGE")

# new_node0 = Node(name="new_device0", spec=resources["computation_resources"]["DEVICE"])
# new_node1 = Node(name="new_device1", spec=resources["computation_resources"]["DEVICE"])
# new_node2 = Node(name="new_device2", spec=resources["computation_resources"]["DEVICE"])
# new_node3 = Node(name="new_device3", spec=resources["computation_resources"]["DEVICE"])
# new_node4 = Node(name="new_device4", spec=resources["computation_resources"]["DEVICE"])
# new_node5 = Node(name="new_device5", spec=resources["computation_resources"]["DEVICE"])
#
# ecc.add_node("DEVICE", new_node0)
# ecc.add_node("DEVICE", new_node1)
# ecc.add_node("DEVICE", new_node2)
# ecc.add_link(new_node0.id, edge_nodes[0])
# ecc.add_link(new_node1.id, edge_nodes[0])
# ecc.add_link(new_node2.id, edge_nodes[0])
# ecc.add_link(new_node0.id, edge_nodes[1])
# ecc.add_link(new_node1.id, edge_nodes[1])
# ecc.add_link(new_node2.id, edge_nodes[1])
#
#
# ecc.add_node("DEVICE", new_node3)
# ecc.add_node("DEVICE", new_node4)
# ecc.add_node("DEVICE", new_node5)
#
# ecc.add_link(new_node3.id, edge_nodes[2])
# ecc.add_link(new_node4.id, edge_nodes[2])
# ecc.add_link(new_node5.id, edge_nodes[2])
# ecc.add_link(new_node3.id, edge_nodes[3])
# ecc.add_link(new_node4.id, edge_nodes[3])
# ecc.add_link(new_node5.id, edge_nodes[3])

# task_graph.add_tasks(tg2)
# deadline = optimizer.compute_deadline()
# print(deadline)
# optimizer.initialize_variables(opt_result["mapping_df"], opt_result["links_mapping_df"], opt_result["node_status_df"])
# opt_info = optimizer.optimize()
# print(opt_info)
# opt_result = optimizer.get_results(opt_info["status"], opt_info["opt_time"])
# optimizer.print_results(opt_result, "..\\output\\strict\\SDE2\\dynamic\\" + str(time.time()) + "\\")




# tg = igraph.load("..\\data\\workflows\\SDE\\hautalatg_2_SDE.graphml")
# resources = env_relaxed
#
# relaxed_ecc = RelaxedECC(resources)
# task_graph = RelaxedTaskGraph(tg)
# relaxed_optimizer = RelaxedOptimizer(task_graph, relaxed_ecc, 15*60)
# deadline = relaxed_optimizer.compute_deadline()
# print(deadline)
#
# opt_info = relaxed_optimizer.optimize()
# print(opt_info)
# opt_result = relaxed_optimizer.get_results(opt_info["status"], opt_info["opt_time"])
# optimizer.print_results(opt_result, "..\\output\\relaxed")
