"""
SCARA 机器人示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.robots import SCARARobot
from src.utils import export_model

# 创建 SCARA 机器人
scara = SCARARobot(
    arm1_length=150,
    arm2_length=120,
    base_radius=50,
    base_height=30,
    joint_radius=25
)

model = scara.create()
export_model(model, "../exports/scara_robot.stl")
print("✓ SCARA 机器人已导出到 exports/scara_robot.stl")
