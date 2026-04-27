from dash.dependencies import Input, Output, State
import dash
import feffery_antd_components as fac

def register_simulation_callbacks(app):
    @app.callback(
        [
            Output("sim-interval", "disabled"),
            Output("start-simulation", "children"),
            Output("message-container", "children")
        ],
        [
            Input("start-simulation", "nClicks"),
            Input("sim-auto-stop-signal", "data")
        ],
        State("sim-interval", "disabled"),
        prevent_initial_call=True
    )
    def toggle_simulation(n_clicks, stop_signal_step, is_disabled):
        """
        切换模拟的开始与暂停，并处理自动停止信号。
        """
        triggered_id = dash.ctx.triggered_id
        
        if triggered_id == "sim-auto-stop-signal":
            if stop_signal_step is not False and stop_signal_step is not None:
                # 收到自动停止信号，强制停止，并弹窗
                msg = fac.AntdMessage(
                    content=f"游戏结束！矩阵已无存活细胞。共演化了 {stop_signal_step} 步。",
                    type="info",
                    duration=5
                )
                return True, "开始模拟", msg
            return dash.no_update, dash.no_update, dash.no_update
            
        if n_clicks is None:
            return dash.no_update, dash.no_update, dash.no_update
            
        if is_disabled:
            # 当前是停止状态，点击后开始
            return False, "暂停模拟", dash.no_update
        else:
            # 当前是运行状态，点击后暂停
            return True, "开始模拟", dash.no_update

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
