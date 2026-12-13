
import requests
import os
import psutil
from datetime import datetime
import psutil 

G = "\033[92m"
Y = "\033[93m"
C = "\033[96m"
W = "\033[97m"
R = "\033[91m"
X = "\033[0m"

os.system("clear")

print(G + """
       .--------.
      / .------. \\
     / /        \\ \\
     | |        | |
     | |        | |
    _| |________| |_
  .' |_|        |_| '.
  |   IP TRACKER      |
  |    TOOL v1.0      |
  '------------------'
""" + X)

print(Y + "TIME : " + G +
      datetime.now().strftime("%I:%M:%S %p"))

print(Y + "DATE : " + G +
      datetime.now().strftime("%d %b %Y"))

print(Y + "BATT : " + G + "Check Termux API")

print(Y + "STAT : " + G + "ONLINE")

disk = psutil.disk_usage("/")

print(Y + "DISK : " + G +
      str(round(disk.used / (1024**3), 1)) +
      " GB USED")

ram = psutil.virtual_memory()

print(Y + "RAM  : " + G +
      str(round(ram.used / (1024**3), 1)) +
      " GB / " +
      str(round(ram.total / (1024**3), 1)) +
      " GB")

print(C + "=" * 45 + X)
print()


ip = input("Enter Target IP Address: ")

req = requests.get("http://ip-api.com/json/" + ip)

text = req.json()

print(f"IP Address : {text['query']}")
print(f"Country : {text['country']}")
print(f"Country Code : {text['countryCode']}")
print(f"Region : {text['regionName']}")
print(f"City : {text['city']}")
print(f"District : {text.get('district', 'N/A')}")
print(f"Zip Code : {text['zip']}")
print(f"Latitude : {text['lat']}")
print(f"Longitude : {text['lon']}")
print(f"Timezone : {text['timezone']}")
print(f"Internet Provider : {text['isp']}")
print(f"Organisation : {text['org']}")
print(f"ASN : {text['as']}")
