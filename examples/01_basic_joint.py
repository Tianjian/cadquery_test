"""
基本关节示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.joints import RotationalJoint, LinearJoint

# 创建旋转关节
joint = RotationalJoint(
    body_radius=20,
    body_height=40,
    shaft_radius=8,
    shaft_length=30,
    bolt_holes=4,
    bolt_radius=3,
    mount_radius=15
)

model = joint.create()
joint.export_stl("../exports/rotational_joint.stl")
print("✓ 旋转关节已导出到 exports/rotational_joint.stl")

# 创建线性关节
linear = LinearJoint(
    rail_length=100,
    rail_width=20,
    rail_height=10,
    slider_length=30,
    slider_width=15,
    slider_height=15
)

model2 = linear.create()
linear.export_stl("../exports/linear_joint.stl")
print("✓ 线性关节已导出到 exports/linear_joint.stl")
