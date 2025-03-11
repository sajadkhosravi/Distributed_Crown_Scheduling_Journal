run_configs = [
    {
        "id": "STATIC/STEP0",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP2",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP3",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 12
                }
            ]
        ]
    },
    {
        "id": "STATIC/STEP4",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "ILP",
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
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP2",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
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
        "id": "STATIC/STEP3",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 12
                }
            ]
        ]
    },
    {
        "id": "STATIC/STEP4",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "ILP",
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
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP0",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP2",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP3",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 12
                }
            ]
        ]
    },
    {
        "id": "STATIC/STEP4",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "STRICT",
        "output_dir": "./output/",
        "method": "SAST",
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
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
    {
        "id": "STATIC/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP2",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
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
        "id": "STATIC/STEP3",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 12
                }
            ]
        ]
    },
    {
        "id": "STATIC/STEP4",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 16
                }
            ]
        ]
    },
    {
        "id": "DYNAMIC",
        "env": "RELAXED",
        "output_dir": "./output/",
        "method": "SAST",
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
            [
                {
                    "path": "./data/workflows/SDE/hautalatg_1_SDE.graphml",
                    "instances": 4
                }
            ],
        ]
    },
]
