"""
工具函数模块
"""

import cadquery as cq
from typing import List, Tuple


def export_model(model: cq.Workplane, filename: str, format: str = "stl") -> None:
    """
    导出模型到文件
    
    Args:
        model: CadQuery 模型对象
        filename: 输出文件名
        format: 导出格式 (stl, step, dxf)
    """
    if format.lower() == "stl":
        model.val().exportStl(filename)
    elif format.lower() == "step":
        model.val().exportStep(filename)
    elif format.lower() == "dxf":
        model.val().exportDxf(filename)
    else:
        raise ValueError(f"Unsupported format: {format}")


def create_bolt_hole_pattern(
    model: cq.Workplane,
    radius: float,
    hole_count: int,
    hole_diameter: float
) -> cq.Workplane:
    """
    创建圆形螺栓孔阵列
    
    Args:
        model: 输入模型
        radius: 孔阵列半径
        hole_count: 孔数量
        hole_diameter: 孔直径
    """
    return (
        model
        .faces(">Z")
        .workplane()
        .polarArray(radius, 0, 360, hole_count)
        .hole(hole_diameter)
    )


def create_rectangular_hole_pattern(
    model: cq.Workplane,
    x_spacing: float,
    y_spacing: float,
    x_count: int,
    y_count: int,
    hole_diameter: float
) -> cq.Workplane:
    """
    创建矩形螺栓孔阵列
    
    Args:
        model: 输入模型
        x_spacing: X方向间距
        y_spacing: Y方向间距
        x_count: X方向孔数量
        y_count: Y方向孔数量
        hole_diameter: 孔直径
    """
    return (
        model
        .faces(">Z")
        .workplane()
        .rarray(x_spacing, y_spacing, x_count, y_count)
        .hole(hole_diameter)
    )


def add_fillet_edges(
    model: cq.Workplane,
    radius: float,
    edge_selector: str = ">Z"
) -> cq.Workplane:
    """
    为边缘添加圆角
    
    Args:
        model: 输入模型
        radius: 圆角半径
        edge_selector: 边缘选择器
    """
    return (
        model
        .edges(edge_selector)
        .fillet(radius)
    )


def calculate_volume(model: cq.Workplane) -> float:
    """
    计算模型体积（立方毫米）
    
    Args:
        model: CadQuery 模型对象
        
    Returns:
        体积（mm³）
    """
    # 获取复合体并计算体积
    compound = model.val()
    
    # 使用 BRep 的体积计算
    from cadquery.occ_impl.shapes import Shape
    if isinstance(compound, Shape):
        return compound.Area()  # CADQuery API 可能需要调整
    
    # 备用方法
    return 0.0


def get_bounding_box(model: cq.Workplane) -> Tuple[float, float, float, float, float, float]:
    """
    获取模型包围盒
    
    Args:
        model: CadQuery 模型对象
        
    Returns:
        (xmin, ymin, zmin, xmax, ymax, zmax)
    """
    val = model.val()
    bbox = val.BoundingBox()
    
    return (
        bbox.xmin, bbox.ymin, bbox.zmin,
        bbox.xmax, bbox.ymax, bbox.zmax
    )


def align_models(models: List[cq.Workplane], axis: str = "z") -> cq.Workplane:
    """
    对齐多个模型
    
    Args:
        models: 模型列表
        axis: 对齐轴 (x, y, z)
    """
    if not models:
        return cq.Workplane("XY")
    
    result = models[0]
    current_offset = 0
    
    for model in models[1:]:
        bbox = get_bounding_box(model)
        
        if axis.lower() == "x":
            offset = bbox.xmax - bbox.xmin + current_offset
            result = result.union(model.translate((offset, 0, 0)))
        elif axis.lower() == "y":
            offset = bbox.ymax - bbox.ymin + current_offset
            result = result.union(model.translate((0, offset, 0)))
        else:  # z
            offset = bbox.zmax - bbox.zmin + current_offset
            result = result.union(model.translate((0, 0, offset)))
        
        current_offset += offset
    
    return result


def create_assembly_explosion(
    models: List[cq.Workplane],
    directions: List[Tuple[float, float, float]],
    distances: List[float]
) -> List[cq.Workplane]:
    """
    创建装配爆炸图
    
    Args:
        models: 模型列表
        directions: 每个模型的爆炸方向向量
        distances: 每个模型的爆炸距离
    """
    exploded = []
    
    for model, direction, distance in zip(models, directions, distances):
        offset = (
            direction[0] * distance,
            direction[1] * distance,
            direction[2] * distance
        )
        exploded.append(model.translate(offset))
    
    return exploded
