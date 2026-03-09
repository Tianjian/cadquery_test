"""
连接件设计模块
"""

import cadquery as cq
from typing import List, Tuple


class Bracket:
    """角钢连接件"""
    
    def __init__(
        self,
        length: float = 50,
        width: float = 20,
        thickness: float = 3,
        hole_radius: float = 3,
        hole_spacing: float = 10
    ):
        self.length = length
        self.width = width
        self.thickness = thickness
        self.hole_radius = hole_radius
        self.hole_spacing = hole_spacing
    
    def create(self) -> cq.Workplane:
        """创建角钢连接件"""
        # 创建L型截面
        bracket = (
            cq.Workplane("XY")
            .rect(self.width, self.width)
            .extrude(self.length)
        )
        
        # 切割一半形成L型
        bracket = (
            bracket
            .faces(">X")
            .workplane()
            .rect(self.width - self.thickness, self.width)
            .cutBlind(-self.length)
        )
        
        # 添加安装孔
        num_holes = int(self.length / self.hole_spacing)
        if num_holes > 1:
            bracket = (
                bracket
                .faces(">Y")
                .workplane()
                .rarray(0, self.hole_spacing, 1, num_holes)
                .hole(self.hole_radius)
            )
        
        return bracket


class PlateConnector:
    """板材连接件"""
    
    def __init__(
        self,
        width: float = 50,
        height: float = 50,
        thickness: float = 3,
        hole_pattern: str = "4_corners",
        hole_radius: float = 3
    ):
        self.width = width
        self.height = height
        self.thickness = thickness
        self.hole_pattern = hole_pattern
        self.hole_radius = hole_radius
    
    def create(self) -> cq.Workplane:
        """创建板材连接件"""
        plate = (
            cq.Workplane("XY")
            .rect(self.width, self.height)
            .extrude(self.thickness)
        )
        
        # 根据模式添加孔
        if self.hole_pattern == "4_corners":
            offset_x = self.width * 0.35
            offset_y = self.height * 0.35
            plate = (
                plate
                .faces(">Z")
                .workplane()
                .pushPoints([
                    (-offset_x, -offset_y),
                    (offset_x, -offset_y),
                    (-offset_x, offset_y),
                    (offset_x, offset_y)
                ])
                .hole(self.hole_radius)
            )
        elif self.hole_pattern == "grid":
            plate = (
                plate
                .faces(">Z")
                .workplane()
                .rarray(self.width * 0.5, self.height * 0.5, 2, 2)
                .hole(self.hole_radius)
            )
        elif self.hole_pattern == "center":
            plate = (
                plate
                .faces(">Z")
                .workplane()
                .hole(self.hole_radius)
            )
        
        return plate


def create_truss_connector(
    tube_radius: float = 5,
    connector_length: float = 20,
    num_tubes: int = 3
) -> cq.Workplane:
    """创建桁架连接器（多管连接）"""
    
    angles = [i * (360 / num_tubes) for i in range(num_tubes)]
    
    connector = (
        cq.Workplane("XY")
        .circle(tube_radius * 1.5)
        .extrude(connector_length)
    )
    
    # 为每根管子创建接口
    for angle in angles:
        tube_mount = (
            cq.Workplane("XY")
            .workplane(offset=connector_length / 2)
            .transformed(rotate=cq.Vector(0, angle, 0))
            .circle(tube_radius)
            .extrude(connector_length * 0.5)
        )
        connector = connector.union(tube_mount)
    
    return connector
