import requests
import re
import time, uuid, binascii, os
from urllib.parse import urlencode
import os
try:
    from TikSign import Newparams, UserAgentTik, sign, xor, Argus
except:
    os.system("pip install TikSign==0.2.9999999")
    from TikSign import Newparams, UserAgentTik, sign, xor, Argus
    
from concurrent.futures import ThreadPoolExecutor as ThreadPoolX

ses = input("Enter Your TikTok SessionID : ")

params = {
    "_rticket": "@NTBgg",
    "manifest_version_code": "410803",
    "app_language": "ar",
    "app_type": "normal",
    "iid": "Ahmed",
    "app_package": "com.zhiliaoapp.musically.go",
    "channel": "googleplay",
    "device_type": "Redmi Note 8 Pro",
    "language": "ar",
    "host_abi": "arm64-v8a",
    "locale": "ar",
    "resolution": "1080*2220",
    "openudid": "Ahmed",
    "update_version_code": "410803",
    "ac2": "0",
    "cdid": "mahos",
    "sys_region": "EG",
    "os_api": "30",
    "timezone_name": "Asia/Aden",
    "dpi": "440",
    "carrier_region": "YE",
    "ac": "mobile",
    "os": "android",
    "device_id": "Hrani",
    "os_version": "11",
    "timezone_offset": "10800",
    "app_name": "musically_go",
    "ab_version": "41.8.3",
    "version_name": "41.8.3",
    "device_brand": "Redmi",
    "op_region": "YE",
    "ssmix": "a",
    "device_platform": "android",
    "build_number": "41.8.3",
    "region": "EG",
    "aid": "1340",
    "ts": "Ahmed",
    "webcast_sdk_version": "2640",
    "webcast_language": "ar",
    "webcast_locale": "ar_EG",
    "version_code": "270300"
}

class TikTok:
    def __init__(self, username: str):
        self.username = username.lstrip('@')
        self.ID, self.room = self.get_user_info()

    def get_user_info(self):        
        response = requests.get(f"https://www.tiktok.com/@{self.username}", headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    }, timeout=20)
        try:
            getting = response.text.split('webapp.user-detail"')[1].split('"RecommendUserList"')[0]
            ID = getting.split('id":"')[1].split('",')[0]
        except:
            ID = ""
        ss = re.search(r'"roomId"\s*:\s*"(\d+)"', response.text)
        room = ss.group(1) if ss else exit(print("User is NOT live"))
        return ID, room

    def enter_room(self):
        global params
        params.update(Newparams())
        payload = {
            'room_id': self.room,
            'hold_living_room': "1",
            'is_login': "1",
            'anchor_id': self.ID,
            'enter_method': "live_cover",
            'enter_source': "live_merge-live_cover",
        }
        ua = UserAgentTik(params)
        params["device_type"] = ua["type"]
        params["device_brand"] = ua["brand"]
        signs = sign(params=urlencode(params), payload=urlencode(payload))
        headers = {
              "User-Agent": ua["User-Agent"],
              "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
              'Accept-Encoding': "gzip",
              'rpc-persist-pyxis-policy-v-tnc': "1",
              'x-ss-dp': "1340",  
              'response-format': "json",
              'x-vc-bdturing-sdk-version': "2.3.15.i18n",
              'x-tt-store-region': "ye",
              'x-tt-store-region-src': "uid",  
              'Cookie': f"sessionid={ses}"      
                    }
        headers.update(signs)
        response = requests.post(
            "https://webcast16-normal-c-alisg.tiktokv.com/webcast/room/enter/",
            data=payload, headers=headers, params=params
        )
        if "nickname" in response.text or "bio_description" in response.text or "data" in response.text:
            print("[ # ] - Room Entered Successfully")
        else:
            print("Error")
            exit(0)

    def like(self, count=3, max_workers=10):
        global params
        while True:
            try:
                params.update({
                    "enter_from": "live_merge-live_cover",
                    '_rticket': int(round(time.time() * 1000)),
                    'cdid': str(uuid.uuid4()),
                    'ts': int(time.time()),
                    'openudid': binascii.hexlify(os.urandom(8)).decode(),
                })
                payload = {
                    'room_id': self.room,
                    'count': str(count)
                }

                def send_like():
                    signs = sign(params=urlencode(params), payload=urlencode(payload))
                    ua = UserAgentTik(params)
                    headers = {
                       "User-Agent": ua["User-Agent"],
                      "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                      'Accept-Encoding': "gzip",
                      'rpc-persist-pyxis-policy-v-tnc': "1",
                      'x-ss-dp': "1340",  
                      'response-format': "json",
                      'x-vc-bdturing-sdk-version': "2.3.15.i18n",
                      'x-tt-store-region': "ye",
                      'x-tt-store-region-src': "uid",  
                      'Cookie': f"sessionid={ses}"
                    }
                    headers.update(signs)
                    res = requests.post(
                        "https://webcast16-normal-c-alisg.tiktokv.com/webcast/room/like/",
                        data=payload, headers=headers, params=params
                    )
                    print(res.text)

                with ThreadPoolX(max_workers=max_workers) as executor:
                    for _ in range(max_workers):
                        executor.submit(send_like)
            except Exception as e:
                pass


username = input("Enter Username : ")
bot = TikTok(username)
bot.enter_room()
bot.like()
