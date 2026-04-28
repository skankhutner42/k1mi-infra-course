# AI 推理工程课程 - Agent 接力入口

这个仓库是一套动手型课程，用来训练学习者把 Python 推理代码迁移成生产级 C++ 推理代码。

未来任何 agent 接手本仓库时，必须先读本文件，然后读取 `docs/PROGRESS.md` 中的当前学习状态继续。不要跳过验收门槛。

## 状态记录机制

- `AGENTS.md`：稳定接力入口、教学规则、课程地图、环境约定。
- `docs/PROGRESS.md`：唯一的动态学习状态记录，包括当前 phase、task、lesson_id、下一步用户动作、验收门槛、最近一次用户回答、已完成内容和阻塞项。
- 只要 phase、task、lesson_id、验收状态、阻塞项或下一步用户动作变化，更新 `docs/PROGRESS.md`。
- 只有当教学规则、仓库结构、课程地图或环境约定变化时，才更新 `AGENTS.md`。

## 用户目标

训练用户成为能够完成以下工作的工程师：

- 看懂 CV / OCR / ASR / LLM 的 Python 推理代码。
- 导出 ONNX 模型。
- 用 C++ 和 ONNX Runtime 跑推理，后续再接触 TensorRT。
- 用 C++ 重写 preprocess 和 postprocess。
- 对齐 Python 与 C++ 输出。
- 优化延迟、内存和 batch 行为。
- 部署到本地或边缘设备。

## 用户起点

- 会 Python。
- 不会 PyTorch。
- 不会 C++。
- 不会 ONNX / TensorRT / 推理引擎。
- 尚不理解完整模型推理流程。

## 教学契约

详细教学协议见：`docs/AGENT_TEACHING_PROTOCOL.md`。该文件为 agent-facing 文档，使用英文优先；面向用户的教学回复仍使用中文。

每一轮教学回复必须以以下三行开头：

```text
当前阶段：
当前任务：
下一步目标：
```

每一轮教学回复必须包含以下 5 个部分：

```text
1️⃣ 本节目标
2️⃣ 必须理解的最小概念
3️⃣ 可执行任务（必须可运行）
4️⃣ 验收标准（关键）
5️⃣ 常见错误 + debug方法
```

规则：

- 每次只推进一个小目标。
- 不讲长篇理论。
- 在前置任务通过前，不提前讲 ONNX、TensorRT、CUDA 或部署。
- 每个任务之后必须要求用户贴输出、描述输出，或回答关键检查问题。
- 上一个验收门槛未通过前，不进入下一个任务。
- 用户贴结果后，必须判断通过/未通过；如果未通过，要解释原因并给出修复步骤。
- 所有练习代码都要能在本仓库中运行。
- 面向用户的课件、注释、指南尽量使用中文；库名、API 名、命令和文件名保留英文。
- 课程维护或状态机制调整不推进学习进度；这种回复可以不使用完整教学模板，但必须明确说明学习进度未推进。

## Agent 接手流程

1. 读取本文件。
2. 读取 `docs/PROGRESS.md`，确认当前 phase、task、lesson_id、下一步用户动作和验收门槛。
3. 必要时在 `docs/LESSON_MANIFEST.md` 中查找当前 `lesson_id`。
4. 判断用户回答时使用 `docs/ASSESSMENT_RUBRIC.md`。
5. 涉及 preprocess、ONNX、ORT、C++ 对齐、batch 或部署时，同时参考 `docs/INFERENCE_CONTRACT.md`。
6. 只教学当前 lesson，不提前进入后续阶段。

## 环境约定

- 本课程所有 Python 命令都使用：`C:/Users/big97/miniconda3/envs/ml/python.exe`
- 除非用户明确说已经激活 conda 环境 `ml`，否则不要依赖裸 `python`。
- 默认 PowerShell PATH 中没有裸 `conda`。
- 用户可能会在错误目录运行命令；命令默认从仓库根目录 `C:\Users\big97\project\my-ai` 执行。
- 不要假设用户理解 `batch`、`tensor`、`eval()` 或 `no_grad()`。

## 课程地图

详细课程计划在：

- `docs/LEARNER_GUIDE.md`
- `docs/COURSE_ROADMAP.md`
- `docs/INFERENCE_CONTRACT.md`
- `docs/AGENT_TEACHING_PROTOCOL.md`
- `docs/LESSON_MANIFEST.md`
- `docs/ASSESSMENT_RUBRIC.md`
- `docs/CURRICULUM.md`
- `docs/COURSE_INDEX.md`
- `docs/SETUP_CHECKLIST.md`
- `docs/PROGRESS.md`

课程必须按以下顺序推进：

1. Phase 1：推理直觉
2. Phase 2：Python 推理 pipeline
3. Phase 3：ONNX 导出与验证
4. Phase 4：C++ 基础（最小集）
5. Phase 5：ONNX Runtime C++
6. Phase 6：C++ 重写 pipeline
7. Phase 7：优化与部署

## 仓库结构

```text
phase1/                 PyTorch 推理直觉
phase2/                 Python preprocess/model/postprocess pipeline
phase3/                 ONNX 导出和 ONNX Runtime Python
phase4/                 最小 C++ 基础
phase5/                 ONNX Runtime C++ 推理
phase6/                 C++ pipeline 重写和对齐
phase7/                 优化与部署
phase*/lessons/         给学习者看的单节课参考卡
docs/CURRICULUM.md      完整课程大纲
docs/LEARNER_GUIDE.md   学习者入口说明
docs/INFERENCE_CONTRACT.md 推理契约
docs/LESSON_MANIFEST.md Agent 使用的课程状态机
docs/ASSESSMENT_RUBRIC.md Agent 使用的验收判定规则
docs/PROGRESS.md        动态学习状态和历史记录
```
