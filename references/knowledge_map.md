# CV Drill 知识图谱

每阶段 10 个知识点，共 40 个。Agent 出题和评价时参照此文件。

---

## Stage 1 — 数据预处理

| # | Key | 名称 | 核心 API | 常见错误 |
|---|-----|------|---------|---------|
| 1 | `list_comprehension` | 列表推导与过滤 | list comprehension, `filter`, `str.endswith`, 条件过滤 | 忘记过滤非图像文件；嵌套推导可读性差 |
| 2 | `list_zip_enumerate` | zip / enumerate / map | `zip`, `enumerate`, `map`, `*` 解包 | 忘记 `zip` 是惰性迭代器；解包时长度不匹配 |
| 3 | `dict_label_mapping` | Dict 构建标签映射 | `dict()`, `dict comprehension`, `defaultdict`, `json.load` | key 类型不一致（str vs int）；忘记处理缺失 key |
| 4 | `glob_pathlib` | 文件路径批量操作 | `glob.glob`, `pathlib.Path`, `os.walk`, `os.path.join` | 通配符写错漏文件；路径分隔符跨平台问题 |
| 5 | `np_read_normalize` | 图像读取与归一化 | `cv2.imread`, `np.float32`, `img / 255.0`, `np.clip` | 忘记转 float 就除 255 全为 0；BGR/RGB 搞混 |
| 6 | `dtype_channel_convert` | dtype 与通道转换 | `astype`, `cv2.cvtColor`, `BGR2RGB`, `np.float32/uint8` | 归一化后忘记转回 uint8 就保存；cvtColor 参数写反 |
| 7 | `np_stack_concat` | 数组堆叠与拼接 | `np.stack`, `np.concatenate`, `np.vstack/hstack`, `axis` | 混淆 stack（新维度）和 concatenate（已有维度）；axis 搞反 |
| 8 | `indexing_slicing` | 索引与切片 | `arr[i:j]`, `arr[:, :, 0]`, `arr[mask]`, fancy indexing | 切片维度错误；忘记切片是 view 不是 copy |
| 9 | `np_shape_manipulation` | Shape 操作 | `reshape`, `flatten`, `ravel`, `np.expand_dims`, `np.squeeze` | reshape 时元素总数不匹配；不理解 -1 自动推导 |
| 10 | `train_val_split` | 数据集划分 | `sklearn.train_test_split`, 手动切片, `np.random.shuffle`, 随机种子 | 忘记设 random_state 导致不可复现；划分前忘记 shuffle |

## Stage 2 — 模型前置变换

| # | Key | 名称 | 核心 API | 常见错误 |
|---|-----|------|---------|---------|
| 1 | `np_to_tensor` | NumPy 转 Tensor | `torch.from_numpy`, `torch.tensor`, `.float()` | `from_numpy` 共享内存 vs `tensor` 复制搞混；忘记转 float32 |
| 2 | `permute_dims` | 维度重排 | `tensor.permute`, `tensor.transpose`, HWC↔CHW | permute 参数顺序错；不理解 stride 变化 |
| 3 | `unsqueeze_squeeze` | 维度增减 | `unsqueeze`, `squeeze`, `dim` 参数 | squeeze 去掉了不该去的维度；unsqueeze 位置搞错 |
| 4 | `tensor_resize` | Tensor 缩放 | `F.interpolate`, `transforms.Resize`, `mode='bilinear'` | 忘记 `align_corners`；输入必须是 4D (NCHW) |
| 5 | `normalize_transform` | 标准化变换 | `transforms.Normalize`, `(x - mean) / std`, ImageNet 均值方差 | mean/std 的 shape 广播错误；归一化顺序搞反 |
| 6 | `tensor_padding` | 边缘填充 | `F.pad`, `transforms.Pad`, `padding_mode`, letterbox 缩放 | pad 参数顺序 (left, right, top, bottom)；mode 选错 |
| 7 | `tensor_dtype_device` | dtype 与设备管理 | `.float()`, `.half()`, `.to(device)`, `.cuda()`, `.cpu()` | 混合精度时 dtype 不匹配；忘记把 model 和 data 放同一设备 |
| 8 | `data_augment_tensor` | 数据增强 Transform | `transforms.Compose`, `RandomCrop`, `RandomFlip`, `ColorJitter` | transform 顺序影响结果；忘记训练/推理用不同 transform |
| 9 | `tensor_clone_contiguous` | 内存连续性 | `.clone()`, `.contiguous()`, `is_contiguous()`, 内存布局 | permute 后直接 view 报错（需先 contiguous）；clone vs detach 混淆 |
| 10 | `collate_batch` | Batch 组装 | `torch.stack`, 自定义 `collate_fn`, `DataLoader` batch 行为 | 不等长序列无法 stack；collate_fn 返回格式不对 |

## Stage 3 — 模型内/推理层

| # | Key | 名称 | 核心 API | 常见错误 |
|---|-----|------|---------|---------|
| 1 | `bool_indexing_mask` | 布尔索引与 Mask | `tensor[mask]`, `torch.where`, `torch.masked_select` | mask 和 tensor shape 不匹配；忘记 mask 结果会 flatten |
| 2 | `dim_reduction` | 维度归约 | `sum(dim=)`, `mean(dim=)`, `keepdim=True` | dim 搞反；忘记 keepdim 导致后续广播失败 |
| 3 | `batch_ops` | Batch 维度运算 | `unsqueeze`, `expand`, `torch.bmm`, batch 广播 | expand vs repeat 区别（expand 不复制内存）；bmm 要求 3D |
| 4 | `tensor_reduction` | Softmax / Argmax | `F.softmax(dim=)`, `torch.argmax`, `torch.topk`, `torch.gather` | softmax dim 选错导致概率不归一；argmax 返回 dtype 问题 |
| 5 | `view_reshape` | View vs Reshape | `.view()`, `.reshape()`, contiguous 要求 | view 要求 contiguous 而 reshape 不要求；-1 推导维度搞混 |
| 6 | `cat_split_chunk` | 拼接与拆分 | `torch.cat`, `torch.split`, `torch.chunk`, `dim` | cat 的 dim 搞错；split 按大小 vs chunk 按数量 |
| 7 | `broadcasting` | 广播规则 | 自动广播、shape 对齐规则、`expand` | 不理解从尾部对齐规则；广播后意外增加内存消耗 |
| 8 | `torch_no_grad` | 推理上下文 | `torch.no_grad()`, `torch.inference_mode()`, `requires_grad` | 推理时忘加 no_grad 浪费内存；no_grad 和 eval() 混淆 |
| 9 | `einsum_matmul` | 矩阵运算 | `torch.einsum`, `torch.matmul`, `torch.bmm`, `@` 运算符 | einsum 下标写错；matmul 的 batch 广播规则不清楚 |
| 10 | `gather_scatter` | 高级索引 | `torch.gather`, `torch.scatter`, `torch.index_select` | gather 的 dim 和 index shape 关系搞混；scatter 原地修改 |

## Stage 4 — 后处理与可视化

| # | Key | 名称 | 核心 API | 常见错误 |
|---|-----|------|---------|---------|
| 1 | `detach_to_numpy` | 脱离计算图 | `.detach()`, `.cpu()`, `.numpy()`, `torch.no_grad` | 顺序错（必须 detach→cpu→numpy）；GPU tensor 直接调 numpy |
| 2 | `tensor_postprocess` | 预测结果后处理 | `.squeeze()`, `.view()`, `torch.clamp`, 坐标还原 | squeeze 去错维度；view 要求 contiguous |
| 3 | `coord_transform` | 坐标格式转换 | cxcywh↔xyxy↔xywh, 缩放还原, letterbox 逆变换 | 格式公式写错；忘记还原 resize/pad 的偏移 |
| 4 | `nms_postprocess` | NMS 后处理 | `torchvision.ops.nms`, `batched_nms`, IoU 阈值 | IoU 阈值方向搞反（高阈值=更多框）；忘记按类别分组 NMS |
| 5 | `colorspace_convert` | 色彩空间转换 | `cv2.cvtColor`, BGR/RGB/HSV/Gray, Tensor 通道反转 | BGR↔RGB 搞混；HSV 值域范围不同于 RGB |
| 6 | `visualization` | 热力图可视化 | `cv2.applyColorMap`, `cv2.addWeighted`, `plt.imshow` | BGR/RGB 搞混颜色不对；热力图和原图 size 不一致 |
| 7 | `cv_drawing` | CV 绘制标注 | `cv2.rectangle`, `cv2.putText`, `cv2.circle` | 坐标格式混淆；颜色参数是 BGR 不是 RGB |
| 8 | `batch_visualization` | 多图拼接展示 | `np.concatenate`, `cv2.hconcat`, `plt.subplot`, 网格拼图 | 图像尺寸不一致无法拼接；subplot 索引从 1 开始 |
| 9 | `result_serialization` | 结果序列化 | `json.dump`, `csv.writer`, COCO format, 自定义格式 | numpy 类型无法直接 JSON 序列化；编码问题 |
| 10 | `image_save_export` | 图像保存与导出 | `cv2.imwrite`, `plt.savefig`, `PIL.Image.save`, 视频写入 | 保存前忘记 RGB→BGR；压缩质量参数不了解 |

---

## 阶段解锁规则

```
Stage 1: 默认解锁
Stage 2: Stage 1 中 score ≥ 4.0 的知识点比例 ≥ 70% (即 ≥ 7/10)
Stage 3: Stage 2 中 score ≥ 4.0 的知识点比例 ≥ 70% (即 ≥ 7/10)
Stage 4: Stage 3 中 score ≥ 4.0 的知识点比例 ≥ 70% (即 ≥ 7/10)
```
