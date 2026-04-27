import feffery_leaflet_components as flc

def return_axes():
    """
    返回坐标轴和原点的配置信息
    """
    return [
        # X 轴 (红色) - y为0, x从 -6 到 6
        {
            "type": "polyline",
            "positions": [[0, -6], [0, 6]],
            "color": "red",
            "weight": 3,
            "dashArray": "",
        },
        # Y 轴 (绿色) - x为0, y从 -6 到 6
        {
            "type": "polyline",
            "positions": [[-6, 0], [6, 0]],
            "color": "green",
            "weight": 3,
            "dashArray": "",
        },
        # 原点
        {
            "type": "circle",
            "center": [0, 0],
            "radius": 0.15,
            "color": "black",
            "fillColor": "black",
            "fillOpacity": 1,
        },
    ]

def create_polyline(config):
    """
    根据配置生成 LeafletPolyline 组件
    """
    return [
        flc.LeafletPolyline(
            positions=config["positions"],
            pathOptions={
                "color": config.get("color", "blue"),
                "weight": config.get("weight", 2),
                "dashArray": config.get("dashArray", ""),
            },
        )
    ]

def create_circle(config):
    """
    根据配置生成 LeafletCircle 组件
    """
    return [
        flc.LeafletCircle(
            center=config["center"],
            radius=config.get("radius", 1),
            pathOptions={
                "color": config.get("color", "blue"),
                "fillColor": config.get("fillColor", "blue"),
                "fillOpacity": config.get("fillOpacity", 0.5),
                "weight": config.get("weight", 0.5),
            },
        )
    ]
