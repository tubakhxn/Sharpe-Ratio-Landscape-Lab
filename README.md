
## Developer/Creator
## tubakhxn

## What is this project about?
Sharpe Ratio Landscape Lab simulates thousands of random portfolios using synthetic asset returns and visualizes the efficient frontier and Sharpe ratio landscape. It helps you understand portfolio risk, return, and optimal allocation using animated, interactive charts.

## How to fork
1. Click the "Fork" button on GitHub (top right).
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/Sharpe-Ratio-Landscape-Lab.git
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the simulation:
   ```bash
   python main.py
   ```

## Project Files
- **main.py**: Entry point. Runs the simulation and visualization.
- **portfolio_generator.py**: Generates random portfolios and simulates asset returns.
- **metrics.py**: Computes expected return, volatility, and Sharpe ratio for each portfolio.
- **visualization.py**: Creates animated scatter plots and highlights key portfolios.
- **requirements.txt**: Lists required Python packages (numpy, matplotlib).
- **README.md**: Project instructions, info, and file explanations.

## Features
- Generate random portfolios from simulated asset returns
- Compute expected return, volatility, Sharpe ratio for each portfolio
- Visualize results as animated scatter landscape (X: volatility, Y: expected return, color: Sharpe ratio)
- Highlight maximum Sharpe, minimum variance, efficient frontier
- Quant dashboard visuals (dark background, colorful scatter)

## Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the simulation:
   ```bash
   python main.py
   ```

## Customization
- Edit `main.py` to change number of assets, portfolios, or risk free rate.

## Requirements
- Python 3.8+
- numpy
- matplotlib

## License
MIT
