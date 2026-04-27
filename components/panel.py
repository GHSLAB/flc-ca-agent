from dash import html, dcc
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style
from configs import PanelConfig

def render_panel():
    return fac.AntdCol(  # Panel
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
                        max=PanelConfig.grid_slider_max,
                        step=1,
                        value=10,
                        marks={i: str(i) for i in PanelConfig.grid_slider_marks},
                        style=style(width="100%", paddingBottom="20px"),
                    ),
                    fac.AntdText(
                        "网格行数 (Rows)", style=style(fontWeight="bold")
                    ),
                    fac.AntdSlider(
                        id="grid-row",
                        min=1,
                        max=PanelConfig.grid_slider_max,
                        step=1,
                        value=10,
                        marks={i: str(i) for i in PanelConfig.grid_slider_marks},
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
                        checked=False,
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
    )
