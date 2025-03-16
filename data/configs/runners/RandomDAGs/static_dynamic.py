deadline = "MODERATE"

deadline_coeff = {
    "LOOSE": 2,
    "MODERATE": 1,
    "TIGHT": 0.5
}

run_configs = [
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    # {
    #     "id": "STATIC/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 12
    #             }
    #         ]
    #     ]
    # },
    # {
    #     "id": "STATIC/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 16
    #             }
    #         ]
    #     ]
    # },
    {
        "id": "DYNAMIC",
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
            ],
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "ILP",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    # {
    #     "id": "STATIC/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 12
    #             }
    #         ]
    #     ]
    # },
    # {
    #     "id": "STATIC/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "ILP",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 16
    #             }
    #         ]
    #     ]
    # },
    {
        "id": "DYNAMIC",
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
            ],
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "STRICT",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    # {
    #     "id": "STATIC/STEP2",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 12
    #             }
    #         ]
    #     ]
    # },
    # {
    #     "id": "STATIC/STEP3",
    #     "env": "STRICT",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 16
    #             }
    #         ]
    #     ]
    # },
    {
        "id": "DYNAMIC",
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
            ],
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
        ]
    },
    {
        "id": "STATIC/STEP1",
        "env": "RELAXED",
        "output_dir": "./output/" + deadline + "/",
        "method": "SAST",
        "deadline_coeff": deadline_coeff[deadline],
        "task_graphs": [
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 8
                }
            ]
        ]
    },
    # {
    #     "id": "STATIC/STEP2",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 12
    #             }
    #         ]
    #     ]
    # },
    # {
    #     "id": "STATIC/STEP3",
    #     "env": "RELAXED",
    #     "output_dir": "./output/" + deadline + "/",
    #     "method": "SAST",
    #     "deadline_coeff": deadline_coeff[deadline],
    #     "task_graphs": [
    #         [
    #             {
    #                 "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
    #                 "instances": 16
    #             }
    #         ]
    #     ]
    # },
    {
        "id": "DYNAMIC",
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
            ],
            [
                {
                    "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
                    "instances": 4
                }
            ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
            # [
            #     {
            #         "path": "./data/workflows/RandomDAGs/{SIZE_PATH}Graphs/graph_ts{ID}_{SIZE}_task_sets.graphml",
            #         "instances": 4
            #     }
            # ],
        ]
    },
]
