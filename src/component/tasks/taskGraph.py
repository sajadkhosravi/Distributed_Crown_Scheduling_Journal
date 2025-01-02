from src.component.tasks.task import Task
from src.component.tasks.edge import Edge


class TaskGraph:
    def __init__(self, task_graph):
        self.num_tasks = len(task_graph.vs)
        self.tasks = []
        self.sink_tasks = []
        self.source_tasks = []
        for idx in range(self.num_tasks):
            self.tasks.append(Task(idx, task_graph.vs[idx]))
            if not task_graph.predecessors(task_graph.vs[idx]):
                self.source_tasks.append(idx)
            if not task_graph.successors(task_graph.vs[idx]):
                self.sink_tasks.append(idx)

        self.edges = {}
        for i in range(len(task_graph.es)):
            source = task_graph.es[i].source
            target = task_graph.es[i].target
            self.edges[(source, target)] = Edge(source, target, task_graph.es[i]['data_transfer'])

    def get_total_workload(self):
        total_workload = 0
        for i in range(len(self.tasks)):
            total_workload += self.tasks[i].workload

        return total_workload

    def get_total_data(self):
        total_data = 0
        for edge in self.edges:
            total_data += self.edges[edge].weight

        return total_data
