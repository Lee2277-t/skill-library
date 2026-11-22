# 08 · AirLLM：低显存模型实验

- 来源：[lyogavin/airllm](https://github.com/lyogavin/airllm)
- 核对：2026-10-26，上游 README；本地未安装、未运行。
- 类型：Python 模型推理库。C 档：硬件、模型和速度要求明确后再评估。

## 解决什么问题

通过模型分层加载降低显存需求。显存减少不等于模型文件、系统内存或延迟需求也减少；本库普通应用开发无需预先接入。

## 如何接入

在独立 Python 环境安装上游包：

```powershell
python -m pip install airllm
```

推理入口为 `from airllm import AutoModel` 和 `AutoModel.from_pretrained(...)`。按实际模型核对 PyTorch、transformers、CUDA 与模型授权；首次拆分权重需要额外磁盘空间。不要直接下载上游最大模型作为首次验收。

## 可复制调用

> 评估 AirLLM 是否适合本机的离线推理任务。先检查 GPU、内存、磁盘和目标延迟，再选兼容的小模型实测，记录模型加载时间、显存峰值和生成速度，给出是否接入的结论。

## 建议验收

成功输出一次推理结果，并记录完整环境、模型版本、资源占用与延迟。上游演示数字不能作为本机性能保证；无法运行时只交评估清单。
