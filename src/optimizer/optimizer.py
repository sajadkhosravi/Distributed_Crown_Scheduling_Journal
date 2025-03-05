from src.optimizer.optimizerStatus import Status as OPT_STATUS

import math
import os
import pandas as pd


class Optimizer:

    def __init__(self, task_graph, ecc):
        self.task_graph = task_graph

        self.ecc = ecc

        self.set_U = []
        self.sets_I = []
        self.set_J = []
        self.sets_K = []
        self.sets_M = []
        self.x_vars = {}
        self.y_vars = {}
        self.z_vars = {}

        self.deadline = 0.0

    def initialize_variables(self, x_val_df=pd.DataFrame(), y_val_df=pd.DataFrame(), z_val_df=pd.DataFrame()):
        pass

    # Returns width of group
    def get_group_width(self, group, procs):
        return procs / 2 ** math.floor(math.log(group, 2))

    def get_groups_with_specific_width(self, width, procs):
        if width > procs:
            return [1]
        pwr = math.floor(math.log(procs / width, 2))
        return [i for i in range(2 ** pwr, 2 ** (pwr + 1))]

    def compute_deadline(self):
        # STEP1: Calculate required time for running all tasks on all devices in device layer.
        cores = self.ecc.nodes_spec["DEVICE"]["cores"]
        total_workload = self.task_graph.get_total_workload()
        lower_bound = total_workload / (cores * self.ecc.nodes_spec["DEVICE"]["frequencies"][-1])
        upper_target = total_workload / (cores * self.ecc.nodes_spec["DEVICE"]["frequencies"][0])
        computation_deadline = (lower_bound + upper_target) / 2 / len(self.ecc.get_node_ids_by_layer("DEVICE"))

        # STEP2: Calculate required time for communication all input data between devices and cloud.
        total_data = self.task_graph.get_total_data()
        min_bandwidth = min(self.ecc.bandwidth_device_to_edge, self.ecc.bandwidth_edge_to_cloud)
        max_bandwidth = max(self.ecc.bandwidth_device_to_edge, self.ecc.bandwidth_edge_to_cloud)
        min_communication_duration = total_data / (max_bandwidth / 8)
        max_communication_duration = total_data / (min_bandwidth / 8)
        communication_deadline = (min_communication_duration + max_communication_duration) / 2 / len(
            self.ecc.get_node_ids_by_layer("DEVICE"))

        # STEP3: Consider max between STEP1 and STEP2 as deadline.
        self.deadline = max(computation_deadline, communication_deadline)

        return self.deadline

    def optimize(self):
        return {
            "status": OPT_STATUS.FEASIBLE,
            "time": 0.0
        }

    def check_required_constraint(self):
        for u, v in self.ecc.network_links:
            for r, s in self.edges:
                var0 = self.y_vars[u, v, r, s].X
                var1 = 0
                var2 = 0
                for i in self.sets_I[u]:
                    for k in self.sets_K[u]:
                        var1 += self.x_vars[u, i, r, k].X
                for idash in self.sets_I[v]:
                    for kdash in self.sets_K[v]:
                        var2 += self.x_vars[v, idash, s, kdash].X

                if var0 < var1 + var2 - 1:
                    return False

        return True

    def get_results(self, status, opt_time):
        pass

    def print_results(self, result, output_path):
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        if result["status"] == OPT_STATUS.FEASIBLE:
            for key in result:
                if key.endswith("_df"):
                    result[key].to_csv(os.path.join(output_path, key[:-3] + ".csv"), index=False)