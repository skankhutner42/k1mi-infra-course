# 进度记录

## 当前学习状态

最后更新：2026-04-28

当前阶段：

- Phase 1：推理直觉

当前任务：

- Phase 1 / Task 2：修改输入并观察输出

当前 lesson_id：

- `phase1_task2_change_input`

下一步用户动作：

- 运行 `phase1/02_change_input.py`。
- 阅读 `phase1/02_change_input.py` 中指定的最小代码片段。
- 贴出输出，并回答：
  - 哪一行代码控制了输入值？
  - 输入值改变后，输出 `y` 有没有改变？

当前验收门槛：

- 用户能指出输入值来自 `torch.tensor(...)`。
- 用户能解释：本节没有训练模型，只是同一个模型接收不同输入，所以输出通常会变化。

最近一次用户结果：

- 2026-04-28 用户从 P1.1 重新回答并通过：
  - `x: 1 sample 3 item`
  - `y: 1 sample 2 item`
- 2026-04-28 用户要求从 P1.1 重新开始，当前学习状态已切回 Phase 1 / Task 1。
- 2026-04-28 用户修正回答，通过 Phase 1 / Task 1：
  - `x: 1 sample each sample has 3 element`
  - `y: 1 sample each sample has 2 element`
- 2026-04-28 用户首次贴出的脚本输出正确：
  - `x shape: (1, 3)`
  - `y shape: (1, 2)`
- 2026-04-28 用户回答未通过：
  - 用户回答 `x: 1batch 3 samples`，误把第二个维度理解成 samples。
  - 用户回答 `y: 2batch 2 samples`，误把 `y shape` 的第一个维度理解成 2。

当前可运行任务：

```powershell
cd C:\Users\big97\project\my-ai
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/02_change_input.py
```

当前阻塞 / 注意事项：

- Phase 3 ONNX 导出/运行脚本已写好，但需要安装 `onnx` 后才能运行。
- Phase 4+ C++ 脚本已写好，但需要 C++ 编译器和 CMake 后才能运行。
- 默认 PowerShell PATH 中没有裸 `conda`、`g++`、`cl`、`cmake`。
- 始终优先使用完整解释器路径：`C:/Users/big97/miniconda3/envs/ml/python.exe`。
- 教学机制要求：涉及代码阅读时，必须明确告诉学习者读哪个文件、读哪些最小代码片段、哪些代码本节先跳过。

## 状态记录机制

- `AGENTS.md` 保留稳定规则、课程地图和接手入口。
- 本文件是动态学习状态的唯一记录位置。
- 只要 phase、task、lesson_id、验收状态、阻塞项或下一步用户动作变化，更新本文件。
- 只有教学规则、仓库结构、课程地图或环境约定变化时，才更新 `AGENTS.md`。

## 2026-04-27

Agent 已完成：

- 创建仓库接力文件：`AGENTS.md`。
- 创建完整课程大纲：`docs/CURRICULUM.md`。
- 创建课程索引：`docs/COURSE_INDEX.md`。
- 创建 Phase 1 第一节推理脚本。
- 生成 Phase 1 到 Phase 7 的课程文件。
- 用 `ml` Python 验证 Phase 1 和 Phase 2 Python 脚本能编译。
- 运行 `phase1/03_batch_size.py`。
- 运行 `phase2/04_save_golden.py`，生成 `artifacts/tiny_classifier_golden.json`。
- 更新 `phase2/04_save_golden.py`，额外生成 `artifacts/tiny_classifier_golden.txt`。
- 调用独立 subagent 审核课程流程。
- 按审核意见修正 Phase 4、Phase 5、Phase 6、Phase 7 和 `docs/COURSE_INDEX.md`。
- 将主要 Markdown 课件改为中文。

课程结构优化：

- 新增学习者入口：`docs/LEARNER_GUIDE.md`。
- 新增学习者路线图：`docs/COURSE_ROADMAP.md`。
- 新增 agent 教学协议：`docs/AGENT_TEACHING_PROTOCOL.md`。
- 新增 agent 课程清单：`docs/LESSON_MANIFEST.md`。
- 新增验收判定规则：`docs/ASSESSMENT_RUBRIC.md`。
- 新增常见问题与 debug 方法：`docs/TROUBLESHOOTING.md`。
- 新增 Phase 1 前两节学习者参考卡：
  - `phase1/lessons/01_first_inference.md`
  - `phase1/lessons/02_change_input.md`
- 更新 `README.md`、`AGENTS.md`、`docs/COURSE_INDEX.md`、`docs/LESSON_TEMPLATE.md`，将课程入口改成“用户参考资料 + agent 教学协议”的双轨结构。
- 补齐 Phase 1 到 Phase 7 的全部用户 lesson cards，统一放在 `phase*/lessons/`。
- 扩展 `docs/LESSON_MANIFEST.md`，覆盖完整课程的 lesson_id、用户参考卡、运行命令、验收门槛和下一课。
- 扩展 `docs/ASSESSMENT_RUBRIC.md`，补充 Phase 2 到 Phase 7 的通用验收判定。
- 重写 `docs/COURSE_INDEX.md`，把练习文件、用户参考卡和验收重点放在同一张索引表中。
- 将 Phase 5 固定输入示例从 `01_ort_random_input.cpp` 改名为 `01_ort_fixed_input.cpp`，并同步 CMake target 为 `ort_fixed_input`，避免“random input”误导学习者。
- 将 agent-facing 文档改成英文优先：
  - `docs/AGENT_TEACHING_PROTOCOL.md`
  - `docs/LESSON_MANIFEST.md`
- 将 `docs/ASSESSMENT_RUBRIC.md` 改为英文结构，并保留中文答案示例，便于判断用户中文回答。
- 用户可见的 lesson cards、路线图、阶段 README 保持中文。

已验证第一节脚本：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/01_first_inference.py
```

观察到：

```text
x shape: (1, 3)
y shape: (1, 2)
```

仍需要学习者完成：

- 解释 `x shape: (1, 3)` 和 `y shape: (1, 2)` 每个维度的含义。

环境阻塞：

- `onnx` 包缺失。
- `pip install onnx` 在 304 秒后超时。
- 默认 PowerShell PATH 中没有 `g++`、`cl`、`cmake`。

## 2026-04-28

课程内容评估后已调整，学习者进度未推进，当前仍停在 Phase 1 / Task 1 理解检查。

状态机制调整：

- 将动态学习状态从 `AGENTS.md` 迁移到 `docs/PROGRESS.md`。
- `AGENTS.md` 改为稳定接力入口和规则文件。
- 本次调整不推进学习进度。

学习者交互：

- 用户贴出 `phase1/01_first_inference.py` 的正确输出。
- 用户对 shape 的第一次解释未通过：
  - `x: 1batch 3 samples`
  - `y: 2batch 2 samples`
- 用户修正回答后通过 Phase 1 / Task 1：
  - `x: 1 sample each sample has 3 element`
  - `y: 1 sample each sample has 2 element`
- 当前进入 Phase 1 / Task 2：修改输入并观察输出。
- 用户指出：课程应明确告诉学生需要读哪些代码。已修正当前 lesson 和 agent 教学协议。本次为教学机制调整，学习进度未推进。
- 用户要求从 P1.1 重新开始。已将当前学习状态切回 Phase 1 / Task 1，并为 `phase1/lessons/01_first_inference.md` 补充“你需要读哪些代码”。
- 用户从 P1.1 重新回答 shape 含义并通过。当前再次进入 Phase 1 / Task 2。

内容调整：

- Phase 2 preprocess 从复制数组改为固定归一化：`raw_input [10,20,30] -> model input [1,2,3]`。
- Phase 2 明确 `score` 是 max logit，不是 probability，并额外打印 `probability_for_class` 作为对照。
- 新增 `docs/INFERENCE_CONTRACT.md`，集中记录 input name、shape、dtype、preprocess、postprocess 和 score 语义。
- `phase2/04_save_golden.py` 现在输出 inference contract、shape、dtype 和 score_kind。
- 已重新运行 `phase2/04_save_golden.py`，更新 golden JSON/TXT。
- Phase 3 和 Phase 5 文档明确 ONNX / ORT 接收的是 preprocessed model input。
- Phase 4 强化 `data + shape` 分离，并让 C++ preprocess 复现 Python 归一化。
- Phase 6 starter 改为稳定 alignment report 字段。
- Phase 7 增加 batch shape 约束和 TensorRT 决策条件。

已验证：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m compileall phase1 phase2 phase3 scripts
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/01_pipeline_functions.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/02_tiny_classifier.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/03_debug_boundaries.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/04_save_golden.py
```
