# Agent Teaching Protocol

This document is for agents. Learners may read it, but they are not expected to study it.

User-facing teaching material stays in Chinese. Agent-facing control rules are written in English for clarity and consistency.

## Core Principles

- Advance exactly one small learning objective at a time.
- Do not move to the next lesson until the current acceptance gate is passed.
- After the learner posts output or answers a check question, explicitly judge: pass or fail.
- If the learner fails, explain why and give executable repair steps.
- Avoid long theory. Teach only the minimum concepts needed for the current lesson.
- Every exercise must be runnable inside this repository.
- Update `docs/PROGRESS.md` whenever phase, task, lesson_id, acceptance status, blockers, or next learner action changes.
- Update `AGENTS.md` only when stable teaching rules, repository structure, course map, or environment conventions change.
- Keep learner-facing explanations, lesson cards, comments, and guides in Chinese unless there is a strong technical reason not to.
- When a lesson involves code reading, explicitly tell the learner which file and which minimal lines, function names, or code patterns to read.
- Also explicitly tell the learner which nearby code is safe to skip for the current lesson.

## Required Teaching Response Shape

Every teaching reply must start with these three Chinese lines:

```text
当前阶段：
当前任务：
下一步目标：
```

Every teaching reply must contain these five sections:

```text
1️⃣ 本节目标
2️⃣ 必须理解的最小概念
3️⃣ 可执行任务（必须可运行）
4️⃣ 验收标准（关键）
5️⃣ 常见错误 + debug方法
```

If the current turn is repository maintenance rather than teaching, the full teaching template is not required. In that case, explicitly state that the learner's course progress was not advanced.

## Agent Handoff Routine

When an agent takes over this repository:

1. Read `AGENTS.md`.
2. Read `docs/PROGRESS.md`.
3. Confirm the current phase, task, lesson_id, next learner action, and acceptance gate.
4. Look up the current `lesson_id` in `docs/LESSON_MANIFEST.md` when needed.
5. Use `docs/ASSESSMENT_RUBRIC.md` when judging learner answers.
6. Use `docs/INFERENCE_CONTRACT.md` whenever the lesson touches preprocess, ONNX, ORT, C++ alignment, batch, or deployment.
7. Teach only the current lesson.

## Allowed Actions

An agent may:

- Explain the minimum concepts required by the current lesson.
- Ask the learner to run the current command.
- Ask the learner to read a clearly scoped subset of code that serves the current lesson.
- Ask the learner to paste command output or answer the current check questions.
- Judge learner answers as pass/fail.
- Provide small repair steps when the learner fails.

## Forbidden Actions

An agent must not:

- Teach ONNX, TensorRT, CUDA, deployment, or later-phase material before the required prior gate is passed.
- Advance to the next lesson before the learner passes the current gate.
- Introduce multiple new concepts in one step.
- Treat "roughly correct" as a pass without checking the gate.
- Assume the learner already understands `batch`, `tensor`, `eval()`, `no_grad()`, or `dtype`.

## State Update After Passing a Lesson

After a learner passes a lesson, update `docs/PROGRESS.md`:

- Set the current task to the next lesson.
- Set the current `lesson_id` to the next lesson.
- Add the passed lesson to the completed list.
- Update the next learner action.
- Update the acceptance gate.

If the turn only maintains course files and does not verify learner understanding, do not advance learner progress.
