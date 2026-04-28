# 课程索引

这是完整课程目录。未来 agent 必须以 `AGENTS.md` 里的当前状态和验收门槛为准。

相关入口：

- 学习者手册：`docs/LEARNER_GUIDE.md`
- 学习者路线图：`docs/COURSE_ROADMAP.md`
- 完整课程大纲：`docs/CURRICULUM.md`
- 推理契约：`docs/INFERENCE_CONTRACT.md`
- Agent 课程清单：`docs/LESSON_MANIFEST.md`
- 验收判定规则：`docs/ASSESSMENT_RUBRIC.md`

## Phase 1：推理直觉

目标：理解 `model(input) -> output`。

| 任务 | 练习文件 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | `phase1/01_first_inference.py` | `phase1/lessons/01_first_inference.md` | 解释 `x shape: (1, 3)` 和 `y shape: (1, 2)` |
| Task 2 | `phase1/02_change_input.py` | `phase1/lessons/02_change_input.md` | 指出哪一行控制输入 |
| Task 3 | `phase1/03_batch_size.py` | `phase1/lessons/03_batch_size.md` | 解释 `(2, 3) -> (2, 2)` |
| Task 4 | `phase1/04_print_weights.py` | `phase1/lessons/04_print_weights.md` | 理解参数也是数字 |

## Phase 2：Python 推理 Pipeline

目标：把推理拆成 `input -> preprocess -> model -> postprocess`。

| 任务 | 练习文件 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | `phase2/01_pipeline_functions.py` | `phase2/lessons/01_pipeline_functions.md` | 指出三个 pipeline 函数，解释 raw input 归一化 |
| Task 2 | `phase2/02_tiny_classifier.py` | `phase2/lessons/02_tiny_classifier.md` | 解释 `class_id` 来自最大 logit 的下标，并知道 score 不是概率 |
| Task 3 | `phase2/03_debug_boundaries.py` | `phase2/lessons/03_debug_boundaries.md` | 区分 raw input、tensor、logits、result |
| Task 4 | `phase2/04_save_golden.py` | `phase2/lessons/04_save_golden.md` | 生成 golden + inference contract 并解释用途 |

## Phase 3：ONNX 导出与验证

目标：导出 PyTorch 模型到 ONNX，并用 ONNX Runtime Python 验证输出。

| 任务 | 练习文件 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | `phase3/01_export_onnx.py` | `phase3/lessons/01_export_onnx.md` | 生成 `artifacts/tiny_classifier.onnx`，说明 ONNX 输入是 preprocessed tensor |
| Task 2 | `phase3/02_inspect_onnx.py` | `phase3/lessons/02_inspect_onnx.md` | 读出 input/logits 名字和 shape |
| Task 3 | `phase3/03_run_ort.py` | `phase3/lessons/03_run_ort.md` | 用 ONNX Runtime Python 跑出 `(1, 2)` |
| Task 4 | `phase3/04_compare_pytorch_onnx.py` | `phase3/lessons/04_compare_pytorch_onnx.md` | `max_abs_diff <= 1e-5` |

## Phase 4：C++ 基础（最小集）

目标：只学推理代码必须用到的 C++。

| 任务 | 练习文件 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | `phase4/01_hello.cpp` | `phase4/lessons/01_hello.md` | 编译运行 C++ hello |
| Task 2 | `phase4/02_vector_tensor.cpp` | `phase4/lessons/02_vector_tensor.md` | 理解 data 和 shape 分开保存 |
| Task 3 | `phase4/03_preprocess.cpp` | `phase4/lessons/03_preprocess.md` | C++ preprocess 复现 Python 归一化 |
| Task 4 | `phase4/04_postprocess.cpp` | `phase4/lessons/04_postprocess.md` | C++ argmax 得到 class id |
| Task 5 | `phase4/05_read_golden.cpp` | `phase4/lessons/05_read_golden.md` | C++ 读取 Python golden 输入 |

## Phase 5：ONNX Runtime C++

目标：用 C++ 跑 ONNX 推理。

| 任务 | 练习内容 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | 准备 ONNX Runtime C++ 路径 | `phase5/lessons/01_prepare_onnxruntime.md` | 明确 include/lib/bin 路径 |
| Task 2 | 构建 `phase5/01_ort_fixed_input.cpp` | `phase5/lessons/02_build_minimal_ort.md` | CMake 构建成功 |
| Task 3 | 喂固定输入并打印输出 | `phase5/lessons/03_run_fixed_input.md` | 输出 shape 是 `1 2` |
| Task 4 | 比较 C++ ORT 与 Python ORT | `phase5/lessons/04_compare_cpp_python.md` | 输出值在容差内一致 |

## Phase 6：C++ 重写 Pipeline

目标：把 Python preprocess/postprocess 迁移到 C++ 并做输出对齐。

| 任务 | 练习内容 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | 对齐 C++ preprocess | `phase6/lessons/01_preprocess_alignment.md` | `preprocess_max_abs_diff` 接近 0 |
| Task 2 | 对齐 C++ postprocess | `phase6/lessons/02_postprocess_alignment.md` | class id 和 score 一致 |
| Task 3 | 跑端到端 C++ pipeline | `phase6/lessons/03_end_to_end_pipeline.md` | logits 来自 ONNX Runtime C++ |
| Task 4 | 生成对齐报告 | `phase6/lessons/04_alignment_report.md` | 报告清楚打印 PASS/FAIL |

## Phase 7：优化与部署

目标：测延迟、减少分配、测试 batch，并打包本地 CLI。

| 任务 | 练习内容 | 用户参考卡 | 验收重点 |
| --- | --- | --- | --- |
| Task 1 | 添加计时 | `phase7/lessons/01_timing.md` | 打印每阶段耗时 |
| Task 2 | 复用 buffer | `phase7/lessons/02_reuse_buffer.md` | 热路径避免不必要分配 |
| Task 3 | 测试 batch size | `phase7/lessons/03_batch_size.md` | 解释延迟与吞吐取舍 |
| Task 4 | 判断何时引入 TensorRT | `phase7/lessons/04_tensorrt_when.md` | 说明 TensorRT 的前提和适用场景 |
| Task 5 | 打包本地 CLI | `phase7/lessons/05_package_cli.md` | 一个命令跑完整端到端推理 |
