import requests
import json
import os
import time
from datetime import datetime

def get_tse_real_price(stock_url: str):#爬蟲抓台股即時資料
    url = f'https://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch={stock_url}.tw'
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

def price_c():#判斷有沒有到達目標價
    if HorL == 0:
        if float(result['price']) <= float(target):
            return True
    else:
        if float(result["price"]) >= float(target):
            return True
    return False

def is_market_open():#判斷是否開市
    now = datetime.now()
    if now.weekday() >= 5:
        return False  # 週六、週日
    return (now.hour == 9 and now.minute >= 0) or \
           (9 < now.hour < 13) or \
           (now.hour == 13 and now.minute <= 30)

webhook_url = "https://discord.com/api/webhooks/1401655334585765969/62H8Xkv7kvoba1XtTFKSpgAHzgIy0Zf73lc4HldoBmuskWygPgJQP74A5mcRHBBgazKC"
stopstr = ['stop', 'exit', '停', 'close']
HL = [  ['低於','Lower','lower', '低','l','L'],
        ['高於','Higher','higher','高','h','H']
        ]

#setting------------------------------------------------------------------------------------------------------------------------------------------------------------------------
print("可用關鍵字")
print(stopstr)
print(HL)
loop = 0
while loop != 1:
    stock_ID = input("輸入台股ID：")
    if stock_ID in stopstr:
        os._exit(0)
    try:
        try:
            tse_otc = "tse_"
            result = get_tse_real_price("tse_" + stock_ID)
        except:
            tse_otc = "otc_"
            result = get_tse_real_price("otc_" + stock_ID)
        print(result['price'])
        loop = 1
    except Exception as e:
        print("你個傻掰沒有這個股票，或者是這程式壞了")
while loop != 0:
    HorL = input("高於 or 低於：")
    if HorL in HL[0]:
        HorL = 0
        loop = 0
    elif HorL in HL[1]:
        HorL = 1
        loop = 0
    elif HorL in stopstr:
        os._exit(0)
    else:
        print("你個傻掰不要亂打")
while loop != 1:
    target = input("目標價格：")
    if target in stopstr:
        os._exit(0)
    try:
        target = float(target)
        loop = 1
    except:
        pass
print("當股票"+ str(stock_ID) + "價格" + HL[HorL][0] + str(target) + "時進行通知")
if input("輸入數字(1)以確認，輸入其他則關閉程式") == "1":
    print("開始執行")
else:
    os._exit(0)
error = 0
mining = 0

#main--------------------------------------------------------------------------------------------------------------------------------------------------------------------
while (loop != 2 and error < 3):
    try:
        if is_market_open():
            if mining == 1:
                mining = 0
            loop1 = 0
            while loop1 != 1:
                result = get_tse_real_price(tse_otc + stock_ID)
                print(result['price'])
                try:
                    result['price'] = float(result['price'])
                    loop1 = 1
                except:
                    time.sleep(5)
            p = price_c()
            #print(result["price"])
            if p:
                loop = 2
                continue
            time.sleep(5)  # 每 60 秒抓一次
        elif mining == 0:
            mining = 1
            message = {
                "content": "非交易時間了暫停抓取資料，" + result['name'] + "收盤價為" + str(result['price']) + "\n不關程式的話開盤後會自動啟用"
            }
            requests.post(webhook_url, json=message)
        else:
            #print("ass")
            time.sleep(60)
        error = 0
    except Exception as e:
        print(e)
        error = error + 1
        time.sleep(100)  # 若錯誤，自動延長間隔避免封鎖

if error == 3:
    message = {
        "content": "抓取資料時多次失敗，有可能被鎖IP了XD，這邊請你晚點重開程式或者找人處理\n代碼在這https://github.com/94ek786/Xian-s-stock"
    }
else:
    message = {
        "content": "現在" + result["name"] + "的價格為" + str(result["price"]) + "\n" + HL[HorL][0] + "或等於目標價" + str(target)
    }

response = requests.post(webhook_url, json=message)

if response.status_code == 204:
    print("✅ 訊息成功傳送到 Discord")
else:
    print(f"❌ 傳送失敗: {response.status_code}, {response.text}")
