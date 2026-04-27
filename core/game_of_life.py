import agentpy as ap

class Cell(ap.Agent):
    def setup(self):
        self.condition = 0
        self.next_condition = 0

    def step(self):
        # 获取周围邻居的状态和 (Moore neighborhood)
        neighbors = self.model.grid.neighbors(self)
        n_alive = sum([neighbor.condition for neighbor in neighbors])
        
        #  Conway's Game of Life 规则
        if self.condition == 1:
            if n_alive < 2 or n_alive > 3:
                self.next_condition = 0
            else:
                self.next_condition = 1
        else:
            if n_alive == 3:
                self.next_condition = 1
            else:
                self.next_condition = 0

    def update(self):
        self.condition = self.next_condition

class GameOfLifeModel(ap.Model):
    """
    基于 agentpy 的生命游戏模型
    参数:
        matrix: 初始 0/1 二维列表 (矩阵)
    """
    def setup(self):
        matrix = self.p.matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0]) if self.rows > 0 else 0

        # 创建环形网格 (Torus)
        self.grid = ap.Grid(self, (self.rows, self.cols), torus=True)
        
        # 创建细胞代理
        self.agents = ap.AgentList(self, self.rows * self.cols, Cell)
        
        # 将代理按顺序添加到网格
        self.grid.add_agents(self.agents, positions=None, random=False, empty=False)

        # 根据初始矩阵设置细胞的初始状态
        for agent in self.agents:
            pos = self.grid.positions[agent]
            # pos 是一个元组 (y, x) 或者是对应网格的坐标
            # agentpy Grid 的 positions 返回对应代理的坐标元组
            y, x = pos[0], pos[1]
            agent.condition = matrix[y][x]
            agent.next_condition = agent.condition

    def step(self):
        # 调用所有细胞的 step (计算下一状态)
        self.agents.step()
        # 调用所有细胞的 update (更新当前状态)
        self.agents.update()

    def get_matrix(self):
        """
        获取当前网格的 0/1 状态矩阵
        """
        matrix = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for agent in self.agents:
            pos = self.grid.positions[agent]
            matrix[pos[0]][pos[1]] = agent.condition
        return matrix
