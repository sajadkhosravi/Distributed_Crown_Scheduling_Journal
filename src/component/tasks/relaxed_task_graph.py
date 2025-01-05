from src.component.tasks.task import Task
from src.component.tasks.edge import Edge
from src.component.tasks.task_graph import TaskGraph


class RelaxedTaskGraph(TaskGraph):
    def __init__(self, task_graph):
        super().__init__(task_graph)
        self.edges = {}
        for i in range(len(task_graph.es)):
            source = task_graph.es[i].source
            target = task_graph.es[i].target

            transition_task_info = {
                'workload': 0,
                'max_width': 1,
                'task_type': 'TRANSFER',
                'task_name': 'TRANSFER_' + str(i),
                'instance': -1
            }
            transition_task = Task(self.num_tasks, transition_task_info)

            self.tasks.append(transition_task)

            self.edges[(source, transition_task.id)] = Edge(source, transition_task.id, task_graph.es[i]['data_transfer'])
            self.edges[(transition_task.id, target)] = Edge(transition_task.id, target, task_graph.es[i]['data_transfer'])

            self.num_tasks += 1