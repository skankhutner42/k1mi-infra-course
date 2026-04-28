# Phase 4 / Task 4：用 C++ 写 postprocess

## 本节你要学会什么

把 Python 的 `argmax` 思路迁移到 C++。

输入是 logits，输出是：

```text
class_id
score
```

## 你要运行什么

通过 Task 3 后，编译并运行：

```powershell
cl /std:c++17 /EHsc phase4\04_postprocess.cpp /Fe:artifacts\phase4_postprocess.exe
.\artifacts\phase4_postprocess.exe
```

或使用 g++：

```powershell
g++ phase4/04_postprocess.cpp -std=c++17 -O2 -o artifacts/phase4_postprocess.exe
.\artifacts\phase4_postprocess.exe
```

## 你应该看到什么

关键输出：

```text
class_id:
score:
```

## 你要理解什么

C++ 版本手动循环找到最大值：

```text
最大值的下标 -> class_id
最大值本身 -> score
```

这里的 `score` 仍然是最大 logit，不是概率。C++ postprocess 必须和 Python 采用同一个定义。

## 你需要回答的问题

```text
class_id 是怎么得到的？
score 是哪个值？
score 是不是概率？
```

## 通过标准

你能说明 C++ postprocess 对应 Python 的 `torch.argmax`。
