# 学习者手册

这门课不是普通理论课，而是一套和 agent 一起完成的工程训练。

你的目标不是记住所有名词，而是逐步学会：

- 看懂 Python 推理代码。
- 知道输入、预处理、模型、后处理各在哪里。
- 把 PyTorch 模型导出成 ONNX。
- 用 C++ 和 ONNX Runtime 跑同一个模型。
- 用 golden 文件证明 Python 和 C++ 输出一致。
- 在正确性通过后，再考虑延迟、内存和 batch。

## 你该怎么学

每次学习只做当前一小步。不要跳到后面的 ONNX、C++、TensorRT 或 CUDA。

你和 agent 的配合方式是：

1. agent 给你当前任务。
2. 你运行指定命令。
3. 你把输出贴回来，或者回答检查问题。
4. agent 判断通过或未通过。
5. 通过后，agent 更新进度，再进入下一课。

## 你应该主要看哪些文件

先看：

- `docs/COURSE_ROADMAP.md`：知道整门课的路线。
- `docs/INFERENCE_CONTRACT.md`：知道 raw input、model input、shape、dtype 和后处理规则必须一致。
- 当前 lesson card，例如 `phase1/lessons/01_first_inference.md`。

需要查环境时看：

- `docs/ENVIRONMENT.md`
- `docs/SETUP_CHECKLIST.md`

一般不需要你自己读：

- `AGENTS.md`
- `docs/AGENT_TEACHING_PROTOCOL.md`
- `docs/LESSON_MANIFEST.md`
- `docs/ASSESSMENT_RUBRIC.md`

这些主要给 agent 接力和判作业用。

## 每节课你要关注什么

每节课只关注 4 件事：

```text
我运行了什么？
我看到了什么输出？
这个输出说明了什么？
我能不能用自己的话解释？
```

如果你只是跑通命令，但不能解释输出，就还没有通过。

## 当前课程入口

当前学习进度以 `AGENTS.md` 为准。

现在的第一节参考卡：

- `phase1/lessons/01_first_inference.md`
