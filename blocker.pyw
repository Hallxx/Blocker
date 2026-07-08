import time 
from datetime import datetime as dt

host_temp = r"C:\Users\alrag\OneDrive\Escritorio\ALEX\Programming\Mega curso python\Bonus App 2"
host_path = r"C:\Windows\System32\drivers\etc\hosts"
redirect="127.0.0.1"
blocker_list=["www.facebook.com","facebook.com","www.instagram.com","instagram.com"]

while True:
    if dt(dt.now().year, dt.now().month, dt.now().day, 12) < dt.now() < dt(dt.now().year, dt.now().month, dt.now().day, 16):
        print("working")
        with open(host_path, 'r+') as file:
            content = file.read()
            for blocked in blocker_list:
                if blocked in content:
                    pass
                else:
                    file.write(redirect+" "+blocked+"\n")
    else:
        with open(host_path, 'r+') as file:
            content = file.readlines()
            file.seek(0)
            for line in content:
                if not any(blocked in line for blocked in blocker_list):
                    file.write(line)
            file.truncate()
        print("Fun")
    time.sleep(5)