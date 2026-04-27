from dash.dependencies import Input, Output, State
import dash


def register_panel_callbacks(app):
    # 默认的初始参数值
    DEFAULT_PARAMS = {
        "grid_col": 10,
        "grid_row": 10,
        "random_seed": "",
        "random_density": 0.2,
        "time_interval": 0.5,
    }

    @app.callback(
        Output("panel-params-cache", "data"),
        [
            Input("grid-col", "value"),
            Input("grid-row", "value"),
            Input("random-seed", "value"),
            Input("random-density", "value"),
            Input("time-interval", "value"),
        ],
        State("panel-params-cache", "data"),
        prevent_initial_call=True,
    )
    def update_panel_cache(
        grid_col, grid_row, random_seed, random_density, time_interval, current_data
    ):
        """
        监听所有面板输入，如果有任何变化，将当前的值保存到 dcc.Store (local storage) 中
        """
        # 如果是重置按钮触发的，此时可能各个输入正在变为默认值，这里也会保存这些默认值，是合理的。
        data = {
            "grid_col": grid_col
            if grid_col is not None
            else DEFAULT_PARAMS["grid_col"],
            "grid_row": grid_row
            if grid_row is not None
            else DEFAULT_PARAMS["grid_row"],
            "random_seed": random_seed
            if random_seed is not None
            else DEFAULT_PARAMS["random_seed"],
            "random_density": random_density
            if random_density is not None
            else DEFAULT_PARAMS["random_density"],
            "time_interval": time_interval
            if time_interval is not None
            else DEFAULT_PARAMS["time_interval"],
        }
        return data

    @app.callback(
        [
            Output("grid-col", "value"),
            Output("grid-row", "value"),
            Output("random-seed", "value"),
            Output("random-density", "value"),
            Output("time-interval", "value"),
        ],
        Input("reset-simulation", "nClicks"),
        State("panel-params-cache", "data"),
    )
    def restore_or_reset_panel_params(nClicks, cache_data):
        """
        初始化时从缓存恢复参数；
        如果点击了重置按钮，恢复到默认参数。
        """
        triggered_id = dash.ctx.triggered_id

        if triggered_id == "reset-simulation" and nClicks:
            # 点击重置按钮，返回默认值
            return (
                DEFAULT_PARAMS["grid_col"],
                DEFAULT_PARAMS["grid_row"],
                DEFAULT_PARAMS["random_seed"],
                DEFAULT_PARAMS["random_density"],
                DEFAULT_PARAMS["time_interval"],
            )

        # 页面初始加载时，如果有缓存则恢复缓存，否则返回默认值
        if cache_data:
            return (
                cache_data.get("grid_col", DEFAULT_PARAMS["grid_col"]),
                cache_data.get("grid_row", DEFAULT_PARAMS["grid_row"]),
                cache_data.get("random_seed", DEFAULT_PARAMS["random_seed"]),
                cache_data.get("random_density", DEFAULT_PARAMS["random_density"]),
                cache_data.get("time_interval", DEFAULT_PARAMS["time_interval"]),
            )

        return (
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
            dash.no_update,
        )

    @app.callback(
        Output("debug-panel", "visible"), Input("debug-panel-switch", "checked")
    )
    def toggle_debug_panel(checked):
        return checked
