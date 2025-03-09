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
                    "instances": 2
                }
            ]
        ]
    },
    {
        "id": 1002,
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
        "id": 1003,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
                }
            ]
        ]
    },
    {
        "id": 1004,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": 1005,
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
        "id": 1006,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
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
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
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
        "id": 1008,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": 1009,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ]
        ]
    },
    {
        "id": 1010,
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
        "id": 1011,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
                }
            ]
        ]
    },
    {
        "id": 1012,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": 1013,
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
        "id": 1014,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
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
        "id": 1015,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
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
        "id": 1016,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": 1017,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ]
        ]
    },
    {
        "id": 1018,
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
        "id": 1019,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
                }
            ]
        ]
    },
    {
        "id": 1020,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": 1021,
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
        "id": 1022,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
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
        "id": 1023,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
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
        "id": 1024,
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": 1025,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 2
                }
            ]
        ]
    },
    {
        "id": 1026,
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
        "id": 1027,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
                }
            ]
        ]
    },
    {
        "id": 1028,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "STATIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    {
        "id": 1029,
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
    {
        "id": 1030,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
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
        "id": 1031,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 6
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
        "id": 1032,
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "type": "DYNAMIC",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
]

timestamp = int(time.time())


for run_config in run_configs:
    run_config["output_dir"] = run_config["output_dir"] + str(timestamp) + "/" + run_config["env"] + "_" + run_config["method"] + "/" + str(run_config["id"]) + "/"
    run(run_config)