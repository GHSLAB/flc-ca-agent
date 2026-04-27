import dash
from dash import html, dcc, Input, Output, State
import feffery_antd_components as fac
import feffery_leaflet_components as flc
from feffery_dash_utils.style_utils import style

from components.grid import create_rectangle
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
        html.Div(id="message-container"),
        fac.AntdRow(
            [
                fac.AntdCol(  # Panel
                    [
                        html.Div(id="message-container"),
                        dcc.Store(id="panel-params-cache", storage_type="local"),
                        dcc.Store(id="sim-auto-stop-signal", data=False),
                        fac.AntdSpace(
                            [
                                fac.AntdTitle("Game of Life", level=4),
                                fac.AntdDivider("网格参数"),
                                fac.AntdText(
                                    "网格列数 (Columns)", style=style(fontWeight="bold")
                                ),
                                fac.AntdSlider(
                                    id="grid-col",
                                    min=1,
                                    max=20,
                                    step=1,
                                    value=10,
                                    marks={i: str(i) for i in [1, 5, 10, 15, 20]},
                                    style=style(width="100%", paddingBottom="20px"),
                                ),
                                fac.AntdText(
                                    "网格行数 (Rows)", style=style(fontWeight="bold")
                                ),
                                fac.AntdSlider(
                                    id="grid-row",
                                    min=1,
                                    max=20,
                                    step=1,
                                    value=10,
                                    marks={i: str(i) for i in [1, 5, 10, 15, 20]},
                                    style=style(width="100%", paddingBottom="20px"),
                                ),
                                fac.AntdText(
                                    "随机种子", style=style(fontWeight="bold")
                                ),
                                fac.AntdInput(id="random-seed"),
                                fac.AntdText(
                                    "随机密度", style=style(fontWeight="bold")
                                ),
                                fac.AntdSlider(
                                    id="random-density",
                                    min=0,
                                    max=1,
                                    step=0.1,
                                    value=0.2,
                                    marks={
                                        i / 10: str(i / 10) for i in range(0, 11, 2)
                                    },
                                    style=style(width="100%", paddingBottom="20px"),
                                ),
                                fac.AntdButton(
                                    "生成网格", id="generate-grid", type="primary"
                                ),
                                fac.AntdButton("重置参数", id="reset-simulation"),
                                fac.AntdDivider("模拟参数"),
                                fac.AntdText(
                                    "时间间隔 (s)", style=style(fontWeight="bold")
                                ),
                                fac.AntdSlider(
                                    id="time-interval",
                                    min=0.5,
                                    max=2.0,
                                    step=0.5,
                                    value=0.5,
                                    marks={
                                        i / 10: f"{i / 10}s" for i in range(5, 21, 5)
                                    },
                                    style=style(width="100%", paddingBottom="20px"),
                                ),
                                fac.AntdCheckbox(
                                    id="auto-stop", label="自动停止", checked=True
                                ),
                                fac.AntdButton(
                                    "开始模拟", id="start-simulation", type="primary"
                                ),
                                fac.AntdDivider("开发选项"),
                                fac.AntdSwitch(
                                    id="debug-panel-switch",
                                    checked=True,
                                    checkedChildren="Debug",
                                    unCheckedChildren="Debug",
                                ),
                            ],
                            direction="vertical",
                            style=style(width="calc(100% - 30px)", height="100%"),
                        ),
                    ],
                    span=5,
                    style=style(padding="15px"),
                ),
                fac.AntdCol(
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
                ),
            ],
            style=style(height="100%"),
        ),
        fac.AntdDrawer(
            id="debug-panel",
            title="开发调试面板",
            placement="right",
            width=500,
            mask=False,
            visible=True,
            children=[
                html.H3(
                    "地图对应的 0/1 数据矩阵", style={"textAlign": "center"}
                ),
                dcc.Store(id="grid-matrix-data"),
                html.Pre(
                    id="matrix-viewer",
                    style=style(
                        backgroundColor="#2d2d2d",
                        color="#f8f8f2",
                        padding="20px",
                        borderRadius="5px",
                        overflowX="auto",
                        maxHeight="70vh",
                        overflowY="auto",
                        fontSize="14px",
                        fontFamily="Consolas, monospace",
                    ),
                ),
                html.Div(
                    id="map_listener_viewer",
                    style=style(
                        height="10%", fontSize="16px", fontFamily="sans-serif", marginTop="10px"
                    ),
                ),
            ]
        ),
    ],
    style=style(height="100vh", position="relative", margin="0", padding="0"),
)


@app.callback(
    Output("debug-panel", "visible"),
    Input("debug-panel-switch", "checked")
)
def toggle_debug_panel(checked):
    return checked


# 注册所有回调
register_all_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
