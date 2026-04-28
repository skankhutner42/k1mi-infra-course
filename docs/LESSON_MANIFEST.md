# Lesson Manifest

This document is for agents. It is the machine-readable teaching map for the course.

How to use it:

1. Read `AGENTS.md` to identify the current lesson.
2. Find the matching `lesson_id` in this file.
3. Open `learner_card` when teaching the learner.
4. Use `pass_gate` plus `docs/ASSESSMENT_RUBRIC.md` to judge pass/fail.
5. After a pass, update `docs/PROGRESS.md` to `next_lesson`.

## Field Reference

```text
lesson_id: Stable lesson identifier.
phase: Course phase.
task: Current learning task.
learner_card: Chinese learner-facing lesson card.
run: Main command(s). For C++ lessons, use the MSVC/g++ commands in the learner card.
pass_gate: Minimum acceptance criteria.
next_lesson: Lesson to enter after passing this gate.
```

## Phase 1: Inference Intuition

### phase1_task1_first_inference

```yaml
phase: "Phase 1: Inference Intuition"
task: "Run the first minimal PyTorch inference and understand input/output shapes"
learner_card: "phase1/lessons/01_first_inference.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/01_first_inference.py"
pass_gate:
  - "Output contains: x shape: (1, 3)"
  - "Output contains: y shape: (1, 2)"
  - "Learner explains in Chinese that the first dimension is batch size."
  - "Learner explains in Chinese that the second dimension is the per-sample feature count or output count."
next_lesson: "phase1_task2_change_input"
```

### phase1_task2_change_input

```yaml
phase: "Phase 1: Inference Intuition"
task: "Change input values and observe output changes"
learner_card: "phase1/lessons/02_change_input.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/02_change_input.py"
pass_gate:
  - "Learner identifies the torch.tensor(...) line as the input source."
  - "Learner explains in Chinese that the same model usually produces different outputs for different inputs."
next_lesson: "phase1_task3_batch_size"
```

### phase1_task3_batch_size

```yaml
phase: "Phase 1: Inference Intuition"
task: "Change batch size from 1 to 2"
learner_card: "phase1/lessons/03_batch_size.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/03_batch_size.py"
pass_gate:
  - "Output contains: x shape: (2, 3)"
  - "Output contains: y shape: (2, 2)"
  - "Learner explains in Chinese that two input samples produce two output rows."
next_lesson: "phase1_task4_print_weights"
```

### phase1_task4_print_weights

```yaml
phase: "Phase 1: Inference Intuition"
task: "Print model weights and bias"
learner_card: "phase1/lessons/04_print_weights.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/04_print_weights.py"
pass_gate:
  - "Output contains: linear.weight shape: (2, 3)"
  - "Output contains: linear.bias shape: (2,)"
  - "Learner explains in Chinese that model parameters are also numeric tensors."
next_lesson: "phase2_task1_pipeline_functions"
```

## Phase 2: Python Inference Pipeline

### phase2_task1_pipeline_functions

```yaml
phase: "Phase 2: Python Inference Pipeline"
task: "Split inference into preprocess / run_model / postprocess"
learner_card: "phase2/lessons/01_pipeline_functions.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/01_pipeline_functions.py"
pass_gate:
  - "Learner points to the preprocess, run_model, and postprocess functions."
  - "Learner explains each function's input and output in Chinese."
  - "Learner explains that preprocess converts raw_input [10, 20, 30] into model input [1, 2, 3]."
next_lesson: "phase2_task2_tiny_classifier"
```

### phase2_task2_tiny_classifier

```yaml
phase: "Phase 2: Python Inference Pipeline"
task: "Interpret model output as classification logits"
learner_card: "phase2/lessons/02_tiny_classifier.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/02_tiny_classifier.py"
pass_gate:
  - "Output contains logits and result."
  - "Learner explains in Chinese that class_id comes from the index of the largest logit."
  - "Learner explains in Chinese that score is the largest logit value."
  - "Learner explains in Chinese that score is not a probability."
next_lesson: "phase2_task3_debug_boundaries"
```

### phase2_task3_debug_boundaries

```yaml
phase: "Phase 2: Python Inference Pipeline"
task: "Print pipeline boundary values"
learner_card: "phase2/lessons/03_debug_boundaries.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/03_debug_boundaries.py"
pass_gate:
  - "Output contains raw input, after preprocess, after model, and after postprocess."
  - "Learner distinguishes raw input, preprocessed tensor, logits, and result."
next_lesson: "phase2_task4_save_golden"
```

### phase2_task4_save_golden

```yaml
phase: "Phase 2: Python Inference Pipeline"
task: "Save Python golden outputs"
learner_card: "phase2/lessons/04_save_golden.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/04_save_golden.py"
pass_gate:
  - "artifacts/tiny_classifier_golden.json is generated."
  - "artifacts/tiny_classifier_golden.txt is generated."
  - "Golden output contains the inference contract fields."
  - "Learner explains in Chinese that the golden file is used for Python/C++ boundary-by-boundary alignment."
next_lesson: "phase3_task1_export_onnx"
```

## Phase 3: ONNX Export and Validation

### phase3_task1_export_onnx

```yaml
phase: "Phase 3: ONNX Export and Validation"
task: "Export the model to ONNX"
learner_card: "phase3/lessons/01_export_onnx.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/01_export_onnx.py"
pass_gate:
  - "artifacts/tiny_classifier.onnx is generated."
  - "Learner explains input name, output name, input dtype, and example_input shape."
  - "Learner explains that example_input is the preprocessed model input, not raw_input."
next_lesson: "phase3_task2_inspect_onnx"
```

### phase3_task2_inspect_onnx

```yaml
phase: "Phase 3: ONNX Export and Validation"
task: "Inspect ONNX input/output metadata"
learner_card: "phase3/lessons/02_inspect_onnx.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/02_inspect_onnx.py"
pass_gate:
  - "Input name is input and shape is [1, 3]."
  - "Output name is logits and shape is [1, 2]."
next_lesson: "phase3_task3_run_ort"
```

### phase3_task3_run_ort

```yaml
phase: "Phase 3: ONNX Export and Validation"
task: "Run inference with ONNX Runtime Python"
learner_card: "phase3/lessons/03_run_ort.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/03_run_ort.py"
pass_gate:
  - "Output contains: x shape: (1, 3)"
  - "Output contains: logits shape: (1, 2)"
  - "Learner explains in Chinese that this step does not execute PyTorch model(x)."
  - "Learner explains in Chinese that ONNX Runtime receives the preprocessed model input."
next_lesson: "phase3_task4_compare_pytorch_onnx"
```

### phase3_task4_compare_pytorch_onnx

```yaml
phase: "Phase 3: ONNX Export and Validation"
task: "Compare PyTorch and ONNX Runtime outputs"
learner_card: "phase3/lessons/04_compare_pytorch_onnx.md"
run:
  - "& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/04_compare_pytorch_onnx.py"
pass_gate:
  - "Output contains PASS."
  - "max_abs_diff <= 1e-5."
  - "Learner explains in Chinese why numeric output comparison is required."
next_lesson: "phase4_task1_hello"
```

## Phase 4: Minimal C++ Foundations

### phase4_task1_hello

```yaml
phase: "Phase 4: Minimal C++ Foundations"
task: "Compile and run the minimal C++ program"
learner_card: "phase4/lessons/01_hello.md"
run:
  - "See learner card; choose the MSVC or g++ command based on the available toolchain."
pass_gate:
  - "Program prints: hello from C++ inference course"
next_lesson: "phase4_task2_vector_tensor"
```

### phase4_task2_vector_tensor

```yaml
phase: "Phase 4: Minimal C++ Foundations"
task: "Use std::vector<float> to store tensor data"
learner_card: "phase4/lessons/02_vector_tensor.md"
run:
  - "See learner card; choose the MSVC or g++ command based on the available toolchain."
pass_gate:
  - "Output contains: input size: 3"
  - "Output contains: input shape: 1 3"
  - "Learner explains in Chinese that vector stores data, while shape must be tracked separately."
next_lesson: "phase4_task3_preprocess"
```

### phase4_task3_preprocess

```yaml
phase: "Phase 4: Minimal C++ Foundations"
task: "Implement preprocess in C++"
learner_card: "phase4/lessons/03_preprocess.md"
run:
  - "See learner card; choose the MSVC or g++ command based on the available toolchain."
pass_gate:
  - "Output contains: tensor size: 3"
  - "Output contains normalized tensor values 1 2 3."
  - "Learner explains the input, normalization rule, and output of the C++ preprocess function."
next_lesson: "phase4_task4_postprocess"
```

### phase4_task4_postprocess

```yaml
phase: "Phase 4: Minimal C++ Foundations"
task: "Implement postprocess in C++"
learner_card: "phase4/lessons/04_postprocess.md"
run:
  - "See learner card; choose the MSVC or g++ command based on the available toolchain."
pass_gate:
  - "Output contains class_id and score."
  - "Learner explains in Chinese that the C++ loop implements the same idea as Python argmax."
next_lesson: "phase4_task5_read_golden"
```

### phase4_task5_read_golden

```yaml
phase: "Phase 4: Minimal C++ Foundations"
task: "Read the Python golden file from C++"
learner_card: "phase4/lessons/05_read_golden.md"
run:
  - "See learner card; choose the MSVC or g++ command based on the available toolchain."
pass_gate:
  - "Output contains: raw_input size: 3"
  - "Learner explains in Chinese that C++ will use the same Python golden input for alignment."
next_lesson: "phase5_task1_prepare_onnxruntime"
```

## Phase 5: ONNX Runtime C++

### phase5_task1_prepare_onnxruntime

```yaml
phase: "Phase 5: ONNX Runtime C++"
task: "Locate ONNX Runtime C++ paths"
learner_card: "phase5/lessons/01_prepare_onnxruntime.md"
run:
  - "No fixed command. Ask the learner to locate onnxruntime_ROOT/include/lib/bin."
pass_gate:
  - "Learner provides explicit include, lib, and bin paths."
next_lesson: "phase5_task2_build_minimal_ort"
```

### phase5_task2_build_minimal_ort

```yaml
phase: "Phase 5: ONNX Runtime C++"
task: "Build the minimal ONNX Runtime C++ program"
learner_card: "phase5/lessons/02_build_minimal_ort.md"
run:
  - "cmake -S phase5 -B build/phase5 -Donnxruntime_ROOT=\"C:/path/to/onnxruntime\""
  - "cmake --build build/phase5 --config Release"
pass_gate:
  - "Build succeeds and ort_fixed_input.exe is generated."
next_lesson: "phase5_task3_run_fixed_input"
```

### phase5_task3_run_fixed_input

```yaml
phase: "Phase 5: ONNX Runtime C++"
task: "Feed fixed input from C++ and print output"
learner_card: "phase5/lessons/03_run_fixed_input.md"
run:
  - ".\\build\\phase5\\Release\\ort_fixed_input.exe"
pass_gate:
  - "Program prints: output shape: 1 2"
  - "Program prints output values."
  - "Learner explains in Chinese that C++ input_data is the preprocessed model input."
next_lesson: "phase5_task4_compare_cpp_python"
```

### phase5_task4_compare_cpp_python

```yaml
phase: "Phase 5: ONNX Runtime C++"
task: "Compare C++ ORT and Python ORT outputs"
learner_card: "phase5/lessons/04_compare_cpp_python.md"
run:
  - "Compare Python ONNX Runtime logits and C++ ONNX Runtime logits using the same preprocessed model input."
pass_gate:
  - "Report contains max_abs_diff."
  - "Outputs match within tolerance."
next_lesson: "phase6_task1_preprocess_alignment"
```

## Phase 6: Rewrite the Pipeline in C++

### phase6_task1_preprocess_alignment

```yaml
phase: "Phase 6: Rewrite the Pipeline in C++"
task: "Align C++ preprocess"
learner_card: "phase6/lessons/01_preprocess_alignment.md"
run:
  - "cmake -S phase6 -B build/phase6"
  - "cmake --build build/phase6 --config Release"
  - ".\\build\\phase6\\Release\\phase6_alignment.exe"
pass_gate:
  - "Output contains raw_input_match."
  - "preprocess_max_abs_diff is near 0."
next_lesson: "phase6_task2_postprocess_alignment"
```

### phase6_task2_postprocess_alignment

```yaml
phase: "Phase 6: Rewrite the Pipeline in C++"
task: "Align C++ postprocess"
learner_card: "phase6/lessons/02_postprocess_alignment.md"
run:
  - ".\\build\\phase6\\Release\\phase6_alignment.exe"
pass_gate:
  - "class_id_match is PASS."
  - "score_abs_diff is within tolerance."
next_lesson: "phase6_task3_end_to_end_pipeline"
```

### phase6_task3_end_to_end_pipeline

```yaml
phase: "Phase 6: Rewrite the Pipeline in C++"
task: "Connect ONNX Runtime C++ and run the end-to-end pipeline"
learner_card: "phase6/lessons/03_end_to_end_pipeline.md"
run:
  - "Integrate Phase 5 ORT inference into the Phase 6 pipeline, then run the alignment program."
pass_gate:
  - "raw input, preprocess, logits, and postprocess all align."
next_lesson: "phase6_task4_alignment_report"
```

### phase6_task4_alignment_report

```yaml
phase: "Phase 6: Rewrite the Pipeline in C++"
task: "Produce a stable alignment report"
learner_card: "phase6/lessons/04_alignment_report.md"
run:
  - "Run the end-to-end C++ pipeline alignment program."
pass_gate:
  - "Report contains raw_input_match, preprocess_max_abs_diff, logits_max_abs_diff, class_id_match, score_abs_diff, and final_pass."
  - "final_pass is PASS."
next_lesson: "phase7_task1_timing"
```

## Phase 7: Optimization and Deployment

### phase7_task1_timing

```yaml
phase: "Phase 7: Optimization and Deployment"
task: "Add stage timing"
learner_card: "phase7/lessons/01_timing.md"
run:
  - "cmake -S phase7 -B build/phase7"
  - "cmake --build build/phase7 --config Release"
  - ".\\build\\phase7\\Release\\phase7_baseline_timing.exe"
pass_gate:
  - "Output contains preprocess_ms, inference_ms, postprocess_ms, and total_ms."
next_lesson: "phase7_task2_reuse_buffer"
```

### phase7_task2_reuse_buffer

```yaml
phase: "Phase 7: Optimization and Deployment"
task: "Reuse buffers and reduce hot-path allocations"
learner_card: "phase7/lessons/02_reuse_buffer.md"
run:
  - "Identify reusable buffers in the already-aligned pipeline."
pass_gate:
  - "Unnecessary allocations are reduced."
  - "Alignment report still passes."
next_lesson: "phase7_task3_batch_size"
```

### phase7_task3_batch_size

```yaml
phase: "Phase 7: Optimization and Deployment"
task: "Measure how batch size affects latency and throughput"
learner_card: "phase7/lessons/03_batch_size.md"
run:
  - "Run the same pipeline with different batch sizes and record total_ms / avg_ms_per_sample."
pass_gate:
  - "Learner explains the latency/throughput tradeoff."
  - "Learner explains that batch behavior is constrained by the ONNX input shape."
next_lesson: "phase7_task4_tensorrt_when"
```

### phase7_task4_tensorrt_when

```yaml
phase: "Phase 7: Optimization and Deployment"
task: "Decide when TensorRT is worth introducing"
learner_card: "phase7/lessons/04_tensorrt_when.md"
run:
  - "No command. Make the decision from the completed baseline and target hardware."
pass_gate:
  - "Learner explains TensorRT prerequisites and suitable use cases."
next_lesson: "phase7_task5_package_cli"
```

### phase7_task5_package_cli

```yaml
phase: "Phase 7: Optimization and Deployment"
task: "Package a local inference CLI"
learner_card: "phase7/lessons/05_package_cli.md"
run:
  - "Run the final CLI for raw input -> result end-to-end inference."
pass_gate:
  - "One command runs the full end-to-end inference."
  - "Output contains class_id, score, and total_ms."
next_lesson: "course_complete"
```
