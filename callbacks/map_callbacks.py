import dash
from dash import set_props
from dash.dependencies import Input, Output

def register_map_callbacks(app):
    @app.callback(
        Output("map_listener_viewer", "children"),
        Input("map_listener", "_zoom"),
        Input("map_listener", "_center"),
    )
    def update_map_listener_viewer(zoom, center):
        """
        更新显示当前地图缩放和中心点
        """
        return f"当前缩放级别: {zoom}, \n当前中心: {center}"

    @app.callback(
        [
            Output("map-action", "mapActionConfig"),
            Output("map-state-cache", "data"),
        ],
        [
            Input("map_listener", "_center"),
            Input("map_listener", "_zoom"),
            Input("map-state-cache", "data"),
        ],
    )
    def sync_map_state(center, zoom, map_state_cache):
        """
        同步地图状态与缓存
        """
        if dash.ctx.triggered_id == "map_listener":
            return dash.no_update, {"center": center, "zoom": zoom}

        elif map_state_cache:
            return [
                {
                    "type": "set-view",
                    "center": map_state_cache["center"],
                    "zoom": map_state_cache["zoom"],
                },
                dash.no_update,
            ]

        return [
            {
                "type": "set-view",
                "center": [0, 0],
                "zoom": 6,
            },
            dash.no_update,
        ]

    @app.callback(Input("clear-state-cache", "nClicks"), prevent_initial_call=True)
    def clear_state_cache(nClicks):
        """
        清除地图状态缓存
        """
        if nClicks:
            set_props(
                "map-state-cache",
                {"data": None},
            )