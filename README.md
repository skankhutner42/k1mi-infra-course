# AI 推理工程课程

这个仓库是一套动手型课件，用来训练你把 Python 推理代码迁移成生产级 C++ 推理代码。

本课程默认由 agent 陪你学习。你不需要独自读完整教材，而是每次完成一个可运行的小任务。

学习者建议先读：

1. `docs/LEARNER_GUIDE.md`：了解怎么和 agent 配合学习。
2. `docs/COURSE_ROADMAP.md`：了解完整课程路线。
3. `docs/INFERENCE_CONTRACT.md`：理解后续 Python / ONNX / C++ 必须一致的推理契约。
4. 当前 lesson card：例如 `phase1/lessons/01_first_inference.md`。

agent 接手时必须先读：

1. `AGENTS.md`：确认当前阶段、任务和验收门槛。
2. `docs/AGENT_TEACHING_PROTOCOL.md`：确认教学协议。
3. `docs/LESSON_MANIFEST.md` 和 `docs/ASSESSMENT_RUBRIC.md`：确认当前课怎么教、怎么判定通过。

默认 Python 解释器：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe'
```

当前第一节可运行课程：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/01_first_inference.py
```

重要规则：

- 虽然后续课程文件已经提前生成，但学习时仍然必须一次只通过一个验收门槛。
- 用户看 lesson card，agent 按 manifest 和 rubric 教学。
