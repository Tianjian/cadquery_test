"""
6自由度机械臂示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.robots import SixDOFArm
from src.utils import export_model

# 创建 6DOF 机械臂
arm = SixDOFArm(
    segment_lengths=[100, 80, 60, 50, 40, 30],
    joint_radii=[25, 22, 20, 18, 15, 12]
)

model = arm.create()
export_model(model, "../exports/6dof_arm.stl")
print("✓ 6DOF 机械臂已导出到 exports/6dof_arm.stl")
