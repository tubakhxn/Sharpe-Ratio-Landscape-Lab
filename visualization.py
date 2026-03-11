"""
Visualization
Plot efficient frontier and Sharpe ratio landscape using Plotly.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def plot_landscape(metrics, portfolios, asset_returns, risk_free_rate, num_assets, num_portfolios):
    returns = np.array([m['return'] for m in metrics])
    vols = np.array([m['volatility'] for m in metrics])
    sharpes = np.array([m['sharpe'] for m in metrics])

    max_sharpe_idx = np.argmax(sharpes)
    min_var_idx = np.argmin(vols)

    # Efficient frontier
    ef_points = sorted(zip(vols, returns), key=lambda x: x[0])
    ef_curve = []
    last_return = -np.inf
    for v, r in ef_points:
        if r > last_return:
            ef_curve.append((v, r))
            last_return = r
    ef_vols, ef_returns = zip(*ef_curve)

    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor('black')
    ax.set_facecolor('black')
    ax.set_title('Sharpe Ratio Landscape', color='white')
    ax.set_xlabel('Volatility (Risk)', color='white')
    ax.set_ylabel('Expected Return', color='white')
    ax.tick_params(colors='white')

    # Animated scatter
    scatter = ax.scatter([], [], c=[], cmap='viridis', s=6, alpha=0.8)
    colorbar = plt.colorbar(scatter, ax=ax, label='Sharpe Ratio')
    colorbar.ax.yaxis.set_tick_params(color='white')
    colorbar.ax.set_title('Sharpe Ratio', color='white')
    colorbar.ax.set_facecolor('black')

    def update(frame):
        n = min(frame * 100, len(vols))
        ax.clear()
        ax.set_facecolor('black')
        ax.set_title('Sharpe Ratio Landscape', color='white')
        ax.set_xlabel('Volatility (Risk)', color='white')
        ax.set_ylabel('Expected Return', color='white')
        ax.tick_params(colors='white')
        sc = ax.scatter(vols[:n], returns[:n], c=sharpes[:n], cmap='viridis', s=6, alpha=0.8)
        # Highlight max Sharpe
        ax.scatter(vols[max_sharpe_idx], returns[max_sharpe_idx], c='red', s=80, marker='*', label='Max Sharpe')
        # Highlight min variance
        ax.scatter(vols[min_var_idx], returns[min_var_idx], c='blue', s=80, marker='D', label='Min Variance')
        # Efficient frontier
        ax.plot(ef_vols, ef_returns, color='orange', linewidth=2, label='Efficient Frontier')
        ax.legend(facecolor='black', edgecolor='white', labelcolor='white')
        return sc,

    anim = FuncAnimation(fig, update, frames=int(len(vols)/100)+1, interval=80, blit=False, repeat=False)
    plt.show()
