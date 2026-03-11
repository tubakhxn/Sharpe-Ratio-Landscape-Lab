"""
Sharpe Ratio Landscape Lab
Entry point for simulation and visualization.
"""

from portfolio_generator import generate_portfolios
from metrics import compute_metrics
from visualization import plot_landscape

if __name__ == "__main__":
    # Default parameters
    num_assets = 5
    num_portfolios = 5000
    risk_free_rate = 0.02
    
    # Generate random portfolios
    portfolios, asset_returns = generate_portfolios(num_assets, num_portfolios)
    
    # Compute metrics
    metrics = compute_metrics(portfolios, asset_returns, risk_free_rate)
    
    # Visualize
    plot_landscape(metrics, portfolios, asset_returns, risk_free_rate, num_assets, num_portfolios)
