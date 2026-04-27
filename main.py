import dash
from dash import html, dcc, Input, Output, State
import feffery_antd_components as fac
import feffery_leaflet_components as flc
from feffery_dash_utils.style_utils import style

# 引入抽离的组件与回调
from components import (
    render_panel,
    render_debug_panel,
    render_map_panel,
)
from callbacks import register_all_callbacks

app = dash.Dash(__name__, backend="fastapi")


class MapConfig:
    init_center: dict = {"lng": 0, "lat": 0}
    init_zoom: int = 5


# ==============================================================================
# 应用布局构建
# ==============================================================================


app.layout = html.Div(
    [
        html.Div(id="message-container"),
        fac.AntdRow(
            [
                render_panel(),
                render_map_panel(),
            ],
            style=style(height="100%"),
        ),
        render_debug_panel(),
    ],
    style=style(height="100vh", position="relative", margin="0", padding="0"),
)


@app.callback(Output("debug-panel", "visible"), Input("debug-panel-switch", "checked"))
def toggle_debug_panel(checked):
    return checked


# 注册所有回调
register_all_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
