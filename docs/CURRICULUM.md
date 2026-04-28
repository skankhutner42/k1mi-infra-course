# AI 推理工程课程大纲

本课程以执行为先。每个任务结束后，都必须通过验收门槛才能继续。

## 环境

所有 Python 任务都使用这个解释器：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe'
```

示例：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/01_first_inference.py
```

不要假设裸 `python` 或裸 `conda` 指向正确环境。

## Phase 1：推理直觉

目标：理解模型就是一个函数：输入 tensor -> 输出 tensor。

任务：

1. 跑通最小 PyTorch 推理模型。
   - 文件：`phase1/01_first_inference.py`
   - 概念：tensor、shape、batch、`model(x)`
   - 验收：看到 `x shape: (1, 3)` 和 `y shape: (1, 2)`

2. 修改输入值并观察输出变化。
   - 概念：同一个模型，不同输入会得到不同输出
   - 验收：能解释哪一行改了输入

3. 把 batch size 从 1 改成 2。
   - 概念：shape 的第一个维度是 batch
   - 验收：看到输入 shape `(2, 3)` 和输出 shape `(2, 2)`

4. 打印模型权重。
   - 概念：模型参数也是数字
   - 验收：能指出 weight shape 和 bias shape

退出标准：

- 学习者能说出：“模型接收 tensor 输入，返回 tensor 输出。”
- 学习者能读懂 `(batch, features)` 这种简单 2D shape。

## Phase 2：Python 推理 Pipeline

目标：拆解完整流程：input -> preprocess -> model -> postprocess。

任务：

1. 把 Phase 1 脚本拆成三个函数：
   - `preprocess(raw_input)`
   - `run_model(tensor)`
   - `postprocess(output)`
   - preprocess 不再只是复制数据，而是执行固定归一化：`raw_input / 10.0`

2. 做一个微型分类例子。
   - 输入：数字列表
   - 输出：class id 和 score
   - 概念：logits、argmax、score
   - 验收：知道 score 是最大 logit，不是概率

3. 在每个边界加 debug 打印。
   - 验收：能指出进模型前和出模型后的 shape

4. 保存 Python golden 输出。
   - 验收：golden 文件包含 inference contract、输入、预处理值、原始输出、最终结果

退出标准：

- 学习者能在 Python 脚本里定位 preprocess、模型执行、postprocess。
- 学习者能区分 raw input 和 preprocessed model input。
- 学习者能生成 golden 输出文件，供后续 C++ 对齐。

## Phase 3：ONNX 导出与验证

目标：Python -> ONNX -> ONNX Runtime Python。

注意：ONNX 模型输入是 preprocess 后的 model input，不是业务 raw input。

任务：

1. 把微型 PyTorch 模型导出为 ONNX。
   - 概念：静态输入 shape、输入名、输出名
   - 验收：`.onnx` 文件存在

2. 查看 ONNX 输入/输出元信息。
   - 验收：能打印模型输入 shape 和输出 shape

3. 用 ONNX Runtime Python 跑推理。
   - 验收：ONNX Runtime 输出 shape 与 PyTorch 输出 shape 一致

4. 数值比较 PyTorch 与 ONNX 输出。
   - 概念：绝对误差、容差
   - 验收：最大绝对误差小于指定容差，例如 `1e-5`

退出标准：

- 学习者能导出 ONNX 模型。
- 学习者能证明同一输入下 ONNX Runtime Python 与 PyTorch 输出一致。

## Phase 4：C++ 基础（最小集）

目标：只学推理代码必需的 C++。

任务：

1. 编译并运行 C++ hello-world CLI。
   - 验收：可执行程序能从终端运行

2. 使用 `std::vector<float>` 作为 tensor 数据存储。
   - 验收：能打印 data size、values 和 shape

3. 写 C++ preprocess 函数。
   - 输入：原始数字
   - 输出：`std::vector<float>`
   - 规则：与 Python 一致，除以 `10.0`

4. 写 C++ postprocess 函数。
   - 输入：输出 vector
   - 输出：最大值下标和最大值

5. 读取 Python 生成的 golden 文件。
   - 验收：C++ 能读到 Python 使用的同一份输入

退出标准：

- 学习者能编译、运行、debug 小型 C++ 推理形状程序。
- 学习者理解 vector size、内存布局和函数边界。

## Phase 5：ONNX Runtime C++

目标：用 C++ 运行 ONNX 模型。

任务：

1. 安装或定位 ONNX Runtime C++ 包。
   - 验收：明确 headers、library、dll/bin 路径

2. 构建最小 C++ ONNX Runtime 程序。
   - 概念：session、输入名、输出名
   - 验收：可执行程序能成功加载模型

3. 从 C++ 喂固定输入 tensor。
   - 验收：成功打印输出 shape 和输出值

4. 对比 C++ ONNX Runtime 与 Python ONNX Runtime 输出。
   - 验收：最大绝对误差小于容差

退出标准：

- 学习者能用 C++ 跑 ONNX 推理。
- 学习者能诊断基本 runtime、shape、库路径错误。

## Phase 6：C++ 重写 Pipeline

目标：用 C++ 重建 Python pipeline，并对齐最终输出。

任务：

1. 把 Python preprocess 迁移到 C++。
   - 验收：C++ 预处理值与 Python golden 值一致

2. 把 Python postprocess 迁移到 C++。
   - 验收：最终 class id / score 与 Python golden 输出一致

3. 构建端到端 C++ pipeline：
   - raw input -> preprocess -> ONNX Runtime -> postprocess

4. 增加对齐报告。
   - 验收：报告打印 Python vs C++ 差异
   - 固定字段：`raw_input_match`、`preprocess_max_abs_diff`、`logits_max_abs_diff`、`class_id_match`、`score_abs_diff`、`final_pass`

退出标准：

- 学习者能在 Python 之外重写并验证推理 pipeline。
- 学习者理解常见不一致问题出现在哪里。

## Phase 7：优化与部署

目标：优化延迟、内存、batch 行为，并形成可部署形态。

任务：

1. 给 preprocess、inference、postprocess 加计时。
   - 验收：打印每阶段延迟

2. 复用内存 buffer。
   - 验收：热路径避免不必要的每请求分配

3. 测试 batch size 变化。
   - 验收：能解释延迟和吞吐的取舍

4. 在 ONNX Runtime 稳定后再概念性引入 TensorRT。
   - 验收：能从瓶颈、硬件、算子支持、延迟/吞吐目标判断 TensorRT 是否值得引入

5. 打包本地 CLI 推理程序。
   - 验收：一个命令跑完整端到端推理

退出标准：

- 学习者能推理生产推理系统里的性能取舍。
- 学习者能构建一个小型本地或边缘推理程序。

## 给未来 Agent 的教学备注

- 永远优先给可运行代码，而不是口头解释。
- 每节课控制在 30 分钟以内。
- 每个 phase 产物都应该被后续 phase 复用。
- 先用小型确定性模型；在 toy model 完成 Python/C++ 对齐前，不要引入真实 CV/OCR/ASR/LLM 模型。
- ONNX Runtime C++ 对齐完成前，不要引入 TensorRT。
- 学习者能正确测 CPU 延迟前，不要引入 CUDA。
- 当学习者说“继续”时，先读 `AGENTS.md`，检查当前验收门槛，再继续。
