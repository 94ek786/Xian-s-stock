import requests
import json

def get_tse_real_price(stock_id: str):
    url = f'https://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch=tse_{stock_id}.tw'
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    data = response.json()
    msg = data['msgArray'][0]

    return {
        'stock_id': msg['c'],
        'name': msg['n'],
        'price': float(msg['z']),     # 現價
        'bid_price': msg['b'],        # 買五檔價格（_分隔）
        'bid_volume': msg['g'],       # 買五檔數量（_分隔）
        'ask_price': msg['a'],        # 賣五檔價格（_分隔）
        'ask_volume': msg['f'],       # 賣五檔數量（_分隔）
    }

result = get_tse_real_price("2330")  # 台積電
print(result)