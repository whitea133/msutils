# CHANGELOG - 版本更新记录

## [1.0.0] - 2026-03-24

### Added
- **数据处理模块 (msutils.data)**
  - 30+ 种数据增强方法 (augmentations.py)
  - 常用数据集加载器 (loaders.py)
  - 数据转换工具 (transforms.py)
  
- **训练工具模块 (msutils.train)**
  - 7 种学习率调度器 (schedulers.py)
  - 5 种回调函数 (callbacks.py)
  - 检查点管理

- **AI安全模块 (msutils.security)**
  - 5 种对抗攻击方法 (attacks.py)
    - FGSM (Fast Gradient Sign Method)
    - PGD (Projected Gradient Descent)
    - BIM (Basic Iterative Method)
    - CW (Carlini-Wagner)
    - DeepFool
  - 4 种防御方法 (defenses.py)
    - AdversarialTraining
    - InputTransformation
    - Randomization
    - GaussianNoise
  - 鲁棒性评估工具 (evaluation.py)
    - evaluate_robustness
    - auto_attack
    - perturbation_analysis
    - compute_adversarial_distance
    - certify_robustness

- **模型分析模块 (msutils.analysis)**
  - 参数量统计 (complexity.py)
  - FLOPs 估算
  - 模型可视化 (visualization.py)
  - 训练曲线绘制
  - 混淆矩阵可视化

- **评估指标模块 (msutils.eval)**
  - 50+ 种评估指标 (metrics.py)
  - 分类指标计算器
  - 回归指标计算器

- **部署工具模块 (msutils.deploy)**
  - 模型量化 (quantization.py)
  - 格式转换 (conversion.py)
  - ONNX 导出
  - MindSpore Lite 导出

- **示例代码 (examples.py)**
  - 9 个完整示例
  - 数据增强示例
  - 学习率调度示例
  - AI 安全示例
  - 模型分析示例
  - 评估指标示例
  - 完整训练流程

### Features
- 完整的中文文档
- 详细的代码注释
- 丰富的使用示例
- 与 MindSpore 无缝集成

### Compatibility
- MindSpore >= 2.0.0
- Python >= 3.7
- NumPy >= 1.19.0

---

## [计划中] - 未来版本

### 计划添加
- [ ] 分布式训练工具
- [ ] 更多预训练模型
- [ ] NLP 专用工具
- [ ] 计算机视觉专用工具
- [ ] 模型压缩工具
- [ ] 更多对抗攻击方法
- [ ] 自动化机器学习工具

---

## 贡献者

- whitea133 (主要开发者)

---

## 许可证

MIT License - 详见 LICENSE 文件
