# 🎯 CV Drill — 计算机视觉 Python 编程练习教练

一个为 AI Agent 设计的 **Skill**，通过出题 → 答题 → 验证 → 纠错 → 记忆的全流程闭环，帮助用户扎实掌握计算机视觉（CV）开发中最常用的 **List / Dict / NumPy / Tensor** 操作。

> **核心理念**：所有题目 100% 基于 CV 真实业务场景，绝不出脱离实际的纯数学题或纯算法题。

---

## ✨ 功能特性

### 🧠 智能记忆系统

- 自动追踪 **40 个知识点** 的掌握度（1-5 分），每次练习后实时更新
- 记录出题历史，避免重复出题，保持练习新鲜感
- 基于掌握度数据，优先出薄弱知识点的题目，实现针对性训练

### 📊 四阶段递进体系

| 阶段 | 名称 | 核心内容 | 知识点数 |
|:----:|:----:|---------|:-------:|
| Stage 1 | **数据预处理** | List 路径收集、Dict 标签映射、NumPy 图像读取与归一化、数组堆叠与切片 | 10 |
| Stage 2 | **模型前置变换** | NumPy→Tensor 转换、维度重排 (Permute)、Resize、Normalize、Padding、数据增强 | 10 |
| Stage 3 | **模型内/推理层** | 布尔索引与 Mask、维度归约、Batch 运算、View/Reshape、广播规则、矩阵运算 | 10 |
| Stage 4 | **后处理与可视化** | detach→NumPy、坐标格式转换、NMS、热力图叠加、bbox 绘制、结果序列化 | 10 |

**阶段解锁规则**：当前阶段 ≥ 70% 知识点掌握度达 4.0 后，自动解锁下一阶段，确保循序渐进。

### 🔄 两种运行模式

#### 出题模式（默认）

Agent 根据记忆中的掌握度状态，智能选取知识点并构造 CV 场景题目。出题后等待用户作答，然后给出详细评价和反馈。

#### 错题回顾模式

从历史记录中筛选答错或掌握不牢的题目，按阶段分组展示错误摘要，支持针对薄弱点重新出一道相似变体题。

### 📝 全面的评价反馈

每次答题后，Agent 会提供：

| 反馈项 | 说明 |
|-------|------|
| ✅/❌ **判定** | 正确与否 + 一句话总结 |
| 🔍 **代码复核** | 逐步分析用户代码的对错 |
| 🧠 **底层原理** | 解释操作在内存中如何发生（如 view vs reshape、stride 机制） |
| 💡 **更优方案** | 给出更 Pythonic / 高效的 API 建议（技术负债提醒） |
| 📊 **掌握度变化** | 告知当前知识点的掌握度变化情况 |

### 🎛️ 动态难度调节

- **掌握度 < 3.0**：出基础题 + 给出 API 提示
- **掌握度 3.0-3.9**：出标准难度题 + 方向性提示
- **掌握度 4.0-4.9**：出进阶题，不给提示
- **掌握度 = 5.0**：通过「变量扰动」增加难度（升维、禁用特定函数、边界条件等）

---

## 📁 目录结构

```
cv-drill/
├── SKILL.md                          # Agent 主指令文件（核心）
├── README.md                         # 本文件
├── .learnings/                       # 💾 记忆存储（自动更新）
│   ├── mastery.json                  #   掌握度数据（40 个知识点）
│   └── history.json                  #   出题历史记录
├── references/                       # 📚 Agent 参考资料
│   ├── knowledge_map.md              #   知识图谱（API 映射 + 常见错误）
│   └── question_template.md          #   统一出题格式模板
└── scripts/                          # 🔧 辅助工具
    └── verify.py                     #   代码验证脚本
```

---

## 🚀 使用方法

### 前置条件

- 将 `cv-drill/` 目录放置在 Agent 可访问的 Skill 路径下
- 确保 Agent 配置中包含此 Skill 的路径

### 触发方式

在与 Agent 的对话中使用以下任意方式触发：

#### 开始练习（出题模式）

```
来一道题
出道题
练习一下
刷一道
开始训练
```

Agent 会自动读取你的掌握度状态，选择最适合的知识点出题。

#### 回顾错题

```
回顾错题
复习一下
看看哪里错了
```

Agent 会展示你历史上答错或掌握不牢的题目摘要，并询问是否要针对某个薄弱点重练。

### 答题方式

用户可以通过以下两种方式提交答案：

1. **直接在对话中写代码**：适合简短的代码片段
2. **上传代码文件**：适合较长的完整代码

### 练习流程示例

```
👤 用户：来一道题

🤖 Agent：
## 🎯 CV 编程练习 — 数据预处理

**场景**：
你正在开发一个行人重识别 (ReID) 模型的数据加载模块...

**已知条件**：
...

**你的任务**：
1. ...
2. ...

⏱ 涉及知识点：np_stack_concat
📊 当前掌握度：2.0 / 5.0

---

👤 用户：
​```python
batch = np.stack(images, axis=0)
subset = batch[[0, 2, 5]]
​```

🤖 Agent：
## 📋 评价结果

✅ **正确！** 你成功完成了 batch 堆叠和子集提取。

### 🔍 代码复核
使用 `np.stack` 在 axis=0 创建新维度是正确的做法...

### 🧠 底层原理
`np.stack` 会创建一个新的维度并沿该维度堆叠数组...

### 📊 掌握度
`np_stack_concat`: 2.0 → 2.5 ⬆️
```

---

## 📖 知识点全览

### Stage 1 — 数据预处理

| 知识点 | 核心 API |
|-------|---------|
| 列表推导与过滤 | list comprehension, `filter`, `str.endswith` |
| zip / enumerate / map | `zip`, `enumerate`, `map`, 解包 |
| Dict 标签映射 | `dict comprehension`, `defaultdict`, `json.load` |
| 文件路径批量操作 | `glob.glob`, `pathlib.Path`, `os.path.join` |
| 图像读取与归一化 | `cv2.imread`, `np.float32`, `/255.0` |
| dtype 与通道转换 | `astype`, `cv2.cvtColor`, BGR↔RGB |
| 数组堆叠与拼接 | `np.stack`, `np.concatenate`, `axis` |
| 索引与切片 | 切片, fancy indexing, `np.where` |
| Shape 操作 | `reshape`, `flatten`, `expand_dims`, `squeeze` |
| 数据集划分 | `train_test_split`, shuffle, 随机种子 |

### Stage 2 — 模型前置变换

| 知识点 | 核心 API |
|-------|---------|
| NumPy 转 Tensor | `torch.from_numpy`, `.float()` |
| 维度重排 | `permute`, `transpose`, HWC↔CHW |
| 维度增减 | `unsqueeze`, `squeeze` |
| Tensor 缩放 | `F.interpolate`, `transforms.Resize` |
| 标准化变换 | `transforms.Normalize`, ImageNet 均值方差 |
| 边缘填充 | `F.pad`, letterbox 缩放 |
| dtype 与设备管理 | `.half()`, `.to(device)`, `.cuda()` |
| 数据增强 Transform | `transforms.Compose`, `RandomCrop`, `ColorJitter` |
| 内存连续性 | `.clone()`, `.contiguous()`, 内存布局 |
| Batch 组装 | `torch.stack`, `collate_fn`, `DataLoader` |

### Stage 3 — 模型内/推理层

| 知识点 | 核心 API |
|-------|---------|
| 布尔索引与 Mask | `tensor[mask]`, `torch.where`, `masked_select` |
| 维度归约 | `sum(dim=)`, `mean(dim=)`, `keepdim` |
| Batch 维度运算 | `expand`, `torch.bmm`, batch 广播 |
| Softmax / Argmax | `F.softmax`, `torch.argmax`, `torch.topk` |
| View vs Reshape | `.view()`, `.reshape()`, contiguous 要求 |
| 拼接与拆分 | `torch.cat`, `torch.split`, `torch.chunk` |
| 广播规则 | 自动广播, shape 对齐, `expand` |
| 推理上下文 | `torch.no_grad()`, `inference_mode()` |
| 矩阵运算 | `torch.einsum`, `torch.matmul`, `@` |
| 高级索引 | `torch.gather`, `torch.scatter`, `index_select` |

### Stage 4 — 后处理与可视化

| 知识点 | 核心 API |
|-------|---------|
| 脱离计算图 | `.detach()`, `.cpu()`, `.numpy()` |
| 预测结果后处理 | `.squeeze()`, `torch.clamp`, 坐标还原 |
| 坐标格式转换 | cxcywh↔xyxy↔xywh, letterbox 逆变换 |
| NMS 后处理 | `torchvision.ops.nms`, `batched_nms` |
| 色彩空间转换 | `cv2.cvtColor`, BGR/RGB/HSV/Gray |
| 热力图可视化 | `cv2.applyColorMap`, `cv2.addWeighted` |
| CV 绘制标注 | `cv2.rectangle`, `cv2.putText`, `cv2.circle` |
| 多图拼接展示 | `np.concatenate`, `plt.subplot`, 网格拼图 |
| 结果序列化 | `json.dump`, COCO format, CSV 输出 |
| 图像保存与导出 | `cv2.imwrite`, `plt.savefig`, 视频写入 |

---

## ⚙️ 记忆机制详解

### 掌握度评分规则

| 用户表现 | 掌握度变化 |
|---------|-----------|
| 完全正确（得分 ≥ 4） | +0.5（上限 5.0） |
| 基本正确但有瑕疵（得分 = 3） | +0.2 |
| 答错（得分 ≤ 2） | -0.3（下限 0.0），记录错误摘要 |

### mastery.json 结构

```json
{
  "stage1_pre_processing": {
    "list_comprehension": {
      "score": 3.5,
      "attempts": 4,
      "last_error": null
    },
    "np_stack_concat": {
      "score": 2.0,
      "attempts": 2,
      "last_error": "混淆了 axis=0 和 axis=1"
    }
  }
}
```

### history.json 结构

```json
{
  "records": [
    {
      "id": "20260321_001",
      "timestamp": "2026-03-21T21:30:00",
      "stage": "stage1_pre_processing",
      "knowledge_point": "np_stack_concat",
      "difficulty": 2,
      "user_score": 3,
      "error_summary": "混淆了 axis=0 和 axis=1",
      "status": "answered"
    }
  ]
}
```

---

## 🔧 辅助验证脚本

`scripts/verify.py` 用于在 Agent 对用户代码的正确性拿不准时，实际运行代码并验证输出。

```bash
# 直接传入代码字符串
python scripts/verify.py \
  --code "import numpy as np; result = np.stack([np.ones((3,3)), np.zeros((3,3))], axis=0)" \
  --test "assert result.shape == (2, 3, 3)"

# 从文件读取代码
python scripts/verify.py \
  --file user_answer.py \
  --test "assert result.shape == (2, 3, 3)"
```

输出示例：

```
✅ 验证通过

--- stdout ---
(执行过程中的打印输出)
```

```
❌ 验证失败 [AssertionError]

--- 错误信息 ---
Expected (2,3,3), got (3,3,2)
```

> **注意**：大部分情况下 Agent 仅做静态代码审核，只有在某些复杂的 shape 推导或运行时行为不确定时才调用此脚本。

---

## 📌 设计约束

- ❌ 严禁出脱离 CV 背景的纯数学题或纯算法题
- ✅ 所有代码示例必须符合 PyTorch / NumPy 工业标准
- 🗣️ 语言风格：专业、直接、鼓励性（像带教 Leader，不像考官）
- 1️⃣ 每次只出一道题，聚焦 1-2 个知识点
- ⏸️ 出完题后等待用户作答，不催促，不自动出下一题

---

## 📄 License

本 Skill 仅供学习和个人使用。
