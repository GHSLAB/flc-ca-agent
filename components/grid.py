import feffery_leaflet_components as flc

def return_grid(rows=20, cols=20):
    """
    返回网格的配置信息
    生成一个以原点为中心的网格，使用 rectangle 表示每个格子
    :param rows: 行数 (对应 Y 轴的格子数)
    :param cols: 列数 (对应 X 轴的格子数)
    """
    rects = []
    
    min_x, max_x = -cols // 2, cols // 2 + (cols % 2)
    min_y, max_y = -rows // 2, rows // 2 + (rows % 2)

    # 遍历生成所有格子的矩形配置
    for x in range(min_x, max_x):
        for y in range(min_y, max_y):
            rects.append(
                {
                    "type": "rectangle",
                    "id": {"type": "grid-rect", "index": f"{x}_{y}"},
                    "bounds": {
                        "minx": x,
                        "maxx": x + 1,
                        "miny": y,
                        "maxy": y + 1
                    },
                    "pathOptions": {
                        "color": "gray",
                        "weight": 1,
                        "dashArray": "5, 2, 5",
                        "fillColor": "transparent",
                        "fillOpacity": 0.1,
                        "className": "grid-hover-style"
                    }
                }
            )
    return rects

def create_rectangle(config):
    """
    根据配置生成 LeafletRectangle 组件
    """
    path_options = config.get("pathOptions", {})
    return [
        flc.LeafletRectangle(
            id=config.get("id"),
            bounds=config["bounds"],
            pathOptions=path_options,
            className=path_options.get("className", ""),
            nClicks=0,
        )
    ]
