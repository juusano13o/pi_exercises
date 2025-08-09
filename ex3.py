import pandas as pd
import numpy as np
import pmdarima as pm
import matplotlib.pyplot as plt


def read_stock_csv(path):
  df = pd.read_csv(path, parse_dates=['Date'], dayfirst=False)
  df = df.sort_values('Date').reset_index(drop=True)
  df['Close'] = (df['Close'] - df['Close'].mean()) / df['Close'].std()

  #plot
  df['Close'].plot(kind='line', marker='o')
  plt.xlabel('Index')
  plt.ylabel('Value')
  plt.title('Plot from DataFrame')
  plt.grid(True)
  plt.show()

  week_df = pd.DataFrame([df.iloc[i] for i in range(len(df)) if i % 5 == 0])
  return week_df[['Date', 'Close']].reset_index(drop=True).dropna()
  # return df[['Date', 'Close']].reset_index(drop=True).dropna()


def train_test_split(df, test_size=0.2):
  n = len(df)
  split = int(np.ceil(n * (1 - test_size)))
  train = df.iloc[:split].copy().reset_index(drop=True)
  test = df.iloc[split:].copy().reset_index(drop=True)
  return train, test 


def fit_arima_auto(y_train, max_p=5, max_q=5):
  model = pm.auto_arima(y_train, start_p=0, start_q=0, max_p=max_p, max_q=max_q,
                        seasonal=False, stationary=True, information_criterion='aic')
  return ('ARIMA{}'.format(model.order), model)
  

def arima_forecast_price(model):
  fc = model.predict()
  print(fc)


def evaluate_stock(df, test_size=0.2, arima_max_p=3, arima_max_q=3):
  train, test = train_test_split(df, test_size=test_size)
  last_price_train= float(train['Close'].iloc[-1])
  train = np.asarray(train['Close'])
  try:
    ar_label, ar_model = fit_arima_auto(train, max_p=arima_max_p, max_q=arima_max_q)
    print(ar_label)
  except Exception as e:
    return {'error': f'ARIMA fit failed: {e}'}
  
  steps = len(test)
  try:
    arima_forecast_price(ar_model)

  except Exception as e:
    return {'error': f'ARIMA forecast failed: {e}'}
  


if __name__ == '__main__':
  df = read_stock_csv('./data/FPT.csv')
  # print(df['Close'].dtype)
  print(df)
  print(evaluate_stock(df))