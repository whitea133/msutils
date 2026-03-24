"""
msutils - MindSpore 开发必备工具箱

示例代码和使用教程
"""

# ============================================
# 示例 1: 数据增强
# ============================================

def example_data_augmentation():
    """数据增强示例"""
    from msutils.data import RandomHorizontalFlip, RandomCrop, ColorJitter, Compose
    
    # 构建数据增强 pipeline
    train_transform = Compose([
        RandomHorizontalFlip(prob=0.5),
        RandomCrop(size=32, padding=4),
        ColorJitter(brightness=0.2, contrast=0.2),
    ])
    
    # 应用到图像
    # image = load_image()
    # augmented = train_transform(image)
    print("Data augmentation example done!")


# ============================================
# 示例 2: 学习率调度
# ============================================

def example_lr_scheduler():
    """学习率调度示例"""
    import mindspore.nn as nn
    from msutils.train import WarmUpCosineAnnealingLR
    
    # 创建模型和优化器
    # model = YourModel()
    # optimizer = nn.Adam(model.trainable_params(), learning_rate=0.001)
    
    # 创建调度器
    scheduler = WarmUpCosineAnnealingLR(
        # optimizer=optimizer,
        warmup_epochs=5,
        max_epochs=100,
        warmup_start_lr=1e-6,
        eta_min=1e-6
    )
    
    # 训练循环中使用
    # for epoch in range(100):
    #     scheduler.step()
    #     print(f"Epoch {epoch}: LR = {scheduler.get_last_lr()[0]}")
    print("LR scheduler example done!")


# ============================================
# 示例 3: AI 安全 - 对抗攻击
# ============================================

def example_adversarial_attack():
    """对抗攻击示例"""
    from msutils.security import FGSM, PGD, evaluate_robustness
    
    # 创建攻击
    # model = YourModel()
    # attack = FGSM(model, epsilon=0.03)
    
    # 生成对抗样本
    # adversarial_images = attack.generate(images, labels)
    
    # 评估鲁棒性
    # results = evaluate_robustness(
    #     model=model,
    #     test_dataset=test_dataset,
    #     attack=attack
    # )
    # print(f"Clean accuracy: {results['clean_accuracy']:.2%}")
    # print(f"Adversarial accuracy: {results['adversarial_accuracy']:.2%}")
    print("Adversarial attack example done!")


# ============================================
# 示例 4: 模型分析
# ============================================

def example_model_analysis():
    """模型分析示例"""
    from msutils.analysis import count_parameters, measure_flops, model_summary
    
    # 统计参数量
    # params = count_parameters(model)
    # print(f"Total params: {params['total']:,}")
    # print(f"Trainable params: {params['trainable']:,}")
    
    # 估算 FLOPs
    # flops = measure_flops(model, input_shape=(1, 3, 224, 224))
    # print(f"FLOPs: {flops['flops_g']:.2f} G")
    
    # 生成模型摘要
    # summary = model_summary(model)
    # print(summary)
    print("Model analysis example done!")


# ============================================
# 示例 5: 评估指标
# ============================================

def example_evaluation():
    """评估指标示例"""
    from msutils.eval import accuracy, precision, recall, f1_score, ClassificationMetrics
    import numpy as np
    
    # 模拟预测结果
    predictions = np.array([0, 1, 2, 0, 1, 2, 0, 1, 2, 0])
    labels = np.array([0, 1, 2, 0, 1, 1, 0, 1, 2, 1])
    
    # 计算各项指标
    acc = accuracy(predictions, labels)
    prec = precision(predictions, labels, average='macro')
    rec = recall(predictions, labels, average='macro')
    f1 = f1_score(predictions, labels, average='macro')
    
    print(f"Accuracy: {acc:.4f}")
    print(f"Precision: {prec:.4f}")
    print(f"Recall: {rec:.4f}")
    print(f"F1 Score: {f1:.4f}")
    
    # 使用 ClassificationMetrics
    # metrics = ClassificationMetrics(num_classes=3)
    # metrics.update(predictions, labels)
    # results = metrics.compute()
    # print(results)
    print("Evaluation example done!")


# ============================================
# 示例 6: 数据加载
# ============================================

def example_data_loader():
    """数据加载示例"""
    from msutils.data import MnistLoader, Cifar10Loader, create_loader
    
    # 方式 1: 使用专用加载器
    # mnist_loader = MnistLoader('./data', train=True, batch_size=32)
    # train_dataset = mnist_loader.get_dataset()
    
    # 方式 2: 使用工厂函数
    # loader = create_loader('cifar10', './data', train=True, batch_size=32)
    # dataset = loader.get_dataset()
    
    print("Data loader example done!")


# ============================================
# 示例 7: 早停回调
# ============================================

def example_early_stopping():
    """早停回调示例"""
    from msutils.train import EarlyStopping
    
    # 创建早停回调
    early_stop = EarlyStopping(
        monitor='val_loss',
        patience=10,
        mode='min',
        verbose=True
    )
    
    # 训练时使用
    # for epoch in range(100):
    #     # 训练...
    #     logs = {'val_loss': val_loss, 'model': model}
    #     if early_stop.on_epoch_end(epoch, logs):
    #         print("Early stopping triggered!")
    #         break
    print("Early stopping example done!")


# ============================================
# 示例 8: 完整训练流程
# ============================================

def example_full_training():
    """完整训练流程示例"""
    print("""
    # ==================== 完整训练流程 ====================
    
    # 1. 导入库
    import mindspore
    from mindspore import nn, Model
    from msutils.data import MnistLoader, RandomHorizontalFlip, Compose, ToTensor, Normalize
    from msutils.train import WarmUpCosineAnnealingLR, EarlyStopping
    from msutils.analysis import count_parameters
    
    # 2. 准备数据
    transform = Compose([
        RandomHorizontalFlip(prob=0.5),
        ToTensor(),
        Normalize(mean=[0.5], std=[0.5])
    ])
    
    loader = MnistLoader('./data', train=True, transform=transform)
    train_dataset = loader.get_dataset()
    test_dataset = loader.get_dataset()  # 简化示例
    
    # 3. 创建模型
    class Net(nn.Cell):
        def __init__(self):
            super().__init__()
            self.conv1 = nn.Conv2d(1, 32, 5)
            self.conv2 = nn.Conv2d(32, 64, 5)
            self.fc1 = nn.Dense(64*4*4, 128)
            self.fc2 = nn.Dense(128, 10)
        
        def construct(self, x):
            x = nn.ReLU()(self.conv1(x))
            x = nn.MaxPool2d(2)(x)
            x = nn.ReLU()(self.conv2(x))
            x = nn.MaxPool2d(2)(x)
            x = x.view(-1, 64*4*4)
            x = nn.ReLU()(self.fc1(x))
            x = self.fc2(x)
            return x
    
    model = Net()
    
    # 4. 分析模型
    params = count_parameters(model)
    print(f"Parameters: {params['total']:,}")
    
    # 5. 配置训练
    loss_fn = nn.CrossEntropyWithSoftmax(sparse=True)
    optimizer = nn.Adam(model.trainable_params(), learning_rate=0.001)
    
    # 6. 创建调度器
    scheduler = WarmUpCosineAnnealingLR(
        optimizer=optimizer,
        warmup_epochs=5,
        max_epochs=50
    )
    
    # 7. 创建回调
    early_stop = EarlyStopping(patience=10, verbose=True)
    
    # 8. 训练
    model_obj = Model(model, loss_fn=loss_fn, optimizer=optimizer)
    model_obj.train(
        epoch=50,
        train_dataset=train_dataset,
        callbacks=[early_stop]
    )
    
    # 9. 评估
    result = model_obj.eval(test_dataset)
    print(result)
    
    # ==================== 训练完成 ====================
    """)
    print("Full training example done!")


# ============================================
# 示例 9: 分布式训练（简化）
# ============================================

def example_distributed_training():
    """分布式训练示例"""
    print("""
    # ==================== 分布式训练 ====================
    
    from mindspore.communication import init
    from mindspore.train import Model
    
    # 1. 初始化分布式环境
    init()
    
    # 2. 准备数据（分布式）
    # 需要使用分布式数据集
    
    # 3. 创建模型
    model = YourModel()
    
    # 4. 配置分布式优化器
    from mindspore.nn import DistributedGradReducer
    optimizer = nn.GradientsClipping(optimizer, max_grad_norm=1.0)
    
    # 5. 训练
    model_obj = Model(model, loss_fn=loss_fn, optimizer=optimizer)
    model_obj.train(epoch=10, train_dataset=train_dataset)
    
    # ==================== 分布式训练完成 ====================
    """)
    print("Distributed training example done!")


# ============================================
# 运行所有示例
# ============================================

if __name__ == "__main__":
    print("Running all examples...")
    print("=" * 50)
    
    example_data_augmentation()
    example_lr_scheduler()
    example_adversarial_attack()
    example_model_analysis()
    example_evaluation()
    example_data_loader()
    example_early_stopping()
    example_full_training()
    example_distributed_training()
    
    print("=" * 50)
    print("All examples completed!")
