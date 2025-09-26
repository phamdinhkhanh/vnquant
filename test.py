# 1. Test data loader
import vnquant.data as dt
# loader = dt.DataLoader('E1VFVN30', '2021-02-01','2021-04-02', data_source='VND', minimal=True)
# data = loader.download()
# print(data)

# loader = dt.DataLoader('E1VFVN30', '2021-02-01','2021-04-02', data_source='CAFE', minimal=True)
# data = loader.download()
# print(data)

# loader = dt.DataLoader(['VCB', 'TCB'], '2021-02-01','2021-04-02', data_source='CAFE', minimal=True, table_style='prefix')
# data = loader.download()
# print(data)

# 2. Test clone finance
# import vnquant.data as dt
# loader = dt.FinanceLoader('VND', '2019-06-02','2021-12-31', data_source='VND', minimal=True)
# data_business = loader.get_business_report()
# print(data_business.head())
# data_business.head().to_html('data_business.html')

# import vnquant.data as dt
# loader = dt.FinanceLoader('VND', '2019-06-02','2021-12-31', data_source='VND', minimal=True)
# data_finan = loader.get_finan_report()
# print(data_finan.head())
# data_finan.head().to_html('data_finan.html')


# import vnquant.data as dt
# loader = dt.FinanceLoader('VND', '2019-06-02','2021-12-31', data_source='VND', minimal=True)
# data_cash = loader.get_cashflow_report()
# print(data_cash.head())
# data_cash.head().to_html('data_cashflow.html')

# import vnquant.data as dt
# loader = dt.FinanceLoader('VND', '2019-06-02','2020-12-31', data_source='VND', minimal=True)
# data_basic = loader.get_basic_index()
# print(data_basic.head())
# data_basic.head().to_html('data_basic.html')

# 5. Test adjusted prices with different table styles
# print("=== Testing Adjusted Prices Implementation ===")

# # Test with table_style='levels' (default)
# print("\n1. Testing table_style='levels' with adjusted prices:")
# loader_levels = dt.DataLoader('VND', '2023-01-01', '2023-01-10', 
#                              data_source='CAFE', include_adjusted=True, 
#                              minimal=True, table_style='levels')
# data_levels = loader_levels.download()
# print("Columns available:", data_levels.columns.get_level_values(0).unique().tolist())
# print("Data shape:", data_levels.shape)
# print("Sample data:")
# print(data_levels.head(3))

# # Test with table_style='prefix' 
# print("\n2. Testing table_style='prefix' with adjusted prices:")
# loader_prefix = dt.DataLoader('VND', '2023-01-01', '2023-01-10',
#                              data_source='CAFE', include_adjusted=True,
#                              minimal=True, table_style='prefix')
# data_prefix = loader_prefix.download()
# print("Columns available:", [col for col in data_prefix.columns if 'adjusted' in col])
# print("Data shape:", data_prefix.shape)
# print("Sample adjusted columns:")
# adjusted_cols = [col for col in data_prefix.columns if 'adjusted' in col or 'adjustment_factor' in col]
# if adjusted_cols:
#     print(data_prefix[adjusted_cols].head(3))

# # Test with table_style='stack' (critical test)
# print("\n3. Testing table_style='stack' with adjusted prices:")
# loader_stack = dt.DataLoader('VND', '2023-01-01', '2023-01-10',
#                             data_source='CAFE', include_adjusted=True,
#                             minimal=True, table_style='stack')
# data_stack = loader_stack.download()
# print("Columns available:", data_stack.columns.tolist())
# print("Data shape:", data_stack.shape)
# print("Sample data with adjusted prices:")
# print(data_stack.head(3))

# # Test without adjusted prices for comparison
# print("\n4. Comparison - without adjusted prices:")
# loader_no_adj = dt.DataLoader('VND', '2023-01-01', '2023-01-10',
#                              data_source='CAFE', include_adjusted=False,
#                              minimal=True, table_style='stack')
# data_no_adj = loader_no_adj.download()
# print("Columns without adjusted:", data_no_adj.columns.tolist())
# print("Data shape:", data_no_adj.shape)

# # Test multiple symbols with stack
# print("\n5. Testing multiple symbols with stack and adjusted prices:")
# loader_multi = dt.DataLoader(['VND', 'VCB'], '2023-01-01', '2023-01-05',
#                             data_source='CAFE', include_adjusted=True,
#                             minimal=True, table_style='stack')
# data_multi = loader_multi.download()
# print("Multi-symbol data shape:", data_multi.shape)
# print("Unique codes:", data_multi['code'].unique())
# print("Sample multi-symbol data:")
# print(data_multi.head(6))

# import vnquant.plot as pl
# pl.vnquant_candle_stick_source(
#     symbol='VCB',
#     start_date='2019-06-02', end_date='2024-05-27',
#     colors=['blue', 'red'],
#     width=1600, height=1200,
#     show_advanced=['volume', 'macd', 'rsi'],
#     data_source='cafe', # not support vnd
# )

# from vnquant import plot as pl
# pl.vnquant_candle_stick(
#     data='VND',
#     title='VND symbol from 2019-09-01 to 2019-11-01',
#     xlab='Date', ylab='Price',
#     start_date='2019-09-01',
#     end_date='2019-11-01',
#     data_source='CAFE',
#     show_advanced=['volume', 'macd', 'rsi']
# )

# symbol,
#         start_date, end_date,
#         colors=['blue', 'red'],
#         width=800, height=600,
#         data_source='VND',
#         show_advanced = ['volume', 'macd', 'rsi'],

# import vnquant.plot as pl2
# import pandas as pd
# from datetime import datetime, timedelta

# # plot data based on stock symbol
# pl2.plot_data(data='VNM', start_date='2021-08-11', end_date='2021-10-13')
# pl2.plot_data(data='VNM', start_date=datetime.now()-timedelta(days=5), end_date=datetime.now())
# pl2.plot_data(data='VNM', show_advanced=['volume'], start_date=datetime.now()-timedelta(days=1), end_date=datetime.now())
# pl2.plot_data(data='VNM', WMA=[5, 10], show_advanced=['volume'], start_date=datetime.now() - timedelta(days=365), end_date=datetime.now())
# pl2.plot_data(data='VNM', WMA=[5, 10], show_advanced=['volume', 'macd'], start_date='2023-08-01', end_date='2023-10-13')
# pl2.plot_data(data='VNM', title='test plot', WMA=[5, 10], show_advanced=['volume', 'macd'], start_date='2023-04-01', end_date='2023-10-13')    
# pl2.plot_data(data='VNM', show_advanced=['volume'], start_date='2023-10-11', end_date='2023-10-13')

# # # plot data based on dataframe
# df = pd.read_csv(r'C:\Users\binh.truong\Code\vnquant\data.csv')
# pl2.plot_data(data=df, show_advanced=['volume', 'macd', 'rsi'])

# # plot data based on directory
# pl2.plot_data(r'C:\Users\binh.truong\Code\vnquant\data.csv')


