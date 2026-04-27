import dash
from dash import html, dcc, set_props
import feffery_antd_components as fac
import feffery_leaflet_components as flc
from feffery_dash_utils.style_utils import style

from components.grid import return_grid, create_rectangle
from components.axes import return_axes, create_polyline, create_circle
from callbacks import register_all_callbacks

app = dash.Dash(__name__, backend="fastapi")


class MapConfig:
    init_center: dict = {"lng": 0, "lat": 0}
    init_zoom: int = 5


# ==============================================================================
# 1. 基础图形生成函数 (Primitive Generators)
# ==============================================================================

# config配置各个图形的坐标、大小、颜色、形状
GRAPHICS_CONFIG = [
    # GRID 网格
    *return_grid(),
    # 坐标轴和原点
    *return_axes(),
]

# ==============================================================================
# 2. 图形工厂 (Graphics Factory)
# ==============================================================================


def render_graphics():
    """
    主渲染入口：遍历配置列表，调用对应的生成函数
    """
    all_elements = []
    for config in GRAPHICS_CONFIG:
        g_type = config.get("type")
        if g_type == "polyline":
            all_elements.extend(create_polyline(config))
        elif g_type == "circle":
            all_elements.extend(create_circle(config))
        elif g_type == "rectangle":
            all_elements.extend(create_rectangle(config))
    return all_elements


# ==============================================================================
# 3. 应用布局构建
# ==============================================================================


app.layout = html.Div(
    [
        # 缓存地图中心、缩放状态
        dcc.Store(id="map-state-cache", storage_type="local"),
        fac.AntdButton(
            "重置地图状态",
            id="clear-state-cache",
            type="primary",
            style=style(position="absolute", top="10px", right="10px", zIndex=1000),
        ),
        flc.LeafletMap(
            # 调用模板中的渲染函数，传入配置
            children=[
                flc.LeafletMapAction(id="map-action"),
                flc.LeafletMapListener(
                    id="map_listener", debug=False, initUpdate=False
                ),
                *render_graphics(),
            ],
            id="map",
            # 地图基础配置
            crs="simple",
            zoomControl=True,
            doubleClickZoom=False,
            maxZoom=10,
            minZoom=1,
            style=style(height="90%"),
        ),
        html.Div(
            id="map_listener_viewer",
            style=style(height="10%", fontSize="16px", fontFamily="sans-serif"),
        ),
    ],
    style=style(height="100vh", position="relative", margin="0", padding="0"),
)

# 注册所有回调
register_all_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
