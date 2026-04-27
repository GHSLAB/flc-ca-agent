from dash.dependencies import Input, Output, State
import dash

def register_simulation_callbacks(app):
    @app.callback(
        [
            Output("sim-interval", "disabled"),
            Output("start-simulation", "children")
        ],
        Input("start-simulation", "nClicks"),
        State("sim-interval", "disabled"),
        prevent_initial_call=True
    )
    def toggle_simulation(n_clicks, is_disabled):
        """
        切换模拟的开始与暂停
        """
        if n_clicks is None:
            return dash.no_update, dash.no_update
            
        if is_disabled:
            # 当前是停止状态，点击后开始
            return False, "暂停模拟"
        else:
            # 当前是运行状态，点击后暂停
            return True, "开始模拟"

    @app.callback(
        Output("sim-interval", "interval"),
        Input("time-interval", "value")
    )
    def update_interval(time_interval):
        """
        根据面板的时间间隔滑块，更新定时的毫秒数
        """
        if time_interval is None:
            return dash.no_update
        return int(time_interval * 1000)
