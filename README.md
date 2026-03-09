# CadQuery 参数化机器人设计验证项目

基于 CadQuery 的参数化机器人设计能力验证与演示项目。

## 项目简介

本项目旨在验证和展示使用 CadQuery 进行参数化机器人设计的可能性。CadQuery 是一个基于 Python 的 3D CAD 建模库，特别适合用于生成复杂的机械结构和机器人部件。

## 项目目标

- 验证 CadQuery 在机器人设计中的适用性
- 开发参数化的机器人部件库
- 建立可重用的设计模板
- 探索自动化设计流程

## 核心功能

### 1. 参数化关节设计
- 旋转关节
- 线性关节
- 通用关节接口

### 2. 连接件设计
- 板材连接
- 桁架连接
- 自定义连接件

### 3. 机器人构型生成
- SCARA 机器人
- 6轴机械臂
- Delta 机器人
- 移动底盘

### 4. 导出功能
- STL 格式（用于 3D 打印）
- STEP 格式（用于 CNC 加工）
- DXF 格式（用于激光切割）

## 技术栈

- **CadQuery**: 3D CAD 建模
- **Jupyter Notebook**: 交互式设计环境
- **NumPy**: 数值计算
- **Python 3.8+**: 编程语言

## 快速开始

### 安装依赖

```bash
pip install cadquery jupyter numpy
```

### 运行示例

```bash
# 启动 Jupyter Notebook
jupyter notebook
```

然后打开 `examples/` 目录下的示例文件。

## 项目结构

```
cadquery_test/
├── README.md              # 项目说明
├── requirements.txt       # 依赖列表
├── src/
│   ├── joints/           # 关节设计
│   ├── connectors/       # 连接件设计
│   ├── robots/           # 完整机器人构型
│   └── utils/            # 工具函数
├── examples/             # 示例代码
├── exports/              # 导出的 3D 模型
└── tests/                # 测试代码
```

## 设计理念

### 参数化设计

所有设计都基于参数化模型，可以通过修改参数快速生成不同尺寸和规格的部件。

示例：

```python
from cadquery import Workplane

def create_joint(radius=20, height=40, bolt_holes=4):
    return (
        Workplane("XY")
        .circle(radius)
        .extrude(height)
        .faces(">Z")
        .workplane()
        .polarArray(radius, 0, 360, bolt_holes)
        .hole(4)
    )
```

### 模块化设计

机器人部件设计为独立的模块，可以自由组合和替换。

## 示例：创建一个简单的机器人关节

```python
from cadquery import Workplane

# 创建关节
joint = (
    Workplane("XY")
    .circle(25)
    .extrude(50)
    .faces(">Z")
    .workplane()
    .circle(15)
    .extrude(-20)
)

# 导出到 STL
joint.val().exportStl("joint.stl")
```

## 进阶功能

### 运动学集成

集成机器人运动学计算，自动生成工作空间可视化。

### 结构优化

基于载荷参数进行结构优化，生成轻量化设计。

### 自动装配

自动生成装配指导和爆炸视图。

## 参考资源

- [CadQuery 官方文档](https://cadquery.readthedocs.io/)
- [CadQuery 教程](https://cadquery.readthedocs.io/en/latest/tutorials.html)
- [CadQuery GitHub](https://github.com/CadQuery/cadquery)

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 作者

Toby

## 更新日志

### v0.1.0 (2026-03-09)
- 项目初始化
- 基础结构搭建
- README 文档编写
