"""
Metrics
Computes expected return, volatility, Sharpe ratio for portfolios.
"""
import numpy as np

def compute_metrics(portfolios, asset_returns, risk_free_rate):
    means = np.mean(asset_returns, axis=0)
    cov = np.cov(asset_returns, rowvar=False)
    results = []
    for weights in portfolios:
        port_return = np.dot(weights, means)
        port_vol = np.sqrt(np.dot(weights.T, np.dot(cov, weights)))
        sharpe = (port_return - risk_free_rate) / port_vol if port_vol > 0 else 0
        results.append({
            'return': port_return,
            'volatility': port_vol,
            'sharpe': sharpe,
            'weights': weights
        })
    return results
