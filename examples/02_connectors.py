"""
连接件示例
"""

import sys
sys.path.insert(0, '/home/toby/Code/cadquery_test')

from src.connectors import Bracket, PlateConnector, create_truss_connector
from src.utils import export_model

# 创建角钢连接件
bracket = Bracket(
    length=50,
    width=20,
    thickness=3,
    hole_radius=3,
    hole_spacing=10
)

model1 = bracket.create()
export_model(model1, "../exports/bracket.stl")
print("✓ 角钢连接件已导出")

# 创建板材连接件
plate = PlateConnector(
    width=50,
    height=50,
    thickness=3,
    hole_pattern="4_corners",
    hole_radius=3
)

model2 = plate.create()
export_model(model2, "../exports/plate_connector.stl")
print("✓ 板材连接件已导出")

# 创建桁架连接器
truss = create_truss_connector(
    tube_radius=5,
    connector_length=20,
    num_tubes=3
)

export_model(truss, "../exports/truss_connector.stl")
print("✓ 桁架连接器已导出")
