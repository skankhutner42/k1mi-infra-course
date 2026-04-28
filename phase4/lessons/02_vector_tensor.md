# Phase 4 / Task 2：用 vector 保存 tensor 数据

## 本节你要学会什么

C++ 里常用一维 `std::vector<float>` 保存 tensor 的连续数据。

重要区别：

```text
vector 保存数字
shape 需要我们另外记录
```

## 你要运行什么

通过 Task 1 后，编译并运行：

```powershell
cl /std:c++17 /EHsc phase4\02_vector_tensor.cpp /Fe:artifacts\phase4_vector_tensor.exe
.\artifacts\phase4_vector_tensor.exe
```

或使用 g++：

```powershell
g++ phase4/02_vector_tensor.cpp -std=c++17 -O2 -o artifacts/phase4_vector_tensor.exe
.\artifacts\phase4_vector_tensor.exe
```

## 你应该看到什么

关键输出：

```text
input size: 3
input values: 1 2 3
input shape: 1 3
```

## 你要理解什么

`std::vector<float>` 只是连续数字：

```text
[1.0, 2.0, 3.0]
```

它本身不知道这是 `(1, 3)` 还是 `(3,)`。
所以代码里用一个很小的 `TensorBuffer` 把两件事放在一起：

```text
data:  连续数字
shape: 维度信息
```

## 你需要回答的问题

```text
vector size 是什么？
vector 自己会不会保存 shape？
为什么 ONNX Runtime 需要 data 和 shape 两个东西？
```

## 通过标准

你能说明 vector 只保存数据，shape 是额外信息，并知道二者要一起传给推理引擎。
