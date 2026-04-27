from dash import html, dcc
import feffery_antd_components as fac
from feffery_dash_utils.style_utils import style

def render_debug_panel():
    return fac.AntdDrawer(
        id="debug-panel",
        title="开发调试面板",
        placement="right",
        width=600,
        mask=False,
        visible=False,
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
                    fontSize="14px",
                    fontFamily="sans-serif",
                    marginTop="10px",
                    wordWrap="break-word",
                    wordBreak="break-all",
                    whiteSpace="pre-wrap",
                    backgroundColor="#f5f5f5",
                    padding="10px",
                    borderRadius="4px",
                    maxHeight="20vh",
                    overflowY="auto",
                ),
            ),
        ]
    )
