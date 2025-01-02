


class Task:
    def __init__(self, t_id, task_info):
        self.id = t_id
        self.workload = float(task_info['workload'])
        self.max_width = int(task_info['max_width'])
        self.type = task_info['task_type']
        self.name = task_info['task_name']
        self.instance = int(task_info['instance'])