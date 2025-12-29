"""
台灣姓氏排名 API 模組 (替代方案)

從政府資料開放平臺 (data.gov.tw) 讀取 CSV 格式的姓氏統計資料
這能解決內政部原有 REST API 憑證過期或不穩定的問題。
"""

import csv
import io
import requests
import urllib3

# 停用 SSL 警告 (針對某些 macOS 憑證問題)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# 112年度姓氏排名資料下載網址 (data.gov.tw 資源 ID: 126774)
CSV_URL = "https://opdadm.moi.gov.tw/api/v1/no-auth/resource/api/dataset/5D318346-EDFF-42C7-B914-946665D483F5/resource/518C706C-F1C5-4B61-A3EC-70A2EDFB75DA/download"


def get_api(age_group: str = "15~64歲", limit: int = None):
    """
    從政府開放資料平台取得姓氏統計資料 (CSV 格式)

    Returns:
        tuple: (names, nums, ranks, years) 四個列表
    """
    names = []
    nums = []
    ranks = []
    years = []

    try:
        # 使用 verify=False 解決部分環境下的 SSL 憑證驗證問題
        response = requests.get(CSV_URL, timeout=15, verify=False)
        response.raise_for_status()
        
        response.encoding = 'utf-8-sig'
        f = io.StringIO(response.text)
        reader = csv.DictReader(f)
        
        for record in reader:
            if record.get("age") == age_group:
                names.append(record.get("lastname", ""))
                nums.append(int(record.get("population", 0)))
                ranks.append(int(record.get("ranking", 0)))
                years.append(record.get("statistic_yyy", "N/A"))

        if limit is not None:
            names = names[:limit]
            nums = nums[:limit]
            ranks = ranks[:limit]
            years = years[:limit]

    except requests.exceptions.RequestException as e:
        print(f"錯誤：資料讀取失敗 - {e}")
    except Exception as e:
        print(f"錯誤：解析資料時發生錯誤 - {e}")

    return names, nums, ranks, years