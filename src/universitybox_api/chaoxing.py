import requests
import json
import fastapi
from bs4 import BeautifulSoup

LOGIN_URL = "https://passport2.chaoxing.com/fanyalogin"
USER_INFO_URL = "https://www.chaoxing.com/engine2/header/user-info"
CLASSES_URL = "https://mooc2-ans.chaoxing.com/mooc2-ans/visit/courselistdata"

login = requests.post(LOGIN_URL, data={"uname": "", "password": ""})

for cookie in login.cookies:
    print(cookie)

user_info = requests.get(USER_INFO_URL, cookies=login.cookies)
print(user_info.text)

