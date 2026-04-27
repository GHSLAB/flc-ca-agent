import feffery_leaflet_components as flc
from dash import html
from feffery_dash_utils.style_utils import style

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
                        # "dashArray": "5, 2, 5",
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

def return_html_matrix(rows=20, cols=20):
    """
    返回与地图网格对应的 HTML 矩阵布局
    """
    min_x, max_x = -cols // 2, cols // 2 + (cols % 2)
    min_y, max_y = -rows // 2, rows // 2 + (rows % 2)

    matrix_cells = []
    # HTML 从上到下渲染，而地图 Y 轴从下到上，因此对 y 进行反向遍历
    for y in reversed(range(min_y, max_y)):
        for x in range(min_x, max_x):
            matrix_cells.append(
                html.Div(
                    id={"type": "matrix-cell", "index": f"{x}_{y}"},
                    className="matrix-cell-hover",
                    style=style(
                        width="100%",
                        paddingBottom="100%",  # 保持正方形
                        border="1px solid #ccc",
                        backgroundColor="transparent",
                        transition="background-color 0.2s"
                    ),
                    n_clicks=0
                )
            )

    return html.Div(
        matrix_cells,
        style=style(
            display="grid",
            gridTemplateColumns=f"repeat({cols}, 1fr)",
            gap="2px",
            width="100%",
            maxWidth="600px",
            margin="0 auto"
        )
    )
