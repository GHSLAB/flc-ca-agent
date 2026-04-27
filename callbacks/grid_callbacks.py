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
        Output("grid-layer", "children"),
        [
            Input("grid-col", "value"),
            Input("grid-row", "value"),
            Input("generate-grid", "nClicks")
        ],
        [
            State("random-seed", "value"),
            State("random-density", "value")
        ]
    )
    def update_grid_size(cols, rows, nClicks, seed, density):
        """
        根据滑块控制动态生成网格矩阵，并支持根据随机种子和密度生成随机方块
        """
        if cols is None or rows is None:
            return dash.no_update
            
        configs = return_grid(rows=rows, cols=cols)
        
        # 处理随机生成逻辑
        triggered_id = dash.ctx.triggered_id
        if triggered_id == "generate-grid":
            # 确保密度值有效
            if density is None:
                density = 0.5
                
            # 设置随机种子
            if seed:
                try:
                    # 如果输入的是数字，则转为整数作为种子
                    random.seed(int(seed))
                except ValueError:
                    # 否则将字符串转为哈希值作为种子
                    random.seed(seed)
            else:
                # 每次点击如果没有种子，则重置为当前系统时间（保证随机性）
                random.seed()
                
            # 为每个网格块随机生成颜色
            for config in configs:
                # density 的概率变为红色
                if random.random() < density:
                    config["pathOptions"]["fillColor"] = "red"
                    config["pathOptions"]["fillOpacity"] = 0.5
                else:
                    config["pathOptions"]["fillColor"] = "transparent"
                    config["pathOptions"]["fillOpacity"] = 0.1
        
        all_rects = []
        for config in configs:
            all_rects.extend(create_rectangle(config))
            
        return all_rects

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