deadline = "MODERATE"

deadline_coeff = {
    "LOOSE": 2,
    "MODERATE": 1,
    "TIGHT": 0.5
}

run_configs = [
    {
        "id": "SYMMETRIC2/STEP0",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 2
    },
    {
        "id": "SYMMETRIC2/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ]
        ],
        "level": 2
    },
    # {
    #     "id": "SYMMETRIC2/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 6
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    # {
    #     "id": "SYMMETRIC2/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 8
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    {
        "id": "SYMMETRIC4/STEP0",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 1
                }
            ]
        ],
        "level": 4
    },
    {
        "id": "SYMMETRIC4/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 4
    },
    # {
    #     "id": "SYMMETRIC4/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 3
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    # {
    #     "id": "SYMMETRIC4/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 4
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    {
        "id": "SYMMETRIC2/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 2
    },
    {
        "id": "SYMMETRIC2/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ]
        ],
        "level": 2
    },
    # {
    #     "id": "SYMMETRIC2/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 6
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    # {
    #     "id": "SYMMETRIC2/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 8
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    {
        "id": "SYMMETRIC4/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 1
                }
            ]
        ],
        "level": 4
    },
    {
        "id": "SYMMETRIC4/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 4
    },
    # {
    #     "id": "SYMMETRIC4/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 3
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    # {
    #     "id": "SYMMETRIC4/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 4
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    {
        "id": "SYMMETRIC2/STEP0",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 2
    },
    {
        "id": "SYMMETRIC2/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ]
        ],
        "level": 2
    },
    # {
    #     "id": "SYMMETRIC2/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 6
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    # {
    #     "id": "SYMMETRIC2/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 8
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    {
        "id": "SYMMETRIC4/STEP0",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 1
                }
            ]
        ],
        "level": 4
    },
    {
        "id": "SYMMETRIC4/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 4
    },
    # {
    #     "id": "SYMMETRIC4/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 3
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    # {
    #     "id": "SYMMETRIC4/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 4
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    {
        "id": "SYMMETRIC2/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 2
    },
    {
        "id": "SYMMETRIC2/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ]
        ],
        "level": 2
    },
    # {
    #     "id": "SYMMETRIC2/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 6
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    # {
    #     "id": "SYMMETRIC2/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 8
    #             }
    #         ]
    #     ],
    #     "level": 2
    # },
    {
        "id": "SYMMETRIC4/STEP0",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 1
                }
            ]
        ],
        "level": 4
    },
    {
        "id": "SYMMETRIC4/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 2
                }
            ]
        ],
        "level": 4
    },
    # {
    #     "id": "SYMMETRIC4/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 3
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
    # {
    #     "id": "SYMMETRIC4/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 4
    #             }
    #         ]
    #     ],
    #     "level": 4
    # },
]
