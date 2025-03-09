from src.main import run
import time

run_configs = [
    {
        "id": 1001,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ]
        ]
    },
    {
        "id": 1002,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
        ]
    },
    {
        "id": 1003,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
        ]
    },
    {
        "id": 1004,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ]
        ]
    },
    {
        "id": 1005,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
        ]
    },
    {
        "id": 1006,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
        ]
    },
    {
        "id": 1007,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ]
        ]
    },
    {
        "id": 1008,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
        ]
    },
    {
        "id": 1009,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
        ]
    },
    {
        "id": 1010,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ]
        ]
    },
    {
        "id": 1011,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 1
                }
            ],
        ]
    },
    {
        "id": 1012,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ],
        ]
    },
]

timestamp = int(time.time())


for run_config in run_configs:
    run_config["output_dir"] = run_config["output_dir"] + str(timestamp) + "/" + run_config["env"] + "_" + run_config["method"] + "/" + str(run_config["id"]) + "/"
    run(run_config)