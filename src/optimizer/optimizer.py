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

    def get_results(self, status, time):
        pass

    def print_results(self, result, output_path):
        if result["status"] == OPT_STATUS.FEASIBLE:
            for key in result:
                if key.endswith("_df"):
                    result[key].to_csv(os.path.join(output_path, key[:-3] + ".csv"), index=False)
    # def get_results(self, status):
    #     num_nodes = self.ecc.get_num_nodes()
    #     timeout = False
    #     infeasible = False
    #     if status == 9:
    #         timeout = True
    #     if self.opt_model.SolCount >= 1:
    #         if timeout:
    #             is_feasible = self.check_required_constraint()
    #             if not is_feasible:
    #                 return -9
    #         opt_df = pd.DataFrame.from_dict(self.x_vars, orient="index", columns=["variable_object"])
    #         opt_df.index = pd.MultiIndex.from_tuples(opt_df.index, names=["node", "group", "task", "frequency"])
    #         opt_df.reset_index(inplace=True)
    #         opt_df["solution_value"] = opt_df["variable_object"].apply(lambda item: item.X)
    #         opt_df.drop(columns=["variable_object"], inplace=True)
    #         opt_df.sort_values(by=["task"], inplace=True)
    #
    #         opt_df_exp = opt_df[opt_df.solution_value > 0.5]
    #
    #         # output_filename = "Distributed_crown_scheduling_alloction.csv"
    #         # opt_df_exp.to_csv(output_path + "/" + output_filename, index=False,
    #         #                   columns=["node", "task", "group", "frequency"])
    #
    #         y_df = pd.DataFrame.from_dict(self.y_vars, orient="index", columns=["variable_object"])
    #         y_df.index = pd.MultiIndex.from_tuples(y_df.index,
    #                                                names=["link_source", "link_target", "edge_source", "edge_target"])
    #         y_df.reset_index(inplace=True)
    #         y_df["solution_value"] = y_df["variable_object"].apply(lambda item: item.X)
    #         y_df.drop(columns=["variable_object"], inplace=True)
    #         y_df_exp = y_df[y_df.solution_value > 0.5]
    #
    #         z_df = pd.DataFrame.from_dict(self.z_vars, orient="index", columns=["variable_object"])
    #         z_df["solution_value"] = z_df["variable_object"].apply(lambda item: item.X)
    #         z_df.drop(columns=["variable_object"], inplace=True)
    #
    #         # z_df.to_csv(output_path + "/active_nodes.csv")
    #
    #         active_nodes = z_df['solution_value'].tolist()
    #         active_nodes = [int(i) for i in active_nodes]
    #         total_node_energy = 0.0
    #         nodes_idle_energies = [0.0] * num_nodes
    #         for i in range(len(active_nodes)):
    #             nodes_idle_energies[i] = self.get_base_power(i) * self.deadline * active_nodes[i]
    #             total_node_energy += nodes_idle_energies[i]
    #
    #         node_mapping = opt_df_exp['node'].tolist()
    #         group_mapping = opt_df_exp['group'].tolist()
    #         assigned_freqs = opt_df_exp['frequency'].tolist()
    #         total_task_energy = 0.0
    #         for i in range(self.num_tasks):
    #             total_task_energy += self.get_task_energy(node_mapping[i],
    #                                                       self.ecc.nodes[node_mapping[i]].cores,
    #                                                       group_mapping[i],
    #                                                       self.workloads[i],
    #                                                       self.max_widths[i],
    #                                                       self.task_types[i],
    #                                                       assigned_freqs[i])
    #
    #         comm_source_nodes = y_df_exp['link_source'].tolist()
    #         comm_target_nodes = y_df_exp['link_target'].tolist()
    #         comm_source_edges = y_df_exp['edge_source'].tolist()
    #         comm_target_edges = y_df_exp['edge_target'].tolist()
    #         total_comm_energy = 0.0
    #         comm_node_energies = [0.0] * num_nodes
    #         # print(comm_source_edges)
    #         for i in range(len(comm_source_nodes)):
    #             consumed_energy = self.get_comm_energy(comm_source_nodes[i], comm_target_nodes[i],
    #                                                    self.edge_weights[(comm_source_edges[i], comm_target_edges[i])])
    #             comm_node_energies[comm_source_nodes[i]] += consumed_energy / 2
    #             comm_node_energies[comm_target_nodes[i]] += consumed_energy / 2
    #             total_comm_energy += consumed_energy
    #
    #         node_computational_energies = [0.0] * num_nodes
    #         task_energies = [0.0] * self.num_tasks
    #         for i in range(self.num_tasks):
    #             task_energy = self.get_task_energy(node_mapping[i], self.cores[node_mapping[i]], group_mapping[i],
    #                                                self.workloads[i],
    #                                                self.max_widths[i], self.task_types[i], assigned_freqs[i])
    #             node_computational_energies[node_mapping[i]] += task_energy
    #             task_energies[i] = task_energy
    #
    #         node_energies = [0.0] * num_nodes
    #         for i in range(num_nodes):
    #             node_energies[i] = node_computational_energies[i] + nodes_idle_energies[i] + comm_node_energies[i]
    #
    #         data = {
    #             "Node": range(len(node_computational_energies)),
    #             "Computation": node_computational_energies,
    #             "Base Power": nodes_idle_energies,
    #             "Communication": comm_node_energies,
    #             "Overall": node_energies
    #         }
    #         computational_energy_df = pd.DataFrame(data)
    #         # computational_energy_df.to_csv(output_path + "/nodes_energy.csv")
    #
    #         # with open(output_path + "/consumed_energy.csv", 'w') as dcs:
    #         #     dcs.write("Base Power,Communication,Computation,Overall\n")
    #         #     dcs.write("{},{},{},{}\n".format(total_node_energy, total_comm_energy, total_task_energy,
    #         #                                      total_node_energy + total_task_energy + total_comm_energy))
    #
    #         scheduling_tasks_mapping_output_df = pd.DataFrame(
    #             columns=["node", "node type", "instance", "task", "task name", "task type", "group", "frequency level",
    #                      "task energy"])
    #         for i in range(self.num_tasks):
    #             scheduling_tasks_mapping_output_df.loc[i] = [node_mapping[i],
    #                                                          self.get_node_type_string(node_mapping[i]),
    #                                                          self.instances[i], i, self.task_names[i],
    #                                                          self.task_types[i], group_mapping[i], assigned_freqs[i],
    #                                                          task_energies[i]]
    #
    #         # with open(output_path + "/distr_crown_sched.csv", 'w') as dcs:
    #         #     dcs.write("node,node type,instance,task,task name,task type,group,frequency level,task energy\n")
    #         #     for i in range(self.num_tasks):
    #         #         dcs.write(
    #         #             "{},{},{},{},{},{},{},{}\n".format(node_mapping[i], self.get_node_type_string(node_mapping[i]),
    #         #                                                self.instances[i], i, self.task_names[i], self.task_types[i],
    #         #                                                group_mapping[i], assigned_freqs[i], task_energies[i]))
    #
    #         scheduling_edges_mapping_output_df = pd.DataFrame(
    #             columns=["source node", "source node type", "target node", "target node type", "source task",
    #                      "source task name", "source task type", "target task", "target task name", "target task type"])
    #
    #         for i in range(len(comm_source_nodes)):
    #             scheduling_edges_mapping_output_df.loc[i] = [comm_source_nodes[i],
    #                                                          self.get_node_type_string(comm_source_nodes[i]),
    #                                                          comm_target_nodes[i],
    #                                                          self.get_node_type_string(comm_target_nodes[i]),
    #                                                          comm_source_edges[i],
    #                                                          self.task_names[comm_source_edges[i]],
    #                                                          self.task_types[comm_source_edges[i]],
    #                                                          comm_target_edges[i],
    #                                                          self.task_names[comm_target_edges[i]],
    #                                                          self.task_types[comm_target_edges[i]]]
    #         with open(output_path + "/distr_crown_edge_mapping.csv", 'w') as emf:
    #             emf.write(
    #                 "source node,source node type,target node,target node type,source task,source task name,source task type,target task,target task name,target task type\n")
    #             for i in range(len(comm_source_nodes)):
    #                 emf.write("{},{},{},{},{},{},{},{},{},{}\n".format(comm_source_nodes[i],
    #                                                                    self.get_node_type_string(comm_source_nodes[i]),
    #                                                                    comm_target_nodes[i],
    #                                                                    self.get_node_type_string(comm_target_nodes[i]),
    #                                                                    comm_source_edges[i],
    #                                                                    self.task_names[comm_source_edges[i]],
    #                                                                    self.task_types[comm_source_edges[i]],
    #                                                                    comm_target_edges[i],
    #                                                                    self.task_names[comm_target_edges[i]],
    #                                                                    self.task_types[comm_target_edges[i]]))
    #
    #         with open(output_path + "/energy_distr_crown.csv", 'a+') as energyfile:
    #             if os.path.getsize(output_path + "/energy_distr_crown.csv") == 0:
    #                 energyfile.write("taskset,energy_consumption\n")
    #             energyfile.write(os.path.splitext(output_path)[0] + "," + str(self.opt_model.objVal) + "\n")
    #
    #     else:
    #         print("No feasible solution found!")
    #         with open(output_path + "/energy_distr_crown.csv", 'a') as energyfile:
    #             if os.path.getsize(output_path + "/energy_distr_crown.csv") == 0:
    #                 energyfile.write("taskset,energy_consumption\n")
    #             energyfile.write(os.path.splitext(output_path)[0] + "," + "\n")
    #         infeasible = True
    #     with open(output_path + "/optstat_distr_crown.csv", 'a') as optstatfile:
    #         if os.path.getsize(output_path + "/optstat_distr_crown.csv") == 0:
    #             optstatfile.write("taskset,optimization status,MIPGap\n")
    #         optstatfile.write(
    #             os.path.splitext(output_path)[0] + "," + str(self.opt_model.Status) + "," + str(
    #                 self.opt_model.MIPGap) + "\n")
    #
    #     if infeasible:
    #         return -1
    #     if timeout:
    #         return -8
    #     return 1
