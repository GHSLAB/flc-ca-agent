from dash.dependencies import Input, Output, State, MATCH, ALL
import dash
import random

from components.grid import return_grid, create_rectangle

def register_grid_callbacks(app):
    @app.callback(
        Output({"type": "grid-rect", "index": MATCH}, "pathOptions"),
        Input({"type": "grid-rect", "index": MATCH}, "nClicks"),
        State({"type": "grid-rect", "index": MATCH}, "pathOptions"),
        prevent_initial_call=True,
    )
    def toggle_rect_style(map_clicks, pathOptions):
        """
        点击地图矩形时切换样式
        """
        if pathOptions is None:
            pathOptions = {}

        is_highlighted = pathOptions.get("fillColor") == "red"
        
        if is_highlighted:
            pathOptions["fillColor"] = "transparent"
            pathOptions["fillOpacity"] = 0.1
        else:
            pathOptions["fillColor"] = "red"
            pathOptions["fillOpacity"] = 0.5
            
        return pathOptions

    @app.callback(
        [
            Output("grid-layer", "children"),
            Output("sim-step-store", "data"),
            Output("step-display", "children"),
            Output("sim-auto-stop-signal", "data")
        ],
        [
            Input("grid-col", "value"),
            Input("grid-row", "value"),
            Input("generate-grid", "nClicks"),
            Input("sim-interval", "n_intervals")
        ],
        [
            State("random-seed", "value"),
            State("random-density", "value"),
            State("grid-matrix-data", "data"),
            State("sim-step-store", "data"),
            State("auto-stop", "checked")
        ]
    )
    def update_grid_size(cols, rows, gen_clicks, n_intervals, seed, density, matrix_data, current_step, auto_stop):
        """
        根据滑块控制动态生成网格矩阵，并支持根据随机种子和密度生成随机方块，
        以及处理生命游戏模拟步进更新。
        """
        if cols is None or rows is None:
            return dash.no_update, dash.no_update, dash.no_update, dash.no_update
            
        triggered_id = dash.ctx.triggered_id
        
        # 默认使用当前的行列重新生成配置
        configs = return_grid(rows=rows, cols=cols)
        
        step_val = current_step if current_step is not None else 0
        stop_signal = dash.no_update
        
        if triggered_id == "generate-grid":
            step_val = 0  # 重新生成网格时，重置步数为0
            if density is None:
                density = 0.5
                
            if seed:
                try:
                    random.seed(int(seed))
                except ValueError:
                    random.seed(seed)
            else:
                random.seed()
                
            for config in configs:
                if random.random() < density:
                    config["pathOptions"]["fillColor"] = "red"
                    config["pathOptions"]["fillOpacity"] = 0.5
                else:
                    config["pathOptions"]["fillColor"] = "transparent"
                    config["pathOptions"]["fillOpacity"] = 0.1
                    
        elif triggered_id == "sim-interval" and matrix_data is not None:
            # 模拟步进
            from core.game_of_life import GameOfLifeModel
            # matrix_data 可能是由 html.Pre 呈现前的纯矩阵，由于目前 update_matrix_data 直接返回 matrix 数组
            # 我们可以将 matrix_data 作为初始状态传给模型
            model = GameOfLifeModel(parameters={"matrix": matrix_data})
            model.setup()
            model.step()
            new_matrix = model.get_matrix()
            step_val += 1
            
            # 将 new_matrix 的状态写回 config
            # config 的顺序是从 min_x 到 max_x，再从 min_y 到 max_y
            min_x, max_x = -cols // 2, cols // 2 + (cols % 2)
            min_y, max_y = -rows // 2, rows // 2 + (rows % 2)
            
            idx = 0
            is_all_zero = True
            for x in range(min_x, max_x):
                for y in range(min_y, max_y):
                    row_idx = max_y - y
                    col_idx = x - min_x
                    # 这里要注意矩阵行索引是否会越界
                    if row_idx < len(new_matrix) and col_idx < len(new_matrix[0]):
                        is_alive = new_matrix[row_idx][col_idx]
                        if is_alive:
                            configs[idx]["pathOptions"]["fillColor"] = "red"
                            configs[idx]["pathOptions"]["fillOpacity"] = 0.5
                            is_all_zero = False
                        else:
                            configs[idx]["pathOptions"]["fillColor"] = "transparent"
                            configs[idx]["pathOptions"]["fillOpacity"] = 0.1
                    idx += 1
            
            if auto_stop and is_all_zero:
                # 触发终止信号，并传递结束时的步数
                stop_signal = step_val
                
        elif triggered_id in ("grid-col", "grid-row"):
             # 当修改行列数时，重置步数
             step_val = 0
        
        all_rects = []
        for config in configs:
            all_rects.extend(create_rectangle(config))
            
        return all_rects, step_val, f"当前步数: {step_val}", stop_signal

    @app.callback(
        [
            Output("matrix-viewer", "children"),
            Output("grid-matrix-data", "data")
        ],
        Input({"type": "grid-rect", "index": ALL}, "pathOptions"),
        State({"type": "grid-rect", "index": ALL}, "id"),
    )
    def update_matrix_data(path_options_list, ids):
        """
        根据网格状态生成 0/1 二维数组
        """
        if not ids:
            return dash.no_update, dash.no_update

        # 计算网格边界范围
        xs = [int(id_dict["index"].split("_")[0]) for id_dict in ids]
        ys = [int(id_dict["index"].split("_")[1]) for id_dict in ids]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        cols = max_x - min_x + 1
        rows = max_y - min_y + 1

        # 初始化 0 矩阵
        matrix = [[0 for _ in range(cols)] for _ in range(rows)]

        for path_opt, id_dict in zip(path_options_list, ids):
            x = int(id_dict["index"].split("_")[0])
            y = int(id_dict["index"].split("_")[1])

            # 映射到矩阵索引：地图上 y 越大越靠上，但在矩阵（屏幕显示）中行索引越小
            row_idx = max_y - y
            col_idx = x - min_x

            if path_opt and path_opt.get("fillColor") == "red":
                matrix[row_idx][col_idx] = 1

        # 格式化为美观的字符串展示
        matrix_str = "[\n" + ",\n".join(["  " + str(row) for row in matrix]) + "\n]"
        
        return matrix_str, matrix