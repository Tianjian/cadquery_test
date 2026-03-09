"""
Delta 机器人示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.robots import DeltaRobot
from src.utils import export_model

# 创建 Delta 机器人
delta = DeltaRobot(
    base_radius=80,
    effector_radius=30,
    arm_length=100,
    joint_radius=15
)

model = delta.create()
export_model(model, "../exports/delta_robot.stl")
print("✓ Delta 机器人已导出到 exports/delta_robot.stl")
