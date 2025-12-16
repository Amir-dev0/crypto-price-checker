import requests
from bs4 import BeautifulSoup


print("-----Welcome-----")
print("Choose one of the option bellow")
print("Bitcoin : B")
print("Dollor : D")
print("Bitcoin/Toman : BT")
usrInput = input()
usrInput = usrInput.upper()


try:
    res = requests.get("https://coinmarketcap.com/currencies/bitcoin/", headers={"User-agent" : "Mozilla/5.0"}, timeout=10)

    soup = BeautifulSoup(res.text , "html.parser")

    priceB_span = soup.find("span", {"data-test": "text-cdp-price-display"})

    priceB = priceB_span.text
    priceB = str(priceB)
    priceB = float(priceB.replace("$", "").replace("," , ""))

            
        

except Exception as e:
    print(f"Error : {e}")

try:
    res2 = requests.get("https://www.tgju.org/profile/price_dollar_rl")
    text = res2.text
    soup2 = BeautifulSoup(str(text), "html.parser")

    priceD_span = soup2.find("span", attrs={"data-col": "info.last_trade.PDrCotVal"})
    priceD = priceD_span.get_text(strip=True)
    priceD = int(priceD.replace((","), ""))
    priceD = int(priceD /10)
        
    
except Exception as e:
    print(f"Eror : {e}")

priceBD = priceD*priceB    

if usrInput == 'B':
    print(f"Bitcoin price : {priceB:,}")
elif usrInput == 'D':
    print(f"Dollar price : {priceD:,}")
elif usrInput == 'BT':
    print(f"Bitcoin in Iran price : {priceBD:,}")
else:
    print("Unknow")
