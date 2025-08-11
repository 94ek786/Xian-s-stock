import requests

def get_tse_real_price(stock_id: str):#爬蟲抓台股即時資料
    url = f'https://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch=tse_{stock_id}.tw'
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    data = response.json()
    msg = data['msgArray'][0]

    return {
        'stock_id': msg['c'],
        'name': msg['n'],
        'price': msg['z'],     # 現價
        'bid_price': msg['b'],        # 買五檔價格（_分隔）
        'bid_volume': msg['g'],       # 買五檔數量（_分隔）
        'ask_price': msg['a'],        # 賣五檔價格（_分隔）
        'ask_volume': msg['f'],       # 賣五檔數量（_分隔）
    }

result = get_tse_real_price(24330)
print(result)