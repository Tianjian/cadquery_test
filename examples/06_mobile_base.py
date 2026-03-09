"""
移动底盘示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.robots import MobileBase
from src.utils import export_model

# 创建移动底盘
base = MobileBase(
    width=200,
    length=250,
    height=10,
    wheel_radius=40,
    wheel_width=20
)

model = base.create()
export_model(model, "../exports/mobile_base.stl")
print("✓ 移动底盘已导出到 exports/mobile_base.stl")
