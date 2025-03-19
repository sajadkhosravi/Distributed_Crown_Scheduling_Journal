deadline = "MODERATE"
output_dir = "./output/ChainOfTaskGraphs/"

run_configs = [
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "env_size": "MEDIUM",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "ILP",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "env_size": "LARGE",
        "output_dir": output_dir,
        "method": "SAST",
        "deadline": deadline,
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
            [
                {
                    "path": "./data/workflows/ChainOfTaskGraphs/graph_ts{ID}_task_sets.graphml",
                    "instances": 8
                }
            ],
        ]
    },
]
