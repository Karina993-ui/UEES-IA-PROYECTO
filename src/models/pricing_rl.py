import numpy as np
from dataclasses import dataclass

@dataclass
class EnvConfig:
    price_grid: np.ndarray  # lista de precios posibles
    inv_levels: np.ndarray  # discretización simple de inventario
    demand_levels: np.ndarray  # buckets de demanda
    compet_levels: np.ndarray  # buckets de competencia
    holding_cost: float = 0.2  # costo mantener inventario por unidad
    unit_cost: float = 300.0   # costo base por unidad

class PricingEnv:
    def __init__(self, cfg: EnvConfig):
        self.cfg = cfg
        self.reset()

    def reset(self):
        self.inv = np.random.choice(self.cfg.inv_levels)
        self.dem_bucket = np.random.choice(self.cfg.demand_levels)
        self.compet_bucket = np.random.choice(self.cfg.compet_levels)
        return self._state()

    def _state(self):
        # index-based state tuple
        s = (
            int(np.argmin(np.abs(self.cfg.inv_levels - self.inv))),
            int(np.argmin(np.abs(self.cfg.demand_levels - self.dem_bucket))),
            int(np.argmin(np.abs(self.cfg.compet_levels - self.compet_bucket))),
        )
        return s

    def step(self, action_idx: int):
        price = self.cfg.price_grid[action_idx]
        # demanda simulada decreciente con precio + ruido + efecto competencia
        base_demand = max(self.dem_bucket - 0.05 * (price - self.cfg.price_grid.mean()), 0)
        comp_effect = -0.03 * (price - (self.cfg.price_grid.mean() - 10*(self.compet_bucket-1)))
        demand = max(base_demand + comp_effect + np.random.normal(0, 1), 0)
        sold = min(self.inv, int(demand))
        revenue = sold * price
        cost = sold * self.cfg.unit_cost + self.cfg.holding_cost * self.inv
        reward = revenue - cost
        # actualizar inventario y demanda/competencia al azar
        self.inv = max(self.inv - sold + np.random.randint(0, 5), 0)
        self.dem_bucket = np.clip(self.dem_bucket + np.random.randint(-1, 2), self.cfg.demand_levels.min(), self.cfg.demand_levels.max())
        self.compet_bucket = np.clip(self.compet_bucket + np.random.randint(-1, 2), self.cfg.compet_levels.min(), self.cfg.compet_levels.max())
        return self._state(), reward

def q_learning(env: PricingEnv, episodes=500, alpha=0.1, gamma=0.95, epsilon=0.1):
    nS = (len(env.cfg.inv_levels), len(env.cfg.demand_levels), len(env.cfg.compet_levels))
    nA = len(env.cfg.price_grid)
    Q = np.zeros(nS + (nA,))

    def idx(s): return s

    for ep in range(episodes):
        s = env.reset()
        done_steps = np.random.randint(15, 30)
        for t in range(done_steps):
            if np.random.rand() < epsilon:
                a = np.random.randint(nA)
            else:
                a = np.argmax(Q[idx(s)])
            s2, r = env.step(a)
            Q[idx(s) + (a,)] += alpha * (r + gamma * np.max(Q[idx(s2)]) - Q[idx(s) + (a,)])
            s = s2
    return Q

def greedy_policy(Q):
    return np.argmax(Q, axis=-1)

if __name__ == "__main__":
    # Demo rápida
    cfg = EnvConfig(
        price_grid=np.array([599, 699, 799, 899, 999, 1099]),
        inv_levels=np.array([0, 10, 20, 30, 40, 50]),
        demand_levels=np.array([0, 5, 10, 15, 20]),
        compet_levels=np.array([0, 1, 2, 3])
    )
    env = PricingEnv(cfg)
    Q = q_learning(env, episodes=300)
    pol = greedy_policy(Q)
    print("Política aprendida de ejemplo (shape):", pol.shape)
