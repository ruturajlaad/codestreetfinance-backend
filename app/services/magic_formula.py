"""
Magic Formula Investing service
Refactored from user's provided code
"""
import pandas as pd
from yahooquery import Ticker
from typing import List, Dict
import time
import logging

logger = logging.getLogger(__name__)

# Cache expiration time (6 hours in seconds)
CACHE_EXPIRY = 6 * 60 * 60

# Store cache timestamp and data
_cache_data = None
_cache_timestamp = None

TICKERS = [
    "POWERGRID.NS",
    "TITAN.NS",
    "HDFCLIFE.NS",
    "M&M.NS",
    "BPCL.NS",
    "NTPC.NS",
    "BRITANNIA.NS",
    "HEROMOTOCO.NS",
    "BAJAJFINSV.NS",
    "TATAMOTORS.NS",
    "BAJAJ-AUTO.NS",
    "ITC.NS",
    "NESTLEIND.NS",
    "SBIN.NS",
    "CIPLA.NS",
    "HINDUNILVR.NS",
    "COALINDIA.NS",
    "BAJFINANCE.NS",
    "LT.NS",
    "ASIANPAINT.NS",
    "TATACONSUM.NS",
    "INDUSINDBK.NS",
    "TCS.NS",
    "SBILIFE.NS",
    "ONGC.NS",
    "SUNPHARMA.NS",
    "HCLTECH.NS",
    "EICHERMOT.NS",
    "APOLLOHOSP.NS",
    "MARUTI.NS",
    "ICICIBANK.NS",
    "AXISBANK.NS",
    "JSWSTEEL.NS",
    "LTIM.NS",
    "TECHM.NS",
    "KOTAKBANK.NS",
    "RELIANCE.NS",
    "GRASIM.NS",
    "UPL.NS",
    "DIVISLAB.NS",
    "TATASTEEL.NS",
    "WIPRO.NS",
    "ULTRACEMCO.NS",
    "INFY.NS",
    "ADANIENT.NS",
    "BHARTIARTL.NS",
    "DRREDDY.NS",
    "ADANIPORTS.NS",
    "HDFCBANK.NS",
    "HINDALCO.NS"
]


def calculate_magic_formula() -> List[Dict]:
    """
    Calculate Magic Formula ranking for Nifty 50 stocks.
    
    Returns:
        List of dictionaries with ticker, metrics, and rankings
    """
    global _cache_data, _cache_timestamp
    
    # Check cache validity
    current_time = time.time()
    if _cache_data is not None and _cache_timestamp is not None:
        if current_time - _cache_timestamp < CACHE_EXPIRY:
            logger.info("Returning cached Magic Formula results")
            return _cache_data
    
    logger.info("Calculating Magic Formula (cache expired or missing)")
    
    results_df = pd.DataFrame(columns=["EBIT", "EnterpriseValue", "NetFixedAssets", "NetWorkingCap", "EarningYield", "ROIC"])
    
    # Create an empty list to store the results
    all_data = []
    processed_tickers = []  # Track which tickers were successfully processed
    
    for ticker in TICKERS:
        try:
            stock = Ticker(ticker)
            
            # Getting the Data
            Bigd = stock.all_financial_data()
            valm = stock.valuation_measures
            latest_val = valm.iloc[3]
            latest_year_data = Bigd.iloc[3]
            
            # Create a DataFrame for the latest year data
            ticker_data = pd.DataFrame(latest_year_data).transpose()
            
            # Add the ticker as a column
            ticker_data["Ticker"] = ticker
            
            # Append the data for this ticker to the all_data list
            all_data.append(ticker_data)
            
            # Extract and store EnterpriseValue for this ticker
            enterprise_value = latest_val.get("EnterpriseValue")
            all_data[-1]["EnterpriseValue"] = enterprise_value
            
            processed_tickers.append(ticker)
            
        except Exception as e:
            logger.warning(f"Error processing ticker {ticker}: {str(e)}")
            continue
    
    if not all_data:
        logger.error("No data collected from any ticker")
        return []
    
    # Concatenate all DataFrames in the list into one DataFrame
    final_data = pd.concat(all_data, ignore_index=False)
    final_data1 = final_data.T
    
    # EBIT
    ebit_values = final_data1.loc['EBIT']
    # EnterpriseValue
    EV = final_data1.loc["EnterpriseValue"]
    # Net fixed assets
    net_fixed_assets = final_data1.loc['NetTangibleAssets']
    # Net working capital
    CA = final_data1.loc['CurrentAssets']
    CL = final_data1.loc['CurrentLiabilities']
    
    net_working_capital = CA - CL
    
    # Magic formula calculation
    Ernyld = ebit_values / EV  # earning yield
    temp = net_fixed_assets + net_working_capital
    rico = ebit_values / temp
    
    # Create results dataframe - index will come from ebit_values (which corresponds to concatenation order)
    results_df = pd.DataFrame()
    results_df["EBIT"] = ebit_values
    results_df["EnterpriseValue"] = EV
    results_df["NetFixedAssets"] = net_fixed_assets
    results_df["NetWorkingCap"] = net_working_capital
    results_df["EarningYield"] = Ernyld
    results_df["ROIC"] = rico
    
    # Map index to ticker names
    # The index of results_df corresponds to the position in the concatenated data (0, 1, 2...)
    # which matches the order in processed_tickers
    ticker_map = {i: ticker for i, ticker in enumerate(processed_tickers)}
    results_df.index = results_df.index.map(lambda x: ticker_map.get(x, x))
    
    # Ranking for EY
    results_df["Combrank"] = results_df["EarningYield"].rank(ascending=False, na_option='bottom') + results_df["ROIC"].rank(ascending=False, na_option='bottom')
    results_df["Magic_rank"] = results_df["Combrank"].rank(method='first')
    value_stocks = results_df.sort_values("Magic_rank")
    
    # Convert to list of dictionaries for API response
    result_list = []
    for ticker, row in value_stocks.iterrows():
        result_list.append({
            "ticker": ticker,
            "ebit": float(row["EBIT"]) if pd.notna(row["EBIT"]) else None,
            "enterpriseValue": float(row["EnterpriseValue"]) if pd.notna(row["EnterpriseValue"]) else None,
            "netFixedAssets": float(row["NetFixedAssets"]) if pd.notna(row["NetFixedAssets"]) else None,
            "netWorkingCap": float(row["NetWorkingCap"]) if pd.notna(row["NetWorkingCap"]) else None,
            "earningYield": float(row["EarningYield"]) if pd.notna(row["EarningYield"]) else None,
            "roic": float(row["ROIC"]) if pd.notna(row["ROIC"]) else None,
            "combinedRank": float(row["Combrank"]) if pd.notna(row["Combrank"]) else None,
            "magicRank": float(row["Magic_rank"]) if pd.notna(row["Magic_rank"]) else None,
        })
    
    # Update cache
    _cache_data = result_list
    _cache_timestamp = current_time
    
    logger.info("Magic Formula calculation completed successfully")
    return result_list

