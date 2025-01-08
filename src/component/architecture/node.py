import math

class Node:
    def __init__(self, n_id=-1, name="", layer="", layer_idx=-1, spec=None):
        self.id = n_id
        self.name = name
        self.type = spec["type"]
        self.layer = layer
        self.layer_idx = layer_idx
        self.cores = spec["cores"]
        self.powers = spec["powers"]
        self.execution_time_multipliers = spec["execution_time_multipliers"]
        self.frequencies = spec["frequencies"]

        self.num_core_groups = 2 * self.cores - 1

    def get_base_power(self):
        return self.powers["BASE"][0]

    def get_groups(self, proc):
        groups = []
        group = self.cores + proc - 1
        while group > 0:
            groups.append(group)
            group = group // 2
        groups.reverse()
        return groups

    # Computation of parallel efficiency as for Sanders Speck scheduler
    def par_eff(self, max_width, procs_alloc):
        R = 0.3
        if procs_alloc == 1:
            return 1.0
        if procs_alloc > 1 and procs_alloc <= max_width:
            return 1.0 - R * procs_alloc ** 2 / max_width ** 2
        return 0.000001

    def get_group_width(self, group):
        return self.cores / 2 ** math.floor(math.log(group, 2))

    def get_task_runtime(self, group, workload, max_width, task_type, freq_lvl):
        freq = self.frequencies[freq_lvl]
        procs_alloc = self.get_group_width(group)
        return (workload * self.execution_time_multipliers[task_type]) / (
                freq * procs_alloc * self.par_eff(max_width, procs_alloc))

    def get_task_energy(self, group, workload, max_width, task_type, freq_lvl):
        runtime = self.get_task_runtime(group, workload, max_width, task_type, freq_lvl)
        return runtime * self.powers[task_type][freq_lvl] * self.get_group_width(group)