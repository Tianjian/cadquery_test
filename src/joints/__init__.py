"""
参数化关节设计模块
"""

import cadquery as cq
from typing import Tuple


class RotationalJoint:
    """旋转关节"""
    
    def __init__(
        self,
        body_radius: float = 20,
        body_height: float = 40,
        shaft_radius: float = 8,
        shaft_length: float = 30,
        bolt_holes: int = 4,
        bolt_radius: float = 3,
        mount_radius: float = 15
    ):
        self.body_radius = body_radius
        self.body_height = body_height
        self.shaft_radius = shaft_radius
        self.shaft_length = shaft_length
        self.bolt_holes = bolt_holes
        self.bolt_radius = bolt_radius
        self.mount_radius = mount_radius
    
    def create(self) -> cq.Workplane:
        """创建旋转关节模型"""
        # 创建关节主体
        joint = (
            cq.Workplane("XY")
            .circle(self.body_radius)
            .extrude(self.body_height)
        )
        
        # 添加轴
        shaft = (
            cq.Workplane("XY")
            .workplane(offset=self.body_height)
            .circle(self.shaft_radius)
            .extrude(self.shaft_length)
        )
        joint = joint.union(shaft)
        
        # 添加安装孔
        joint = (
            joint
            .faces(">Z")
            .workplane(offset=-self.body_height)
            .polarArray(self.mount_radius, 0, 360, self.bolt_holes)
            .hole(self.bolt_radius)
        )
        
        # 添加中心孔（用于轴承）
        joint = (
            joint
            .faces(">Z")
            .workplane()
            .hole(self.shaft_radius * 0.8)
        )
        
        return joint
    
    def export_stl(self, filename: str) -> None:
        """导出为 STL 文件"""
        model = self.create()
        model.val().exportStl(filename)


class LinearJoint:
    """线性关节（滑轨）"""
    
    def __init__(
        self,
        rail_length: float = 100,
        rail_width: float = 20,
        rail_height: float = 10,
        slider_length: float = 30,
        slider_width: float = 15,
        slider_height: float = 15
    ):
        self.rail_length = rail_length
        self.rail_width = rail_width
        self.rail_height = rail_height
        self.slider_length = slider_length
        self.slider_width = slider_width
        self.slider_height = slider_height
    
    def create(self) -> cq.Workplane:
        """创建线性关节模型"""
        # 创建导轨
        rail = (
            cq.Workplane("XY")
            .rect(self.rail_length, self.rail_width)
            .extrude(self.rail_height)
        )
        
        # 创建滑块
        slider = (
            cq.Workplane("XY")
            .rect(self.slider_length, self.slider_width)
            .workplane(offset=self.rail_height)
            .extrude(self.slider_height)
        )
        
        # 在滑块上添加安装孔
        slider = (
            slider
            .faces(">Z")
            .workplane()
            .rarray(self.slider_length * 0.6, 0, 2, 1)
            .hole(3)
        )
        
        return rail.union(slider)
    
    def export_stl(self, filename: str) -> None:
        """导出为 STL 文件"""
        model = self.create()
        model.val().exportStl(filename)


def create_servo_mount(
    servo_width: float = 40,
    servo_height: float = 20,
    servo_length: float = 20,
    mount_thickness: float = 3,
    hole_radius: float = 2.5
) -> cq.Workplane:
    """创建舵机安装座"""
    
    mount = (
        cq.Workplane("XY")
        .rect(servo_width + 20, servo_length + 20)
        .extrude(mount_thickness)
    )
    
    # 添加安装孔
    mount = (
        mount
        .faces(">Z")
        .workplane()
        .rarray(servo_width + 10, servo_length + 10, 2, 2)
        .hole(hole_radius)
    )
    
    return mount
