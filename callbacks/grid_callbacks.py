from dash.dependencies import Input, Output, State, MATCH

def register_grid_callbacks(app):
    @app.callback(
        Output({"type": "grid-rect", "index": MATCH}, "pathOptions"),
        Input({"type": "grid-rect", "index": MATCH}, "nClicks"),
        State({"type": "grid-rect", "index": MATCH}, "pathOptions"),
        prevent_initial_call=True,
    )
    def toggle_rect_style(nClicks, pathOptions):
        """
        点击矩形时切换样式
        """
        if nClicks:
            if pathOptions.get("fillColor") == "red":
                # 恢复默认样式
                pathOptions["fillColor"] = "transparent"
                pathOptions["fillOpacity"] = 0.1
            else:
                # 设置高亮样式
                pathOptions["fillColor"] = "red"
                pathOptions["fillOpacity"] = 0.5
        return pathOptions