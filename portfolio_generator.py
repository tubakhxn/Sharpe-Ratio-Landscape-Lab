"""
Portfolio Generator
Generates random portfolios from simulated asset returns.
"""
import numpy as np

def generate_portfolios(num_assets, num_portfolios):
    # Simulate asset returns (mean and covariance)
    np.random.seed(42)
    means = np.random.uniform(0.05, 0.15, num_assets)
    cov = np.random.uniform(0.001, 0.03, (num_assets, num_assets))
    cov = (cov + cov.T) / 2
    np.fill_diagonal(cov, np.random.uniform(0.01, 0.04, num_assets))
    asset_returns = np.random.multivariate_normal(means, cov, 1000)
    
    portfolios = []
    for _ in range(num_portfolios):
        weights = np.random.dirichlet(np.ones(num_assets))
        portfolios.append(weights)
    return np.array(portfolios), asset_returns
