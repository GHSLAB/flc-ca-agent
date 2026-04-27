from dash import html, dcc
import feffery_antd_components as fac
import feffery_leaflet_components as flc
from feffery_dash_utils.style_utils import style
from .axes import return_axes, create_polyline, create_circle
from .grid import create_rectangle

# ==============================================================================
# 1. 基础图形配置
# ==============================================================================



# config配置各个图形的坐标、大小、颜色、形状
GRAPHICS_CONFIG = [
    # 坐标轴和原点
    *return_axes(),
]

def render_graphics():
    """
    主渲染入口：遍历配置列表，调用对应的生成函数
    """
    generator_map = {
        "polyline": create_polyline,
        "circle": create_circle,
        "rectangle": create_rectangle,
    }

    all_elements = []
    for config in GRAPHICS_CONFIG:
        g_type = config.get("type")
        generator = generator_map.get(g_type)
        if generator:
            all_elements.extend(generator(config))

    return all_elements


# ==============================================================================
# 2. 地图面板组件
# ==============================================================================

def render_map_panel():
    return fac.AntdCol(
        [  # 缓存地图中心、缩放状态
            dcc.Store(id="map-state-cache", storage_type="local"),
            dcc.Interval(id="sim-interval", interval=500, disabled=True),
            dcc.Store(id="sim-step-store", data=0),
            fac.AntdButton(
                "重置地图状态",
                id="clear-state-cache",
                type="primary",
                style=style(
                    position="absolute",
                    top="10px",
                    right="10px",
                    zIndex=1000,
                ),
            ),
            html.Div(
                id="step-display",
                children="当前步数: 0",
                style=style(
                    position="absolute",
                    top="10px",
                    left="60px",
                    zIndex=1000,
                    backgroundColor="rgba(255, 255, 255, 0.8)",
                    padding="5px 10px",
                    borderRadius="4px",
                    fontWeight="bold",
                    fontSize="16px",
                    border="1px solid #ccc",
                    pointerEvents="none",
                ),
            ),
            flc.LeafletMap(
                # 调用模板中的渲染函数，传入配置
                children=[
                    flc.LeafletMapAction(id="map-action"),
                    flc.LeafletMapListener(
                        id="map_listener", debug=False, initUpdate=False
                    ),
                    *render_graphics(),
                    flc.LeafletFeatureGroup(id="grid-layer"),
                ],
                id="map",
                # 地图基础配置
                crs="simple",
                zoomControl=True,
                doubleClickZoom=False,
                maxZoom=10,
                minZoom=1,
                style=style(height="100%"),
            ),
        ],
        span=19,
    )