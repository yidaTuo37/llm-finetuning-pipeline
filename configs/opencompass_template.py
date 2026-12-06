datasets = [{'abbr': 'ceval-computer_network',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于计算机网络考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'computer_network',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-operating_system',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于操作系统考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'operating_system',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-computer_architecture',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于计算机组成考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'computer_architecture',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-college_programming',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于大学编程考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_programming',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-college_physics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于大学物理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_physics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-college_chemistry',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于大学化学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_chemistry',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-advanced_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高等数学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'advanced_mathematics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-probability_and_statistics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于概率统计考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'probability_and_statistics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-discrete_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于离散数学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'discrete_mathematics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-electrical_engineer',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于注册电气工程师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'electrical_engineer',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-metrology_engineer',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于注册计量师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'metrology_engineer',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中数学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_mathematics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_physics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中物理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_physics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_chemistry',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中化学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_chemistry',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_biology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中生物考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_biology',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中数学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_mathematics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_biology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中生物考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_biology',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_physics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中物理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_physics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_chemistry',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中化学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_chemistry',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-veterinary_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于兽医学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'veterinary_medicine',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-college_economics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于大学经济学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_economics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-business_administration',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于工商管理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'business_administration',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-marxism',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于马克思主义基本原理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'marxism',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-mao_zedong_thought',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于毛泽东思想和中国特色社会主义理论体系概论考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'mao_zedong_thought',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-education_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于教育学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'education_science',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-teacher_qualification',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于教师资格考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'teacher_qualification',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_politics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中政治考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_politics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_geography',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中地理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_geography',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_politics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中政治考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_politics',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_geography',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中地理考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_geography',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-modern_chinese_history',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于近代史纲要考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'modern_chinese_history',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-ideological_and_moral_cultivation',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于思想道德修养与法律基础考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'ideological_and_moral_cultivation',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-logic',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于逻辑学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'logic',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-law',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于法学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'law',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-chinese_language_and_literature',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于中国语言文学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_language_and_literature',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-art_studies',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于艺术学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'art_studies',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-professional_tour_guide',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于导游资格考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'professional_tour_guide',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-legal_professional',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于法律职业资格考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'legal_professional',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_chinese',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中语文考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_chinese',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-high_school_history',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于高中历史考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_history',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-middle_school_history',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于初中历史考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'middle_school_history',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-civil_servant',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于公务员考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'civil_servant',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-sports_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于体育学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'sports_science',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-plant_protection',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于植物保护考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'plant_protection',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-basic_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于基础医学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'basic_medicine',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-clinical_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于临床医学考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'clinical_medicine',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-urban_and_rural_planner',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于注册城乡规划师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'urban_and_rural_planner',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-accountant',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于注册会计师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'accountant',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-fire_engineer',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于注册消防工程师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'fire_engineer',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-environmental_impact_assessment_engineer',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于环境影响评价工程师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'environmental_impact_assessment_engineer',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-tax_accountant',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于税务师考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'tax_accountant',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'ceval-physician',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是中国关于医师资格考试的单项选择题，请选出其中的正确答案。\n'
                                                                   '{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}\n'
                                                                   '答案: ',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '{answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'physician',
  'path': 'opencompass/ceval-exam',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'val',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CEvalDataset'},
 {'abbr': 'cmmlu-agronomy',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于农学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'agronomy',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-anatomy',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于解剖学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'anatomy',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-ancient_chinese',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于古汉语的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'ancient_chinese',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-arts',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于艺术学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'arts',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-astronomy',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于天文学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'astronomy',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-business_ethics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于商业伦理的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'business_ethics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_civil_service_exam',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国公务员考试的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_civil_service_exam',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_driving_rule',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国驾驶规则的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_driving_rule',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_food_culture',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国饮食文化的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_food_culture',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_foreign_policy',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国外交政策的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_foreign_policy',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_history',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国历史的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_history',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_literature',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国文学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_literature',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-chinese_teacher_qualification',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中国教师资格的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'chinese_teacher_qualification',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-clinical_knowledge',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于临床知识的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'clinical_knowledge',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_actuarial_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学精算学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_actuarial_science',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_education',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学教育学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_education',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_engineering_hydrology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学工程水文学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_engineering_hydrology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_law',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学法律的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_law',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学数学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_mathematics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_medical_statistics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学医学统计的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_medical_statistics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-college_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于大学医学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'college_medicine',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-computer_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于计算机科学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'computer_science',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-computer_security',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于计算机安全的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'computer_security',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-conceptual_physics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于概念物理学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'conceptual_physics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-construction_project_management',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于建设工程管理的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'construction_project_management',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-economics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于经济学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'economics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-education',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于教育学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'education',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-electrical_engineering',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于电气工程的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'electrical_engineering',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-elementary_chinese',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于小学语文的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'elementary_chinese',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-elementary_commonsense',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于小学常识的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'elementary_commonsense',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-elementary_information_and_technology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于小学信息技术的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'elementary_information_and_technology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-elementary_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于初等数学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'elementary_mathematics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-ethnology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于民族学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'ethnology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-food_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于食品科学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'food_science',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-genetics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于遗传学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'genetics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-global_facts',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于全球事实的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'global_facts',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_biology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中生物的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_biology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_chemistry',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中化学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_chemistry',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_geography',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中地理的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_geography',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_mathematics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中数学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_mathematics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_physics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中物理学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_physics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-high_school_politics',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于高中政治的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'high_school_politics',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-human_sexuality',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于人类性行为的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'human_sexuality',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-international_law',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于国际法学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'international_law',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-journalism',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于新闻学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'journalism',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-jurisprudence',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于法理学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'jurisprudence',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-legal_and_moral_basis',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于法律与道德基础的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'legal_and_moral_basis',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-logical',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于逻辑学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'logical',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-machine_learning',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于机器学习的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'machine_learning',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-management',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于管理学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'management',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-marketing',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于市场营销的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'marketing',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-marxist_theory',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于马克思主义理论的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'marxist_theory',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-modern_chinese',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于现代汉语的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'modern_chinese',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-nutrition',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于营养学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'nutrition',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-philosophy',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于哲学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'philosophy',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-professional_accounting',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于专业会计的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'professional_accounting',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-professional_law',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于专业法学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'professional_law',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-professional_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于专业医学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'professional_medicine',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-professional_psychology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于专业心理学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'professional_psychology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-public_relations',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于公共关系的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'public_relations',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-security_study',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于安全研究的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'security_study',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-sociology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于社会学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'sociology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-sports_science',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于体育学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'sports_science',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-traditional_chinese_medicine',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于中医中药的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'traditional_chinese_medicine',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-virology',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于病毒学的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'virology',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-world_history',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于世界历史的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'world_history',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'},
 {'abbr': 'cmmlu-world_religions',
  'eval_cfg': {'evaluator': {'type': 'opencompass.openicl.icl_evaluator.AccwithDetailsEvaluator'},
               'pred_postprocessor': {'type': 'opencompass.utils.text_postprocessors.first_capital_postprocess'}},
  'infer_cfg': {'ice_template': {'ice_token': '</E>',
                                 'template': {'begin': '</E>',
                                              'round': [{'prompt': '以下是关于世界宗教的单项选择题，请直接给出正确答案的选项。\n'
                                                                   '题目：{question}\n'
                                                                   'A. {A}\n'
                                                                   'B. {B}\n'
                                                                   'C. {C}\n'
                                                                   'D. {D}',
                                                         'role': 'HUMAN'},
                                                        {'prompt': '答案是: {answer}', 'role': 'BOT'}]},
                                 'type': 'opencompass.openicl.icl_prompt_template.PromptTemplate'},
                'inferencer': {'type': 'opencompass.openicl.icl_inferencer.GenInferencer'},
                'retriever': {'fix_id_list': [0, 1, 2, 3, 4],
                              'type': 'opencompass.openicl.icl_retriever.FixKRetriever'}},
  'name': 'world_religions',
  'path': 'opencompass/cmmlu',
  'reader_cfg': {'input_columns': ['question', 'A', 'B', 'C', 'D'],
                 'output_column': 'answer',
                 'test_split': 'test',
                 'train_split': 'dev'},
  'type': 'opencompass.datasets.CMMLUDataset'}]
models = [{'abbr': 'merged_hf',
  'batch_size': 1,
  'generation_kwargs': {'do_sample': False},
  'max_out_len': 16,
  'max_seq_len': None,
  'model_kwargs': {'device_map': 'auto', 'torch_dtype': 'float16'},
  'pad_token_id': None,
  'path': None,
  'peft_kwargs': {},
  'peft_path': None,
  'run_cfg': {'num_gpus': 1},
  'stop_words': [],
  'tokenizer_kwargs': {},
  'tokenizer_path': None,
  'type': 'opencompass.models.huggingface_above_v4_33.HuggingFacewithChatTemplate'}]
ceval_groups = {'Humanities': ['ceval-modern_chinese_history',
                'ceval-ideological_and_moral_cultivation',
                'ceval-logic',
                'ceval-law',
                'ceval-chinese_language_and_literature',
                'ceval-art_studies',
                'ceval-professional_tour_guide',
                'ceval-legal_professional',
                'ceval-high_school_chinese',
                'ceval-high_school_history',
                'ceval-middle_school_history'],
 'Other': ['ceval-civil_servant',
           'ceval-sports_science',
           'ceval-plant_protection',
           'ceval-basic_medicine',
           'ceval-clinical_medicine',
           'ceval-urban_and_rural_planner',
           'ceval-accountant',
           'ceval-fire_engineer',
           'ceval-environmental_impact_assessment_engineer',
           'ceval-tax_accountant',
           'ceval-physician'],
 'STEM': ['ceval-computer_network',
          'ceval-operating_system',
          'ceval-computer_architecture',
          'ceval-college_programming',
          'ceval-college_physics',
          'ceval-college_chemistry',
          'ceval-advanced_mathematics',
          'ceval-probability_and_statistics',
          'ceval-discrete_mathematics',
          'ceval-electrical_engineer',
          'ceval-metrology_engineer',
          'ceval-high_school_mathematics',
          'ceval-high_school_physics',
          'ceval-high_school_chemistry',
          'ceval-high_school_biology',
          'ceval-middle_school_mathematics',
          'ceval-middle_school_biology',
          'ceval-middle_school_physics',
          'ceval-middle_school_chemistry',
          'ceval-veterinary_medicine'],
 'SocialScience': ['ceval-college_economics',
                   'ceval-business_administration',
                   'ceval-marxism',
                   'ceval-mao_zedong_thought',
                   'ceval-education_science',
                   'ceval-teacher_qualification',
                   'ceval-high_school_politics',
                   'ceval-high_school_geography',
                   'ceval-middle_school_politics',
                   'ceval-middle_school_geography']}
