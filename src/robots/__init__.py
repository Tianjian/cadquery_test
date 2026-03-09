"""
机器人构型生成模块
"""

import cadquery as cq
from typing import List, Optional
from ..joints import RotationalJoint, LinearJoint
from ..connectors import Bracket, PlateConnector


class SCARARobot:
    """SCARA 机器人"""
    
    def __init__(
        self,
        arm1_length: float = 150,
        arm2_length: float = 120,
        base_radius: float = 50,
        base_height: float = 30,
        joint_radius: float = 25
    ):
        self.arm1_length = arm1_length
        self.arm2_length = arm2_length
        self.base_radius = base_radius
        self.base_height = base_height
        self.joint_radius = joint_radius
    
    def create(self) -> cq.Workplane:
        """创建 SCARA 机器人模型"""
        result = cq.Workplane("XY")
        
        # 创建底座
        base = (
            cq.Workplane("XY")
            .circle(self.base_radius)
            .extrude(self.base_height)
        )
        result = result.union(base)
        
        # 创建第一臂
        arm1 = (
            cq.Workplane("XY")
            .rect(self.arm1_length, 30)
            .workplane(offset=self.base_height)
            .extrude(15)
        )
        result = result.union(arm1)
        
        # 创建关节1
        joint1 = (
            cq.Workplane("XY")
            .circle(self.joint_radius)
            .workplane(offset=self.base_height + 15)
            .extrude(20)
        )
        result = result.union(joint1)
        
        # 创建第二臂
        arm2_x_offset = self.arm1_length
        arm2 = (
            cq.Workplane("XY")
            .rect(self.arm2_length, 25)
            .workplane(offset=self.base_height + 35)
            .transformed(offset=cq.Vector(arm2_x_offset, 0, 0))
            .extrude(12)
        )
        result = result.union(arm2)
        
        return result


class SixDOFArm:
    """6自由度机械臂"""
    
    def __init__(
        self,
        segment_lengths: List[float] = None,
        joint_radii: List[float] = None
    ):
        self.segment_lengths = segment_lengths or [100, 80, 60, 50, 40, 30]
        self.joint_radii = joint_radii or [25, 22, 20, 18, 15, 12]
    
    def create(self) -> cq.Workplane:
        """创建 6DOF 机械臂模型"""
        result = cq.Workplane("XY")
        
        # 创建底座
        base = (
            cq.Workplane("XY")
            .circle(40)
            .extrude(50)
        )
        result = result.union(base)
        
        current_height = 50
        current_offset = 0
        
        # 创建6个段
        for i in range(6):
            segment_length = self.segment_lengths[i]
            joint_radius = self.joint_radii[i]
            
            # 创建段
            segment = (
                cq.Workplane("XY")
                .rect(25, segment_length)
                .transformed(offset=cq.Vector(current_offset, 0, current_height))
                .extrude(20)
            )
            result = result.union(segment)
            
            # 创建关节
            joint = (
                cq.Workplane("XY")
                .circle(joint_radius)
                .transformed(offset=cq.Vector(current_offset + 10, 0, current_height))
                .extrude(25)
            )
            result = result.union(joint)
            
            current_height += 20
            current_offset += 10
        
        return result


class DeltaRobot:
    """Delta 机器人"""
    
    def __init__(
        self,
        base_radius: float = 80,
        effector_radius: float = 30,
        arm_length: float = 100,
        joint_radius: float = 15
    ):
        self.base_radius = base_radius
        self.effector_radius = effector_radius
        self.arm_length = arm_length
        self.joint_radius = joint_radius
    
    def create(self) -> cq.Workplane:
        """创建 Delta 机器人模型"""
        result = cq.Workplane("XY")
        
        # 创建底座（三角形）
        base_triangle = self._create_equilateral_triangle(
            self.base_radius * 2, 
            20
        )
        result = result.union(base_triangle)
        
        # 创建3个臂
        for i in range(3):
            angle = i * 120
            arm = (
                cq.Workplane("XY")
                .rect(15, self.arm_length)
                .transformed(
                    rotate=cq.Vector(0, 0, angle),
                    offset=cq.Vector(
                        self.base_radius * 0.8, 
                        0, 
                        20
                    )
                )
                .extrude(10)
            )
            result = result.union(arm)
        
        # 创建末端执行器
        effector = (
            cq.Workplane("XY")
            .workplane(offset=150)
            .circle(self.effector_radius)
            .extrude(15)
        )
        result = result.union(effector)
        
        return result
    
    def _create_equilateral_triangle(self, side_length: float, height: float) -> cq.Workplane:
        """创建等边三角形"""
        h = side_length * (3 ** 0.5) / 2
        
        # 使用多边形创建三角形
        triangle = (
            cq.Workplane("XY")
            .polygon(3, side_length * 2 / (3 ** 0.5))
            .extrude(height)
        )
        
        return triangle


class MobileBase:
    """移动底盘"""
    
    def __init__(
        self,
        width: float = 200,
        length: float = 250,
        height: float = 10,
        wheel_radius: float = 40,
        wheel_width: float = 20
    ):
        self.width = width
        self.length = length
        self.height = height
        self.wheel_radius = wheel_radius
        self.wheel_width = wheel_width
    
    def create(self) -> cq.Workplane:
        """创建移动底盘模型"""
        result = cq.Workplane("XY")
        
        # 创建底盘主体
        chassis = (
            cq.Workplane("XY")
            .rect(self.width, self.length)
            .extrude(self.height)
            .edges("|Z")
            .fillet(10)
        )
        result = result.union(chassis)
        
        # 创建4个轮子
        wheel_positions = [
            (self.width * 0.4, self.length * 0.4),
            (-self.width * 0.4, self.length * 0.4),
            (self.width * 0.4, -self.length * 0.4),
            (-self.width * 0.4, -self.length * 0.4),
        ]
        
        for x, y in wheel_positions:
            wheel = (
                cq.Workplane("XY")
                .circle(self.wheel_radius)
                .workplane(offset=-self.wheel_radius)
                .transformed(offset=cq.Vector(x, y, self.height))
                .extrude(self.wheel_width)
            )
            result = result.union(wheel)
        
        return result
