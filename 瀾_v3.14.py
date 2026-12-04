# -*- coding: utf-8 -*-
"""
瀾 Swell v3.12　　Made by Rs
──────────────────────────────────────────
看盤小工具：台指期（日盤／夜盤自動切換）、加權指數、自選台股與 ETF、美股個股與指數，可分群組

資料來源（皆為網站背後的非正式介面，網站改版時程式可能要跟著修改）
  ‧ 台指期報價與 1 分 K   ─ 期交所行情網站 mis.taifex.com.tw
  ‧ 加權指數、個股報價    ─ 證交所基本市況報導 mis.twse.com.tw（約每 5 秒更新）
  ‧ 加權指數 1 分 K       ─ 證交所
  ‧ 個股 1 分 K           ─ Yahoo 股市；抓不到時改為從程式開啟後自行累積
  ‧ 美股報價、1 分 K、盤前盤後 ─ Yahoo Finance（正規時段每 10 秒以上、盤前盤後每 15 秒更新）
  ※ 抓資料出錯時，程式會在同一個資料夾寫出「瀾_debug.txt」，貼給 Claude 協助修正。

需要的套件
  ‧ pywebview（主視窗用網頁技術畫）。第一次執行時如果沒裝，程式會自動安裝後重新開啟。
  ‧ 打包成 exe 後就什麼都不用裝。

操作
  ‧ 上方分頁：全部／各群組，點一下切換；分頁很多時可以用滾輪左右捲
  ‧ 點卡片：放大走勢（滑鼠移到線上看每分鐘價格）；Esc 或左上「‹」回到儀表板
  ‧ 拖曳卡片：調整目前分頁的順序（每個群組各自記住）
  ‧ 右鍵卡片或卡片右上「⋯」：放大走勢、加入群組（可複選、可直接新增群組）、移出群組（在「全部」則是刪除這檔）、
              新增個股、排序與顯示、設定、縮成迷你條、結束程式
  ‧ 分頁列右邊「＋」新增群組、排序按鈕打開「排序與顯示」；卡片區最後一格「＋ 新增個股」
  ‧ 右上角：時鐘（每秒跳）、資料狀態小圓點、「?」說明、齒輪設定
      ─ 小圓點：抓到新資料時閃一下；超過兩輪沒更新變空心；出錯變空心加「!」（滑鼠移上去看原因）；
              收盤後變灰並標「休市」
  ‧ 設定（右側抽屜）：主題（深色／淺色／跟隨系統）、版面（卡片／清單）、漲跌配色、文字配色、走勢圖縱軸範圍、線條顏色、顯示成交量、
              更新頻率、台指期夜盤漲跌基準、迷你條（大小、透明度、行距、最上層、回到右下角）、主視窗最上層
  ‧ 排序與顯示：「勾選表」一次設定每檔在哪些群組；「排序」拖曳排序群組與群組內容、新增／複製／改名／刪除群組
  ‧ 按視窗的 ✕：縮成右下角的迷你條（無邊框）
      ─ 拖曳中間移動；拉邊框或四角等比縮放（拉的那邊跟著滑鼠，對面固定）；雙擊回到主視窗
      ─ Ctrl＋滾輪調透明度；收盤後名稱後面標「收」
      ─ 右鍵：開啟主視窗、切換群組、設定、結束程式
      ─ 取消「保持最上層」時，工作列會留一個程式圖示，點它可叫回主視窗

打包成 exe
  ‧ 與本檔同一個資料夾放「打包成EXE.bat」，雙擊即可，完成後在 dist 資料夾產生 瀾.exe
  ‧ 或手動：pip install pyinstaller pywebview，再執行 python 瀾_v3.12.py --build-exe

價格小數位數（依升降單位）
  ‧ 一般股票：未滿 50 元兩位、50～未滿 500 元一位、500 元以上整數
  ‧ ETF（股號 00 開頭）：一律兩位；加權指數兩位；台指期整數
  ‧ 漲跌點數跟著價格走，今天與昨收跨級距時取位數多的那邊；漲跌幅兩位

漲跌比較基準
  ‧ 加權指數、個股：昨日收盤價
  ‧ 台指期日盤：前一日結算價
  ‧ 台指期夜盤：日盤結算價（期交所算法，預設），設定裡可改成日盤收盤價

免責聲明
  ‧ 本程式資料擷取自公開網站，非即時行情，可能有數秒至數十秒延遲或誤差；實際報價請以交易所及券商資訊為準。
  ‧ 相關資訊非供投資建議，建議不要輕易投資。

設定存在同資料夾的「瀾_設定.json」。
第一次開啟時，若有舊版的「潮汐_設定.json」（或更舊的「Rs股票賺大錢_設定.json」、「Rs發大財_設定.json」）會自動沿用。

v3.14 更新
  ‧ 第一次開啟的預設改成：淺色主題、卡片、小字、上方列可收合（先展開）、單色、現價跟漲跌配色、
    文字低調白、底色冷白（深色時墨黑）、縱軸自動、線條跟漲跌配色、顯示成交量、5 秒更新、
    迷你條大小 70%、透明度 90%、行距緊密、保持最上層；關閉方式兩邊都是關閉前詢問
  ‧ 已經有設定檔的人不受影響
v3.13 更新
  ‧ 迷你條的漲跌與漲跌幅數字改成跟現價一樣大（顏色稍淡），縮小後也看得清楚
  ‧ 新增「關閉方式」：主視窗 ✕ 可選縮成小視窗／直接結束／關閉前詢問；迷你條 ✕ 可選直接結束／關閉前詢問（預設都是詢問）
      ─ 詢問視窗可勾「記住這次的選擇」，之後可在 設定 › 關閉方式 中更改；設定最下面也有「結束程式」
  ‧ 「紅的喜氣」改成現成的漲跌配色（排在國際色後面），取代粉紅；原本選粉紅的改成粉紫
  ‧ 漲跌自訂三格改成：金青、霧色、抹茶紅豆（沒改過的格子會自動換成新預設）
  ‧ 色票改成 12×12：12 個色相、由淺到深，最下面一列是灰；滑過去會放大並顯示色碼
  ‧ 自訂的色塊預設收起來，要點「調色 ▸」才展開，設定畫面清爽很多
v3.12 更新
  ‧ 自訂色改成每個地方三格：漲跌配色、文字配色、底色（文字、底色深淺主題各三格），各有預設名稱與顏色
      ─ 漲跌：紅的喜氣（漲跌平全紅，大跌的日子用）、金青、霧色
      ─ 文字：薄荷、玫瑰、琥珀；底色（深色）：深紫、酒紅、石板灰；底色（淺色）：杏色、粉霧、淡紫
      ─ 每格可以用鉛筆改名（最多 6 個字）、可以「恢復預設」（6 秒內可復原）
      ─ 舊版存的自訂色會放進第 3 格，名稱「我的自訂」
  ‧ 挑顏色改成先跳出 6×6 色票（依用途與深淺主題挑過，不怕挑到看不清楚的），最下面「全色域…」才是完整調色盤
  ‧ 文字自訂預設只挑一個顏色，程式依底色自動算出三層；每格可以切換成「三層分別調」
  ‧ 啟動圖的 SWELL 縮到跟「瀾」同寬
v3.11 更新
  ‧ 新增「現價顏色」：跟文字配色（預設）／跟漲跌配色；主視窗卡片、清單、放大走勢與迷你條一起套用（單色模式下沒差別，選項變淡）
  ‧ 漲跌配色、文字配色、底色選預設組時，多一個「以○○為基礎微調」：把這組複製到自訂再開始調；
    原本的自訂會被取代，下方提示可在 6 秒內按「復原」找回
  ‧ 免責聲明第二行改成跟第一行一樣大
v3.10 更新
  ‧ 免責聲明改寫：說明資料擷取自公開網站、非即時、可能延遲或誤差，以交易所及券商為準；
    最後一行「相關資訊非供投資建議，建議不要輕易投資。」；啟動圖改成「資料非即時，請以官方報價為準」
  ‧ 新增「底色」：深色主題 墨黑／深海藍／墨綠／咖啡、淺色主題 冷白／米白／淡藍灰／淡綠灰，再加自訂；
    卡片、線條、選單會依底色自動搭配，兩個主題各自記住；Windows 11 標題列與迷你條也跟著換
  ‧ 文字配色改成：中性灰、低調白（對比更低、更柔）、奶茶、冰藍、薰衣草、自訂，色調比之前明顯
v3.9 更新（改名「瀾 Swell」）
  ‧ 程式改名為「瀾 Swell」：檔名「瀾_vX.py」、打包出來是「瀾.exe」、設定檔「瀾_設定.json」
  ‧ 第一次開啟時自動沿用舊的「潮汐_設定.json」（更舊的 Rs股票賺大錢、Rs發大財 設定也一樣）
  ‧ 啟動圖改成「瀾 SWELL」；LOGO 維持三道浪
v3.8 更新
  ‧ 新增美股：在「新增個股」輸入美股代號（AAPL、NVDA、BRK.B…），字母開頭的就當美股；
    美股指數有快捷按鈕：道瓊、那斯達克、S&P 500、費半
      ─ 卡片主要顯示代號，小字是英文簡稱；價格兩位小數，沒有漲跌停
      ─ 大價格是正規時段的價格（盤前、盤後時就是前一次正規時段的收盤），
        下面多一行「盤前／盤後 最新價 漲跌 漲跌幅」
      ─ 走勢圖只畫正規時段（台灣時間冬令 22:30–05:00、夏令 21:30–04:00，日光節約與美股假日自動跟著 Yahoo）
      ─ 量柱單位是「股」（盤前盤後沒有量；費半指數沒有量）
      ─ 漲跌配色跟台股統一
v3.7 更新
  ‧ 上方列的「自動隱藏」改成「可收合」：點最上方中間的扁箭頭展開（卡片往下推，不會被蓋住），
    展開後箭頭在上方列下緣、變成向上，再點一下收起；會記住上次是展開還是收起
  ‧ 視窗變窄時，卡片與清單的字跟著縮小；再窄時清單先收起走勢小圖、再收起名稱下的小字，數字一定留著
  ‧ 清單右邊數字欄的寬度改成跟著這個分頁最長的數字，走勢圖往右補滿，不再空一大塊
v3.6 更新
  ‧ 加上免責聲明：第一次開啟時跳出一次（按「我知道了」後不再出現）；設定最下面「Made by Rs」下方常駐；
    啟動圖下方一行「資訊僅供參考，不構成投資建議」
v3.5 更新
  ‧ 啟動圖縮小
  ‧ 迷你條的現價改用文字配色（跟名稱同一層），只有箭頭、漲跌點數、漲跌幅照漲跌配色上色
  ‧ 卡片與清單可以調大小：小／標準／大（設定「外觀」，或在主視窗按 Ctrl＋滾輪）
  ‧ 上方列（分頁、時鐘、按鈕）可以「自動隱藏」：滑鼠移到視窗最上緣才滑出來
  ‧ 漲跌配色拿掉「柔和」（原本選柔和的改成經典紅綠）；新增「國際色」（漲綠跌紅）與「藍色系」
v3.4 更新（少用右鍵也能操作）
  ‧ 分頁列右邊加「＋」（新增群組）與排序按鈕（打開「排序與顯示」）
  ‧ 卡片區最後一格「＋ 新增個股」：輸入股號；在群組裡時也能從清單勾選加入
  ‧ 卡片與放大走勢加「⋯」（滑鼠移上去才出現），內容跟右鍵選單一樣
  ‧ 主視窗右上角加「縮成迷你條」按鈕
  ‧ 迷你條：滑鼠移上去右上角浮出「□ 開啟主視窗」「✕ 結束程式」；可勾選「顯示股票代號」（設定、右鍵都能切換）
  ‧ 迷你條預覽：從迷你條打開設定時迷你條不會藏起來，關掉設定就回到迷你條；
    在主視窗調迷你條或配色時，迷你條會浮出來當預覽，關掉設定就收起來
v3.3 更新
  ‧ 放大走勢下方加上每分鐘成交量的量柱（台指期：口；個股：張；加權指數：成交金額，億元）
      ─ 量柱用文字配色的「輔助」色，滑鼠停的那一根稍微亮一點；右邊標出當天最大的一根
      ─ 滑鼠移到圖上，提示多顯示那一分鐘的量
      ─ 設定「走勢圖」可以關掉「顯示成交量」（預設開）；卡片、清單、迷你條不變
v3.2 更新
  ‧ 走勢圖新增「線條顏色」：跟漲跌配色（預設，昨收上方漲色、下方跌色）／跟文字配色（整條線、填色、
    線尾圓點都用文字配色的色調，漲跌顏色只留在數字上）；單色模式下兩者一樣，選項會變淡
v3.1 更新
  ‧ 新增「文字配色」：中性灰（預設）、暖白、冷灰藍、淡紫灰、自訂
      ─ 全部文字分三層：主要（價格、標題）、次要（名稱、選單）、輔助（代號、時間、小字），三層可以分別自訂
      ─ 深色、淺色主題各自記住自訂的顏色；自訂顏色太接近底色時會提醒
      ─ 單色模式的漲跌那一行跟著「主要」、走勢線跟著「主要＋次要」；迷你條的名稱與數字跟著「次要」
  ‧ 漲跌配色的「自訂」改成獨立的選項：按下去就是選到「自訂」；第一次會從目前看到的顏色開始改，
    調過之後會記住，換到別的配色再按回「自訂」還是你那組（文字配色的自訂也一樣）；
    粉紫、粉紅、珊瑚薄荷、橘藍也各自是一個選項，不再借用「自訂」存放
v3.0 更新（改名「潮汐 Tide」，由 Rs股票賺大錢 v2.7 改版）
  ‧ 主視窗整個重新設計，改用網頁技術畫：字體、圓角、走勢線都更細緻；迷你條維持原樣
  ‧ 新 LOGO（三道由淺到深的浪）與啟動圖；小尺寸圖示自動換成兩道粗浪
  ‧ 版面可選「卡片」或「清單」；數字加粗、▲▼ 放大，平盤不顯示箭頭
  ‧ 彩色配色只染漲跌那一行與走勢線，介面維持中性灰；新增柔和、粉紫、粉紅、珊瑚薄荷、橘藍、自訂
  ‧ 右上角改成每秒跳動的時鐘＋資料狀態小圓點；新增「?」說明
  ‧ 設定改成右側抽屜；右鍵選單、對話框、排序與顯示都改成同一套風格
  ‧ 卡片可以直接拖曳排序
  ‧ 標題列顏色跟著主題（Windows 11）
  ‧ 主視窗會記住位置與大小
v2.x（Rs股票賺大錢）
  ‧ 群組分頁、一檔可在多個群組、排序與顯示、價格依升降單位顯示小數、迷你條縮放與透明度、
    主題與配色、Pillow 平滑走勢線、打包成 exe 等
"""

import base64
import json
import os
import queue
import re
import subprocess
import sys
import tempfile
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from datetime import datetime, timedelta, timezone

APP_NAME = "瀾"
APP_EN = "Swell"
VERSION = "3.14"
AUTHOR = "Made by Rs"
DISCLAIMER = "本程式資料擷取自公開網站，非即時行情，可能有數秒至數十秒延遲或誤差；實際報價請以交易所及券商資訊為準。"
DISCLAIMER2 = "相關資訊非供投資建議，建議不要輕易投資。"
IS_WIN = sys.platform == "win32"

TZ = timezone(timedelta(hours=8))           # 台灣時間

TAIFEX_API = "https://mis.taifex.com.tw/futures/api/"
TAIFEX_WEB = "https://mis.taifex.com.tw/futures/"
TWSE_INFO = "https://mis.twse.com.tw/stock/api/getStockInfo.jsp"
TWSE_OHLC = "https://mis.twse.com.tw/stock/data/mis_ohlc_TSE.txt"
TWSE_WEB = "https://mis.twse.com.tw/stock/index"
YF_CHART = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1m&range=1d"   # 美股
US_LIVE = 15                                # 美股盤前盤後的更新間隔（秒）；正規時段跟著更新頻率，最少 10 秒
US_PER_CYCLE = 4                            # 每輪最多抓幾檔美股（分散負擔）
YAHOO_CHART = ("https://tw.stock.yahoo.com/_td-stock/api/resource/"
               "FinanceChartService.ApacLibraCharts;symbols=%5B%22{sym}%22%5D;type=tick")

REFRESH_CHOICES = (5, 10, 30)               # 報價更新間隔（秒）；證交所本身每 5 秒更新一次
DEFAULT_REFRESH = 5
IDLE_REFRESH = 60                           # 全部休市時的檢查間隔（秒）
CHART_LIVE = {"fut": 30, "index": 30, "stock": 60}   # 交易中重抓整段 1 分 K 的間隔（秒）
CHART_IDLE = 600                            # 休市時重抓 1 分 K 的間隔（秒）
YAHOO_PER_CYCLE = 4                         # 每輪最多抓幾檔個股走勢（分散負擔）

BASE_DIR = os.path.dirname(os.path.abspath(sys.argv[0]))
SETTINGS_FILE = os.path.join(BASE_DIR, "瀾_設定.json")
OLD_SETTINGS_FILES = [os.path.join(BASE_DIR, "潮汐_設定.json"),
                      os.path.join(BASE_DIR, "Rs股票賺大錢_設定.json"),
                      os.path.join(BASE_DIR, "Rs發大財_設定.json")]
DEBUG_FILE = os.path.join(BASE_DIR, "瀾_debug.txt")

THEME_NAMES = {"dark": "深色", "light": "淺色", "system": "跟隨系統"}
MODE_NAMES = {"mono": "單色", "color": "經典紅綠", "intl": "國際色", "joy": "紅的喜氣", "purple": "粉紫",
              "coral": "珊瑚薄荷", "orange": "橘藍", "blue": "藍色系", "custom": "自訂"}
LAYOUTS = ("cards", "list")
RANGE_NAMES = {"center": "昨收中心", "limit": "漲跌停", "auto": "自動"}
DEFAULT_FLAT = "#B4B8BF"                    # 平盤的淡灰
COLOR_PRESETS = [                           # 現成的漲跌配色：(代號, 名稱, 漲, 跌, 平盤)
    ("joy", "紅的喜氣", "#F0494B", "#F0494B", "#F0494B"),        # 漲跌平全紅：大跌的日子用
    ("purple", "粉紫", "#C8A0EB", "#8060C8", DEFAULT_FLAT),
    ("coral", "珊瑚薄荷", "#FF7A6B", "#3CCFAE", DEFAULT_FLAT),
    ("orange", "橘藍", "#FF9F43", "#28AABE", DEFAULT_FLAT),
]
PRESET_COLORS = {p[0]: list(p[2:]) for p in COLOR_PRESETS}

# 主視窗（網頁）的預設底色
WINDOW_BG = {"dark": "#0E1013", "light": "#F6F7F9"}
# 底色選項：每個主題各四組＋自訂（卡片、線條等會依底色自動算）
BG_PRESETS = {
    "dark": [("ink", "墨黑", "#0E1013"), ("navy", "深海藍", "#0C1420"), ("green", "墨綠", "#0D1612"),
             ("coffee", "咖啡", "#17120E")],
    "light": [("cold", "冷白", "#F6F7F9"), ("cream", "米白", "#F7F3EA"), ("bluegray", "淡藍灰", "#EEF2F6"),
              ("greengray", "淡綠灰", "#EFF3EF")],
}

# 文字配色：每組分深色、淺色主題，各三層（主要、次要、輔助）
TEXT_PRESETS = {
    "neutral": ("中性灰", {"dark": ["#DFE1E4", "#A2A7AE", "#6B7079"], "light": ["#2F343B", "#6A7079", "#8C929B"]}),
    "low": ("低調白", {"dark": ["#C6C9CD", "#959AA1", "#6C717A"], "light": ["#4A4F57", "#767C85", "#999FA7"]}),
    "warm": ("奶茶", {"dark": ["#F2E6CF", "#C4B08E", "#8A7A60"], "light": ["#3D2F1E", "#7D6545", "#A8936F"]}),
    "cool": ("冰藍", {"dark": ["#D6E6F7", "#93AFCF", "#5F7A99"], "light": ["#1E3350", "#4D6A8F", "#7E95B3"]}),
    "lilac": ("薰衣草", {"dark": ["#E7DCF5", "#B3A0CF", "#7C6C99"], "light": ["#3A2852", "#6E5891", "#9787B0"]}),
}
TEXT_MODES = list(TEXT_PRESETS) + ["custom"]

# ── 迷你條（tkinter）用的配色：沿用 v2.7 ──
MINI_THEMES = {
    "dark": dict(BG="#101317", FG="#E8EAED", SOFT="#AEB4BB", MUTED="#7A828C",
                 REF_LINE="#3B424C", BORDER="#2A3038"),
    "light": dict(BG="#FFFFFF", FG="#1F2328", SOFT="#4B535C", MUTED="#7A828C",
                  REF_LINE="#B4BAC2", BORDER="#D0D5DB"),
}
UPDOWN = {                                  # (漲, 跌)
    ("dark", "color"): ("#F0494B", "#2DBE6C"),
    ("dark", "intl"): ("#2DBE6C", "#F0494B"),       # 國際色：漲綠跌紅
    ("dark", "blue"): ("#6CB8FF", "#3D73E0"),       # 藍色系：亮的天藍漲、深藍跌
    ("light", "color"): ("#D93025", "#188038"),
    ("light", "intl"): ("#188038", "#D93025"),
    ("light", "blue"): ("#2E8FE6", "#1F4FB0"),
}
MINI_BASE = (13, 9)                         # 倍率 1.0 時的字級（價格, 其他）
MINI_SCALE_RANGE = (0.6, 3.0)
MINI_SPACINGS = {"tight": ("緊密", 0), "normal": ("標準", 3), "loose": ("寬鬆", 7)}   # 每行上下多留的像素（倍率 1.0 時）
TIGHT = dict(bd=0, padx=0, pady=0, highlightthickness=0)   # 迷你條文字：不要預設外框與內距，行高貼著字
ALL = 0                                     # 「全部」分頁的群組編號

if IS_WIN:
    F_UI, F_NUM, F_BIG = "Microsoft JhengHei UI", "Segoe UI", "Segoe UI Semibold"
else:
    F_UI, F_NUM, F_BIG = "Noto Sans CJK TC", "DejaVu Sans", "DejaVu Sans"


def mix(a, b, t):
    """兩個 #RRGGBB 顏色混合：t=0 是 a，t=1 是 b"""
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(ca, cb))


def text_layers(base, bg):
    """文字配色只挑一個顏色時，依底色自動算出三層：主要、次要、輔助"""
    return [base.upper(), mix(base, bg, 0.30), mix(base, bg, 0.55)]


# 自訂色：漲跌、文字、底色各三格（文字、底色分深淺主題）；每格可改名、可恢復成這裡的預設
UD_SLOTS_DEFAULT = [
    {"name": "金青", "c": ["#F2B544", "#2FB5B0", DEFAULT_FLAT]},
    {"name": "霧色", "c": ["#D99A9E", "#8FAF9A", DEFAULT_FLAT]},
    {"name": "抹茶紅豆", "c": ["#D0604A", "#86A94F", DEFAULT_FLAT]},
]
# v3.12 的漲跌三格預設（讀舊設定時，沒改過的格子換成新預設）
UD_SLOTS_V312 = [["紅的喜氣", "#F0494B", "#F0494B", "#F0494B"], ["金青", "#F2B544", "#2FB5B0", DEFAULT_FLAT],
                 ["霧色", "#D99A9E", "#8FAF9A", DEFAULT_FLAT]]
CLOSE_MAIN = {"mini": "縮成小視窗", "quit": "直接結束", "ask": "關閉前詢問"}
CLOSE_MINI = {"quit": "直接結束", "ask": "關閉前詢問"}
TX_SLOTS_DEFAULT = {
    t: [{"name": n, "base": b, "split": False, "c": text_layers(b, WINDOW_BG[t])} for n, b in rows]
    for t, rows in (("dark", (("薄荷", "#C9F0E0"), ("玫瑰", "#F5D3DC"), ("琥珀", "#F5D9A8"))),
                    ("light", (("薄荷", "#1F4A3C"), ("玫瑰", "#5A2A38"), ("琥珀", "#5A3E12"))))
}
BG_SLOTS_DEFAULT = {
    "dark": [{"name": "深紫", "c": "#16111F"}, {"name": "酒紅", "c": "#1C0F12"}, {"name": "石板灰", "c": "#15191E"}],
    "light": [{"name": "杏色", "c": "#F8EFE4"}, {"name": "粉霧", "c": "#F7EEF0"}, {"name": "淡紫", "c": "#F2EFF7"}],
}
SLOT_NAME_MAX = 6


def mini_palette(theme, mode, custom, text=None, bg=None):
    """迷你條的配色：回傳 dict（底色、字色、漲跌顏色…）；text = 文字配色三層（主要、次要、輔助）；bg = 底色"""
    p = dict(MINI_THEMES[theme])
    if text:
        p.update(FG=text[0], SOFT=text[1], MUTED=text[1], REF_LINE=text[2])
    if bg:
        p.update(BG=bg, BORDER=mix(bg, p["FG"], 0.16))
    if mode == "mono":
        up = down = flat = p["MUTED"]                # 單色：數字跟名稱同樣的灰
    elif mode == "custom" and custom:
        up, down, flat = custom
    elif mode in PRESET_COLORS:
        up, down, flat = PRESET_COLORS[mode]
    else:
        up, down = UPDOWN.get((theme, mode), UPDOWN[(theme, "color")])
        flat = p["MUTED"]
    p.update(UP=up, DOWN=down, FLAT=flat)
    return p


def windows_light_theme():
    """讀 Windows「應用程式使用淺色模式」的設定；讀不到就當深色。"""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as k:
            return bool(winreg.QueryValueEx(k, "AppsUseLightTheme")[0])
    except Exception:
        return False


def resolve_theme(setting):
    if setting == "system":
        return "light" if windows_light_theme() else "dark"
    return setting if setting in ("dark", "light") else "dark"


def on_screen(x, y):
    """座標是否在目前的螢幕範圍內（多螢幕時看整個虛擬桌面）"""
    if IS_WIN:
        try:
            import ctypes
            u = ctypes.windll.user32
            vx, vy = u.GetSystemMetrics(76), u.GetSystemMetrics(77)
            vw, vh = u.GetSystemMetrics(78), u.GetSystemMetrics(79)
            return vx <= x < vx + vw and vy <= y < vy + vh
        except Exception:
            return True
    return x >= 0 and y >= 0


def close_splash():
    """打包成 exe 時，關掉啟動圖（直接執行 .py 時沒有啟動圖，什麼都不做）"""
    try:
        import pyi_splash
        pyi_splash.close()
    except Exception:
        pass


# ═══════════════════════ 時間與交易時段 ═══════════════════════
def now_tw():
    return datetime.now(TZ)


def hm(t):
    return t.hour * 60 + t.minute


def session_start(t):
    """夜盤：t 所屬夜盤的開盤時間（15:00）。05:00–15:00 視為前一晚的夜盤。"""
    base = t if t.hour >= 15 else t - timedelta(days=1)
    return base.replace(hour=15, minute=0, second=0, microsecond=0)


def night_trading(t):
    return (t.hour >= 15 or t.hour < 5) and session_start(t).weekday() < 5


def fut_session_now(t):
    """台指期目前該看日盤還是夜盤：週一到週五 08:45–15:00 看日盤，其餘看夜盤。"""
    return "day" if t.weekday() < 5 and 8 * 60 + 45 <= hm(t) < 15 * 60 else "night"


def fut_trading(t, session):
    if session == "day":
        return t.weekday() < 5 and 8 * 60 + 45 <= hm(t) < 13 * 60 + 45
    return night_trading(t)


def stock_trading(t):
    return t.weekday() < 5 and 9 * 60 <= hm(t) < 13 * 60 + 31


class Axis:
    """走勢圖時間軸：start 為一天中的分鐘數，length 為總分鐘數"""
    def __init__(self, start, length, labels):
        self.start, self.length, self.labels = start, length, labels

    def offset(self, h, m, end_label=False):
        """把時間換成時間軸上的第幾分鐘（以每根 K 的開始時間計）。
        期交所、證交所的 1 分 K 以「結束時間」標示，要減 1。"""
        d = (h * 60 + m - self.start) % 1440
        if end_label:
            d -= 1
        if d < 0 or d > self.length + 5:
            return None
        return min(d, self.length)


AX_NIGHT = Axis(15 * 60, 840, [(0, "15:00"), (180, "18:00"), (360, "21:00"),
                               (540, "00:00"), (720, "03:00"), (840, "05:00")])
AX_FUT_DAY = Axis(8 * 60 + 45, 300, [(0, "08:45"), (75, "10:00"), (135, "11:00"),
                                     (195, "12:00"), (255, "13:00"), (300, "13:45")])
AX_STOCK = Axis(9 * 60, 270, [(0, "09:00"), (60, "10:00"), (120, "11:00"),
                              (180, "12:00"), (240, "13:00"), (270, "13:30")])



# ═══════════════════════ 小工具 ═══════════════════════
def write_debug(title, content):
    try:
        with open(DEBUG_FILE, "w", encoding="utf-8") as f:
            f.write(f"{APP_NAME} v{VERSION}  {now_tw():%Y-%m-%d %H:%M:%S}\n{title}\n\n")
            f.write(str(content)[:30000])
    except OSError:
        pass


def to_price(v):
    try:
        s = str(v).replace(",", "").strip()
        if s in ("", "-", "--"):
            return None
        x = float(s)
        return x if x > 0 else None
    except (TypeError, ValueError):
        return None


def to_int(v):
    try:
        return int(float(str(v).replace(",", "").strip()))
    except (TypeError, ValueError):
        return None


def price_decimals(kind, p, etf=False):
    """依台股升降單位決定顯示幾位小數
    一般股票：未滿 10 元 0.01、10～未滿 50 元 0.05 → 兩位；50～未滿 100 元 0.1、100～未滿 500 元 0.5 → 一位；
              500～未滿 1,000 元 1、1,000 元以上 5 → 整數
    ETF：未滿 50 元 0.01、50 元以上 0.05 → 一律兩位
    加權指數兩位、台指期整數"""
    if kind == "fut":
        return 0
    if kind in ("index", "us", "usidx") or etf or p is None:
        return 2
    if p < 50 - 1e-9:
        return 2
    if p < 500 - 1e-9:
        return 1
    return 0


def fmt_num(kind, p, etf=False, decimals=None):
    if p is None:
        return "—"
    d = price_decimals(kind, p, etf) if decimals is None else decimals
    return f"{p:,.{d}f}"


def big_num(n):
    """大數字縮寫：1.23 億、45.6 萬"""
    if n >= 1e8:
        return f"{n / 1e8:.2f} 億"
    if n >= 1e4:
        return f"{n / 1e4:.1f} 萬"
    return f"{n:,}"


def change_values(kind, last, ref, etf=False):
    """回傳 (箭頭, 漲跌點數, 漲跌幅, 方向)，例如 ('▲', '30', '+1.32%', 1)；方向 1 漲、-1 跌、0 平盤
    漲跌點數的小數位數跟著價格走；今天與昨收跨在不同級距時取位數多的那邊。"""
    if last is None or not ref:
        return "", "", "", 0
    d = max(price_decimals(kind, last, etf), price_decimals(kind, ref, etf))
    diff = last - ref
    if abs(diff) < 1e-9:
        return "", f"{0:.{d}f}", "0.00%", 0
    return ("▲" if diff > 0 else "▼", fmt_num(kind, abs(diff), decimals=d),
            f"{diff / ref * 100:+.2f}%", 1 if diff > 0 else -1)



class DataError(Exception):
    def __init__(self, msg, raw=""):
        super().__init__(msg)
        self.raw = raw


UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")


def http(url, data=None, headers=None, timeout=8):
    h = {"User-Agent": UA, "Accept": "application/json, text/plain, */*"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def parse_json(text, where):
    try:
        return json.loads(text.strip())
    except ValueError:
        raise DataError(f"{where}：回應不是 JSON 格式", text)


# ═══════════════════════ 期交所（台指期）═══════════════════════
def taifex_api(name, payload):
    raw = http(TAIFEX_API + name, json.dumps(payload).encode("utf-8"),
               {"Content-Type": "application/json;charset=UTF-8",
                "Origin": "https://mis.taifex.com.tw", "Referer": TAIFEX_WEB})
    obj = parse_json(raw, f"期交所 {name}")
    if str(obj.get("RtCode", "0")) not in ("0", ""):
        raise DataError(f"期交所 {name}：{obj.get('RtMsg') or obj.get('RtCode')}", raw)
    data = obj.get("RtData")
    if not isinstance(data, dict):
        raise DataError(f"期交所 {name}：找不到 RtData", raw)
    return data, raw


def fetch_fut_quotes(market_type):
    """market_type: "0" 日盤、"1" 夜盤"""
    data, raw = taifex_api("getQuoteList", {
        "MarketType": market_type, "SymbolType": "F", "KindID": "1", "CID": "TXF",
        "ExpireMonth": "", "RowSize": "全部", "PageNo": "", "SortColumn": "", "AscDesc": "A"})
    lst = data.get("QuoteList")
    if not isinstance(lst, list):
        raise DataError("期交所 getQuoteList：找不到 QuoteList", raw)
    return lst


def fetch_fut_chart(symbol_id, axis):
    data, raw = taifex_api("getChartData1M", {"SymbolID": symbol_id})
    fields = [str(f).upper() for f in (data.get("Field") or ["T", "O", "H", "L", "C", "V"])]
    ticks = data.get("Ticks")
    if not isinstance(ticks, list):
        raise DataError("期交所 getChartData1M：找不到 Ticks", raw)
    it = fields.index("T") if "T" in fields else 0
    ic = fields.index("C") if "C" in fields else 4
    iv = fields.index("V") if "V" in fields else 5
    bars, vols = {}, {}
    for row in ticks:
        try:
            d = re.sub(r"\D", "", str(row[it])).zfill(4)
            off = axis.offset(int(d[:2]), int(d[2:4]), end_label=True)
            p = to_price(row[ic])
        except (IndexError, TypeError, ValueError):
            continue
        if off is not None and p:
            bars[off] = p
            v = to_int(row[iv]) if len(row) > iv else None      # 每分鐘成交口數
            if v:
                vols[off] = vols.get(off, 0) + v
    return bars, vols


MONTH_CODES = "ABCDEFGHIJKL"


def contract_month(q):
    sid = str(q.get("SymbolID", "")).upper()
    m = re.match(r"^TXF([A-L])(\d)", sid)
    if m:
        month, ydigit = MONTH_CODES.index(m.group(1)) + 1, int(m.group(2))
    else:
        m2 = re.search(r"(\d{2})(\d)\s*$", str(q.get("DispCName", "")))
        if not m2:
            return None
        month, ydigit = int(m2.group(1)), int(m2.group(2))
        if not 1 <= month <= 12:
            return None
    this_year = now_tw().year
    year = this_year - this_year % 10 + ydigit
    if year < this_year - 1:
        year += 10
    return (year, month)


def pick_near_month(quotes):
    """挑出最近到期的台指期（= TXF1）；結算日當晚期交所不掛當月合約，會自動換月。"""
    best, best_key = None, None
    for q in quotes:
        if not isinstance(q, dict):
            continue
        sid = str(q.get("SymbolID", "")).upper()
        if "/" in sid or not sid.startswith("TXF"):
            continue
        k = contract_month(q)
        if k and (best_key is None or k < best_key):
            best, best_key = q, k
    return best


def find_day_close(quotes, night_sid):
    base = night_sid.split("-")[0].upper()
    for q in quotes:
        sid = str(q.get("SymbolID", "")).upper()
        if "/" not in sid and sid.split("-")[0] == base:
            return to_price(q.get("CLastPrice"))
    return None


def clock_time(hhmmss, ref_now):
    """把 "175554"、"13:30:00" 這種時間配上日期（若比現在晚太多就算前一天）"""
    d = re.sub(r"\D", "", str(hhmmss or ""))
    if not d:
        return None
    d = d.zfill(6) if len(d) < 6 else d[:6]
    h, m, s = int(d[:2]), int(d[2:4]), int(d[4:6])
    if h > 23 or m > 59 or s > 59:
        return None
    t = ref_now.replace(hour=h, minute=m, second=s, microsecond=0)
    if t > ref_now + timedelta(minutes=10):
        t -= timedelta(days=1)
    return t


def fut_tag(sid, session, t):
    day = session_start(t).date() if session == "night" else t.date()
    return f"{sid}|{session}|{day}"


# ═══════════════════════ 證交所（加權指數、個股）、Yahoo ═══════════════════════
def fetch_twse_quotes(channels):
    url = f"{TWSE_INFO}?ex_ch={'|'.join(channels)}&json=1&delay=0&_={int(time.time() * 1000)}"
    raw = http(url, headers={"Referer": TWSE_WEB})
    obj = parse_json(raw, "證交所 getStockInfo")
    msgs = obj.get("msgArray")
    if not isinstance(msgs, list):
        raise DataError("證交所 getStockInfo：找不到 msgArray", raw)
    return [m for m in msgs if isinstance(m, dict) and m.get("ch")]   # 查無此股的會是空項目


def fetch_twse_index_chart():
    raw = http(f"{TWSE_OHLC}?_={int(time.time() * 1000)}", headers={"Referer": TWSE_WEB})
    obj = parse_json(raw, "證交所 mis_ohlc_TSE")
    arr = obj.get("ohlcArray")
    if not isinstance(arr, list):
        raise DataError("證交所 mis_ohlc_TSE：找不到 ohlcArray", raw)
    bars, vols, day = {}, {}, None
    for it in arr:
        if not isinstance(it, dict) or "ts" not in it:
            continue
        d = re.sub(r"\D", "", str(it.get("ts"))).zfill(6)
        off = AX_STOCK.offset(int(d[:2]), int(d[2:4]), end_label=True)
        p = to_price(it.get("c"))
        if off is not None and p:
            bars[off] = p
            s = to_int(it.get("s"))                    # 每分鐘成交金額（百萬元）
            if s:
                vols[off] = vols.get(off, 0) + s
        ms = to_int(it.get("t"))
        if ms and day is None:
            day = datetime.fromtimestamp(ms / 1000, TZ).date().isoformat()
    return day, bars, {k: round(v / 100, 2) for k, v in vols.items()}   # 換成「億元」


def fetch_yahoo_chart(code, ex):
    sym = f"{code}.TW" if ex == "tse" else f"{code}.TWO"
    raw = http(YAHOO_CHART.format(sym=sym), headers={"Referer": "https://tw.stock.yahoo.com/"})
    obj = parse_json(raw, f"Yahoo 走勢 {code}")
    try:
        chart = obj[0]["chart"]
        stamps = chart["timestamp"]
        closes = chart["indicators"]["quote"][0]["close"]
        volumes = chart["indicators"]["quote"][0].get("volume") or []
    except (KeyError, IndexError, TypeError, AttributeError):
        raise DataError(f"Yahoo 走勢 {code}：格式不符", raw)
    bars, vols, day = {}, {}, None
    for i, (ts, c) in enumerate(zip(stamps, closes)):
        if ts is None:
            continue
        dt = datetime.fromtimestamp(ts, TZ)
        day = dt.date().isoformat()
        p = to_price(c)
        off = AX_STOCK.offset(dt.hour, dt.minute)      # Yahoo 以每分鐘的開始時間標示
        if off is not None and p:
            bars[off] = p
            v = to_int(volumes[i]) if i < len(volumes) else None   # 每分鐘成交張數
            if v:
                vols[off] = vols.get(off, 0) + v
    return day, bars, vols


def lookup_stock(code):
    """輸入股號，回傳 (市場 tse/otc, 名稱)；查無則回傳 None"""
    for m in fetch_twse_quotes([f"tse_{code}.tw", f"otc_{code}.tw"]):
        if str(m.get("c", "")).upper() == code.upper():
            return m.get("ex", "tse"), m.get("n") or code
    return None


# ═══════════════════════ 美股（Yahoo Finance）═══════════════════════
US_INDEX = {"^DJI": "道瓊", "^IXIC": "那斯達克", "^GSPC": "S&P 500", "^SOX": "費半"}
US_KINDS = ("us", "usidx")
US_RE = re.compile(r"\^?[A-Z][A-Z0-9\-]{0,9}")


def is_us_code(code):
    """字母（或 ^）開頭的是美股代號；數字開頭的是台股"""
    return bool(code) and (code[0].isalpha() or code[0] == "^")


def norm_us(code):
    """美股代號整理成 Yahoo 的寫法（BRK.B → BRK-B）"""
    return str(code or "").strip().upper().replace(".", "-")


def fetch_yf(sym, prepost):
    """Yahoo Finance 一天的 1 分 K；prepost=True 含盤前盤後。回傳 (meta, 時間戳, quote)"""
    url = YF_CHART.format(sym=urllib.parse.quote(sym)) + ("&includePrePost=true" if prepost else "")
    raw = http(url, headers={"Referer": "https://finance.yahoo.com/"})
    obj = parse_json(raw, f"Yahoo Finance {sym}")
    try:
        res = obj["chart"]["result"][0]
        return res["meta"], res.get("timestamp") or [], (res["indicators"]["quote"] or [{}])[0]
    except (KeyError, IndexError, TypeError):
        raise DataError(f"Yahoo Finance {sym}：格式不符", raw)


def _periods(tp, key=None):
    """把 tradingPeriods 攤平成 [(開始, 結束), …]（epoch 秒）"""
    if isinstance(tp, dict):
        tp = tp.get(key) or []
    out = []
    for day in tp or []:
        for p in day if isinstance(day, list) else [day]:
            if isinstance(p, dict) and p.get("start") and p.get("end"):
                out.append((int(p["start"]), int(p["end"])))
    return out


def fetch_us(key, need_ext):
    """美股：正規時段的走勢與報價（大價格用這個）；need_ext 時另外抓盤前盤後最新價"""
    m, ts, q = fetch_yf(key, False)
    regs = _periods(m.get("tradingPeriods"))
    ctp = m.get("currentTradingPeriod") or {}
    cur = {k: (int(v["start"]), int(v["end"])) for k, v in ctp.items()
           if isinstance(v, dict) and v.get("start") and v.get("end")}
    rs, re_ = regs[-1] if regs else cur.get("regular", (0, 0))
    closes, volumes, opens = q.get("close") or [], q.get("volume") or [], q.get("open") or []
    bars, vols, first_open = {}, {}, None
    for i, t in enumerate(ts):
        if t is None or t < rs or t > re_:
            continue
        off = (t - rs) // 60
        p = to_price(closes[i]) if i < len(closes) else None
        if p:
            bars[off] = p
            if first_open is None and i < len(opens):
                first_open = to_price(opens[i])
            v = to_int(volumes[i]) if i < len(volumes) else None
            if v:
                vols[off] = v
    rmt = to_int(m.get("regularMarketTime"))
    d = {"last": to_price(m.get("regularMarketPrice")),
         "ref": to_price(m.get("chartPreviousClose")) or to_price(m.get("previousClose")),
         "open": first_open, "high": to_price(m.get("regularMarketDayHigh")),
         "low": to_price(m.get("regularMarketDayLow")), "vol": to_int(m.get("regularMarketVolume")),
         "up": None, "down": None,
         "time": datetime.fromtimestamp(rmt, TZ).strftime("%H:%M:%S") if rmt else "",
         "name": m.get("shortName") or m.get("longName") or key,
         "us_kind": "usidx" if m.get("instrumentType") == "INDEX" else "us",
         "us_reg": (rs, re_), "us_cur": cur,
         "chart": (str(rs), bars), "vols": vols}
    if need_ext and d["us_kind"] == "us":
        try:
            m2, ts2, q2 = fetch_yf(key, True)
            tp = m2.get("tradingPeriods")
            c2 = q2.get("close") or []
            for i in range(len(ts2) - 1, -1, -1):
                p = to_price(c2[i]) if i < len(c2) else None
                if not p or ts2[i] is None:
                    continue
                t = ts2[i]
                label = None
                for lab, k in (("盤前", "pre"), ("盤後", "post")):
                    if any(a <= t < b for a, b in _periods(tp, k)):
                        label = lab
                if label and t >= re_ - 60:
                    d["ext"] = {"label": label, "price": p,
                                "time": datetime.fromtimestamp(t, TZ).strftime("%H:%M")}
                break
        except (DataError, urllib.error.URLError, OSError):
            pass
    return d


def lookup_us(code):
    """輸入美股代號，回傳 (種類 us/usidx, 名稱)；查無則回傳 None"""
    try:
        m, _ts, _q = fetch_yf(code, False)
    except urllib.error.HTTPError as e:
        if e.code in (400, 404):
            return None
        raise
    except DataError:
        return None
    kind = "usidx" if m.get("instrumentType") == "INDEX" else "us"
    return kind, (m.get("shortName") or m.get("longName") or code)


def us_axis(rs, re_):
    """美股正規時段的時間軸（台灣時間）：開盤、每個整點、收盤"""
    if not rs or re_ <= rs:
        return Axis(22 * 60 + 30, 390, [(0, "22:30"), (390, "05:00")])
    st = datetime.fromtimestamp(rs, TZ)
    start = st.hour * 60 + st.minute
    length = (re_ - rs) // 60
    labels = [(0, st.strftime("%H:%M"))]
    m = 60 - st.minute if st.minute else 60
    while m < length - 25:
        if m >= 25:
            labels.append((m, f"{(start + m) // 60 % 24:02d}:00"))
        m += 60
    labels.append((length, datetime.fromtimestamp(re_, TZ).strftime("%H:%M")))
    return Axis(start, length, labels)


def us_state(cur, now=None):
    """依目前時間判斷美股時段：pre / regular / post / closed"""
    now = now or time.time()
    for k in ("pre", "regular", "post"):
        a, b = cur.get(k, (0, 0)) if cur else (0, 0)
        if a <= now < b:
            return k
    return "closed"


# ═══════════════════════ 背景抓資料（一輪）═══════════════════════
def fetch_cycle(snap):
    """snap 是畫面執行緒整理好的需求；回傳要更新到畫面上的資料。只在背景執行緒呼叫。"""
    t = now_tw()
    out = {"items": {}, "errors": []}

    # ── 台指期 ──
    try:
        session = fut_session_now(t)
        q = pick_near_month(fetch_fut_quotes("0" if session == "day" else "1"))
        if q is None:
            out["errors"].append("找不到台指期報價")
        else:
            sid = str(q.get("SymbolID", ""))
            axis = AX_FUT_DAY if session == "day" else AX_NIGHT
            tag = fut_tag(sid, session, t)
            d = {"session": session, "sid": sid, "dispname": q.get("DispCName") or sid,
                 "last": to_price(q.get("CLastPrice")), "ref": to_price(q.get("CRefPrice")),
                 "open": to_price(q.get("COpenPrice")), "high": to_price(q.get("CHighPrice")),
                 "low": to_price(q.get("CLowPrice")), "vol": to_int(q.get("CTotalVolume")),
                 "up": to_price(q.get("CCeilPrice")), "down": to_price(q.get("CFloorPrice"))}
            qt = clock_time(q.get("CTime"), t)
            d["time"] = qt.strftime("%H:%M:%S") if qt else ""
            if qt and d["last"] and fut_trading(qt, session):
                off = axis.offset(qt.hour, qt.minute)
                if off is not None:
                    d["live"] = (tag, off, d["last"])
            if snap["chart_due"].get("TXF") or snap["tags"].get("TXF") != tag:
                try:
                    bars, vols = fetch_fut_chart(sid, axis)
                    d["chart"], d["vols"] = (tag, bars), vols
                except DataError as e:
                    write_debug(str(e), e.raw)
                    d["chart_failed"] = True
                except (urllib.error.URLError, OSError):
                    d["chart_failed"] = True
            if session == "night" and snap["basis"] == "close" and night_trading(t):
                known = snap["day_close"]
                sess = session_start(t).date().isoformat()
                if not known or known[0] != sid or known[1] != sess:
                    try:
                        c = find_day_close(fetch_fut_quotes("0"), sid)
                        if c:
                            d["day_close"] = (sid, sess, c)
                    except Exception:
                        pass
            out["items"]["TXF"] = d
    except DataError as e:
        out["errors"].append("期交所資料格式有變")
        write_debug(str(e), e.raw)
    except (urllib.error.URLError, OSError):
        out["errors"].append("期交所連線失敗")
    except Exception:
        out["errors"].append("台指期發生錯誤")
        write_debug("台指期程式錯誤", traceback.format_exc())

    # ── 證交所：加權指數＋自選股報價（一次查）──
    try:
        chans = ["tse_t00.tw"] + [f"{ex}_{code}.tw" for code, ex in snap["stocks"]]
        msgs = []
        for i in range(0, len(chans), 40):                 # 一次最多 40 檔
            msgs += fetch_twse_quotes(chans[i:i + 40])
        today = t.date().isoformat()
        for m in msgs:
            code = str(m.get("c", ""))
            key = "TWII" if code == "t00" else code
            last = (to_price(m.get("z")) or to_price((m.get("trade") or {}).get("z"))
                    or to_price(m.get("pz")))
            d = {"last": last, "ref": to_price(m.get("y")), "open": to_price(m.get("o")),
                 "high": to_price(m.get("h")), "low": to_price(m.get("l")),
                 "vol": to_int(m.get("v")), "up": to_price(m.get("u")), "down": to_price(m.get("w")),
                 "time": str(m.get("t") or ""), "name": m.get("n"), "ex": m.get("ex")}
            qt = clock_time(m.get("t"), t)
            if qt and last and stock_trading(t) and qt.date() == t.date():
                off = AX_STOCK.offset(qt.hour, qt.minute)
                if off is not None:
                    d["live"] = (today, off, last)
            out["items"][key] = d
    except DataError as e:
        out["errors"].append("證交所資料格式有變")
        write_debug(str(e), e.raw)
    except (urllib.error.URLError, OSError):
        out["errors"].append("證交所連線失敗")
    except Exception:
        out["errors"].append("證交所發生錯誤")
        write_debug("證交所程式錯誤", traceback.format_exc())

    # ── 加權指數走勢 ──
    if snap["chart_due"].get("TWII"):
        d = out["items"].setdefault("TWII", {})
        try:
            day, bars, vols = fetch_twse_index_chart()
            d["chart"], d["vols"] = (day or t.date().isoformat(), bars), vols
        except DataError as e:
            write_debug(str(e), e.raw)
            d["chart_failed"] = True
        except Exception:
            d["chart_failed"] = True

    # ── 個股走勢（Yahoo）──
    due = [(c, ex) for c, ex in snap["stocks"] if snap["chart_due"].get(c)][:YAHOO_PER_CYCLE]
    for code, ex in due:
        d = out["items"].setdefault(code, {})
        try:
            day, bars, vols = fetch_yahoo_chart(code, ex)
            d["chart"], d["vols"] = (day or t.date().isoformat(), bars), vols
        except DataError as e:
            write_debug(str(e), e.raw)
            d["chart_failed"] = True
        except Exception:
            d["chart_failed"] = True       # 抓不到就用即時報價自行累積

    # ── 美股（Yahoo Finance）──
    us_fail = False
    for key, need_ext in snap.get("us", []):
        try:
            out["items"][key] = fetch_us(key, need_ext)
        except DataError as e:
            write_debug(str(e), e.raw)
            out["items"][key] = {"chart_failed": True}
            us_fail = True
        except Exception:
            out["items"][key] = {"chart_failed": True}
            us_fail = True
    if us_fail:
        out["errors"].append("美股資料抓取失敗")

    return out


# ═══════════════════════ 標的 ═══════════════════════
class Item:
    def __init__(self, key, kind, name="", ex=""):
        self.key, self.kind, self.name, self.ex = key, kind, name, ex
        self.session = fut_session_now(now_tw())         # 資料還沒到之前，先照時鐘判斷日盤／夜盤
        self.sid = ""
        self.dispname = ""
        self.last = self.ref = self.open = self.high = self.low = None
        self.fut_ref = None
        self.vol = None
        self.up = self.down = None
        self.time = ""
        self.ref_kind = ""
        self.bars = {}
        self.bars_tag = None
        self.chart_at = 0.0
        self.has_data = False
        self.vols = {}                                   # 每分鐘成交量（台指期：口；個股：張；加權指數：成交金額，億元；美股：股）
        self.us_reg = (0, 0)                             # 美股：目前顯示的正規時段（epoch 秒）
        self.us_cur = {}                                 # 美股：今天的盤前／正規／盤後時段
        self.ext = None                                  # 美股：盤前盤後最新價
        self.bars_v = 0                                  # 走勢資料版本：有變動就 +1，網頁只在版本不同時重拿

    @property
    def etf(self):
        """股號 00 開頭的是 ETF（升降單位與一般股票不同）"""
        return self.kind == "stock" and self.key.startswith("00")

    def fmt(self, p):
        return fmt_num(self.kind, p, self.etf)

    def change_cols(self):
        return change_values(self.kind, self.last, self.ref, self.etf)

    @property
    def is_us(self):
        return self.kind in US_KINDS

    @property
    def axis(self):
        if self.is_us:
            return us_axis(*self.us_reg)
        if self.kind == "fut":
            return AX_FUT_DAY if self.session == "day" else AX_NIGHT
        return AX_STOCK

    def trading(self, t):
        if self.is_us:
            return us_state(self.us_cur) == "regular"
        return fut_trading(t, self.session) if self.kind == "fut" else stock_trading(t)

    def us_active(self):
        """美股盤前、正規、盤後任一時段進行中（還沒抓到資料時也當作進行中，先抓一次）"""
        return not self.us_cur or us_state(self.us_cur) != "closed"

    def title(self):
        if self.kind == "usidx":
            return US_INDEX.get(self.key, self.name or self.key)
        if self.kind == "us":
            return self.key
        return {"fut": "台指期", "index": "加權指數"}.get(self.kind, self.name or self.key)

    def short(self):
        return self.title() if self.is_us else {"fut": "台指期", "index": "加權"}.get(self.kind, self.name or self.key)

    def code_label(self):
        return {"fut": "期貨", "index": "指數", "usidx": "美股指數"}.get(self.kind, self.key)

    def subtitle(self, t):
        if self.kind == "fut":
            s = ("日盤" if self.session == "day" else "夜盤") + (f" · {self.dispname}" if self.dispname else "")
        elif self.kind == "index":
            s = "上市"
        else:
            s = f"{'上櫃' if self.ex == 'otc' else '上市'} {self.key}"
        return s if self.trading(t) else s + " · 收盤"

    def at_limit(self):
        if self.last is None:
            return 0
        if self.up and abs(self.last - self.up) < 1e-6:
            return 1
        if self.down and abs(self.last - self.down) < 1e-6:
            return -1
        return 0

    def stats(self):
        parts = []
        for label, v in (("開", self.open), ("高", self.high), ("低", self.low)):
            parts.append(f"{label} {self.fmt(v)}")
        if self.vol and self.kind != "index":
            parts.append(f"量 {self.vol:,} {'口' if self.kind == 'fut' else '張'}")
        return "　".join(parts)

    def sub_text(self):
        """卡片右上的小字（收盤改用「收」標籤表示，這裡不加）"""
        if self.kind == "fut":
            return ("日盤" if self.session == "day" else "夜盤") + (f" · {self.dispname}" if self.dispname else "")
        if self.kind == "index":
            return "上市"
        if self.kind == "usidx":
            return "美股指數"
        if self.kind == "us":
            return f"美股 · {self.name}" if self.name and self.name != self.key else "美股"
        return f"{'上櫃' if self.ex == 'otc' else '上市'} {self.key}"

    def to_json(self, t, range_mode):
        """整理成網頁要用的資料（文字都先排好版，網頁只負責畫）"""
        arrow, num, pct, d = self.change_cols()
        trading = self.trading(t)
        yr = None
        if self.bars:
            yr = list(y_range(list(self.bars.values()), self.ref, range_mode, self.up, self.down))
        ax = self.axis
        vol = ""
        if self.vol and self.is_us:
            vol = big_num(self.vol) + ("股" if self.vol >= 1e4 else " 股")
        elif self.vol and self.kind != "index":
            vol = f"{self.vol:,} {'口' if self.kind == 'fut' else '張'}"
        ext = None
        if self.is_us and self.ext and not trading and self.last:
            ea, en, ep, ed = change_values(self.kind, self.ext["price"], self.last)
            ext = {"label": self.ext["label"], "price": self.fmt(self.ext["price"]),
                   "arrow": ea, "num": en, "pct": ep, "dir": ed, "time": self.ext.get("time", "")}
        return {
            "key": self.key, "kind": self.kind, "title": self.title(), "short": self.short(),
            "sub": self.sub_text(), "code": self.key if self.kind in ("stock", "us") else "", "etf": self.etf,
            "trading": trading, "has_data": self.has_data, "closed": self.has_data and not trading,
            "price": self.fmt(self.last) if self.last else "—", "last": self.last, "ref": self.ref,
            "ref_txt": f"{self.ref_kind} {self.fmt(self.ref)}" if self.ref else "",
            "arrow": arrow, "num": num, "pct": pct, "dir": d, "limit": self.at_limit(),
            "open": self.fmt(self.open), "high": self.fmt(self.high), "low": self.fmt(self.low),
            "vol": vol, "time": self.time,
            "axis": {"start": ax.start, "len": ax.length, "labels": ax.labels},
            "bars_v": self.bars_v, "yr": yr,
            "vol_unit": {"fut": "口", "index": "億", "us": "股", "usidx": "股"}.get(self.kind, "張"), "ext": ext,
        }


# ═══════════════════════ 走勢圖上下範圍（儀表板小圖與放大圖共用）═══════════════════════
def y_range(vals, ref, mode, ceil=None, floor=None):
    """走勢圖上下範圍
    center：昨收在正中間，上下至少 ±2%，走勢超過才拉寬（預設）
    limit ：上下就是漲停、跌停價（沒有漲跌停的改用 center）
    auto  ：只框住今天的最高到最低"""
    lo, hi = min(vals), max(vals)
    if mode == "limit" and ceil and floor and floor < ceil:
        return min(lo, floor), max(hi, ceil)
    if mode in ("center", "limit") and ref:
        dev = max(abs(hi - ref), abs(lo - ref))
        dev = max(dev * 1.12, ref * 0.02)
        return ref - dev, ref + dev
    if ref:
        lo, hi = min(lo, ref), max(hi, ref)
    span = hi - lo
    if span < max(abs(hi) * 0.0005, 1e-6):
        mid = (hi + lo) / 2
        span = max(abs(mid) * 0.001, 0.02)
        lo, hi = mid - span / 2, mid + span / 2
    pad = (hi - lo) * 0.1
    return lo - pad, hi + pad



# ═══════════════════════ 程式核心：資料、群組、設定（網頁與迷你條共用）═══════════════════════
class Core:
    """所有狀態都在這裡；網頁（pywebview 的執行緒）、迷你條（tkinter 執行緒）、抓資料的執行緒都會來讀寫，
    一律先拿 self.lock。對視窗的操作（顯示、隱藏…）一律在鎖外面做，避免互相卡住。"""

    def __init__(self):
        self.lock = threading.RLock()
        self.s = {
            "refresh": DEFAULT_REFRESH, "basis": "settle", "topmost": False, "theme": "light",
            "layout": "cards", "ui_size": "s", "header": "fold", "header_open": True, "color_mode": "mono",
            "text_mode": "low", "bg_pick": {"dark": "ink", "light": "cold"},
            "ud_slots": json.loads(json.dumps(UD_SLOTS_DEFAULT)), "ud_slot": 0,
            "tx_slots": json.loads(json.dumps(TX_SLOTS_DEFAULT)), "tx_slot": {"dark": 0, "light": 0},
            "bg_slots": json.loads(json.dumps(BG_SLOTS_DEFAULT)), "bg_slot": {"dark": 0, "light": 0},
            "chart_range": "auto", "line_color": "updown", "price_color": "updown", "show_volume": True, "mini_scale": 0.7, "mini_alpha": 0.9, "mini_top": True,
            "mini_spacing": "tight", "mini_code": False, "disclaimer_ok": False, "mini_br": None, "win": None,
            "close_main": "ask", "close_mini": "ask", "slots_v": 2,
        }
        self.items = {"TXF": Item("TXF", "fut"), "TWII": Item("TWII", "index")}
        self.all_order = ["TXF", "TWII"]
        self.groups = [{"id": 1, "name": "大盤", "items": ["TXF", "TWII"]}]
        self.next_gid = 2
        self.cur_group = ALL
        self.day_close = None
        self.errors = []
        self.last_ok = None                 # 最後一次成功抓到報價的時間（epoch 秒）
        self.fetching = False
        self.next_fetch = 0.0
        self.flash = None
        self._flash_id = 0
        self.version = 0
        self.load_settings()
        self.theme_now = resolve_theme(self.s["theme"])

        self.window = None                  # pywebview 主視窗
        self.mini = None                    # MiniBar
        self.quitting = False
        self.in_mini = False
        self.from_mini = False              # 設定是從迷你條打開的（關掉設定就回迷你條）
        self.previewing = False             # 在主視窗調設定時，迷你條浮出來當預覽
        self.page_ready = False
        self.dirty = threading.Event()      # 有變動 → 通知網頁來拿新資料
        self.wake = threading.Event()       # 叫排程立刻抓一次

    # ── 群組 ──
    def group(self, gid):
        for g in self.groups:
            if g["id"] == gid:
                return g
        return None

    def group_name(self, gid):
        g = self.group(gid)
        return "全部" if gid == ALL or not g else g["name"]

    def keys_of(self, gid):
        if gid == ALL:
            keys = self.all_order
        else:
            g = self.group(gid)
            keys = g["items"] if g else []
        return [k for k in keys if k in self.items]

    # ── 設定檔 ──
    def load_settings(self):
        path = SETTINGS_FILE if os.path.exists(SETTINGS_FILE) else next(
            (p for p in OLD_SETTINGS_FILES if os.path.exists(p)), None)
        if not path:
            return
        try:
            with open(path, encoding="utf-8") as f:
                s = json.load(f)
        except (OSError, ValueError):
            return
        try:
            if "items" in s:                                        # v2.1 以後的格式
                for st in s.get("items", []):
                    code = str(st.get("code", "")).strip()
                    if code and code not in self.items:
                        ex = st.get("ex", "tse")
                        self.items[code] = Item(code, ex if ex in US_KINDS else "stock", st.get("name", code), ex)
                order = [k for k in s.get("all_order", []) if k in self.items]
                self.all_order = order + [k for k in self.items if k not in order]
                groups = []
                for g in s.get("groups", []):
                    try:
                        groups.append({"id": int(g["id"]), "name": str(g["name"]),
                                       "items": [k for k in g.get("items", []) if k in self.items]})
                    except (KeyError, TypeError, ValueError):
                        continue
                self.groups = groups
                self.next_gid = max([g["id"] for g in groups] + [int(s.get("next_gid", 1)) - 1]) + 1
                self.cur_group = s.get("current_group", ALL)
                if self.cur_group != ALL and not self.group(self.cur_group):
                    self.cur_group = ALL
            elif "stocks" in s:                                     # 最舊的 Rs發大財 v2.0 格式
                for st in s.get("stocks", []):
                    code = str(st.get("code", "")).strip()
                    if code and code not in self.items:
                        self.items[code] = Item(code, "stock", st.get("name", code), st.get("ex", "tse"))
                        self.all_order.append(code)
            for k, v in s.items():
                if k in self.s and k not in ("mini_br", "win"):
                    self.set_value(k, v)
            br = s.get("mini_br")
            if isinstance(br, list) and len(br) == 2 and on_screen(int(br[0]) - 5, int(br[1]) - 5):
                self.s["mini_br"] = [int(br[0]), int(br[1])]
            w = s.get("win")
            if (isinstance(w, list) and len(w) == 4 and all(isinstance(v, (int, float)) for v in w)
                    and w[2] >= 420 and w[3] >= 360 and on_screen(int(w[0]) + 40, int(w[1]) + 10)):
                self.s["win"] = [int(v) for v in w]
        except (AttributeError, TypeError, ValueError):
            pass
        try:
            self.migrate_custom(s)
        except (AttributeError, TypeError, ValueError, KeyError, IndexError):
            pass
        if path != SETTINGS_FILE:
            self.save_settings()                                    # 沿用舊版設定，存成新檔名

    def migrate_custom(self, old):
        """v3.11 以前只有一組自訂色：真的調過的話放進第 3 格「我的自訂」"""
        if "ud_slots" in old:
            if old.get("slots_v", 1) < 2:                   # v3.12：沒改過的漲跌格子換成新預設（紅的喜氣已升格成現成配色）
                was_joy = (old.get("color_mode") == "custom" and self.s["ud_slot"] == 0
                           and self.same_ud(self.s["ud_slots"][0], UD_SLOTS_V312[0]))
                for i in range(3):
                    if self.same_ud(self.s["ud_slots"][i], UD_SLOTS_V312[i]):
                        self.s["ud_slots"][i] = json.loads(json.dumps(UD_SLOTS_DEFAULT[i]))
                if was_joy:
                    self.s["color_mode"] = "joy"
            return
        hexok = lambda x: isinstance(x, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", x)
        cc = old.get("custom_colors")
        on = old.get("color_mode") == "custom"
        if (on or old.get("custom_used")) and isinstance(cc, list) and len(cc) == 3 and all(map(hexok, cc)):
            cc = [x.upper() for x in cc]
            pid = next((p for p, cols in PRESET_COLORS.items() if [c.upper() for c in cols] == cc), None)
            if pid:                                        # 其實是現成配色（粉紫…）：直接選那個
                if on:
                    self.s["color_mode"] = pid
            else:                                          # 調過的那組放第 3 格；正在用才切過去
                self.s["ud_slots"][2] = {"name": "我的自訂", "c": cc}
                self.s["ud_slot"] = 2
                if on:
                    self.s["color_mode"] = "custom"
        elif on:                                           # 舊的自訂資料壞掉：回到經典紅綠，免得變成全紅
            self.s["color_mode"] = "color"
        tc, used = old.get("text_custom") or {}, old.get("text_custom_used") or []
        for t in ("dark", "light"):
            c3 = tc.get(t) if isinstance(tc, dict) else None
            if t in used and isinstance(c3, list) and len(c3) == 3 and all(map(hexok, c3)):
                c3 = [x.upper() for x in c3]
                self.s["tx_slots"][t][2] = {"name": "我的自訂", "base": c3[0], "split": True, "c": c3}
                self.s["tx_slot"][t] = 2
        if old.get("text_mode") == "custom" and not any(t in used for t in ("dark", "light")):
            self.s["text_mode"] = "neutral"
        bc, bp = old.get("bg_custom") or {}, old.get("bg_pick") or {}
        for t in ("dark", "light"):
            c1 = bc.get(t) if isinstance(bc, dict) else None
            if hexok(c1) and c1.upper() != WINDOW_BG[t].upper():
                self.s["bg_slots"][t][2] = {"name": "我的自訂", "c": c1.upper()}
                if isinstance(bp, dict) and bp.get(t) == "custom":
                    self.s["bg_slot"][t] = 2
            elif isinstance(bp, dict) and bp.get(t) == "custom":       # 選了自訂卻沒調過：用預設底色
                self.s["bg_pick"][t] = BG_PRESETS[t][0][0]

    @staticmethod
    def same_ud(slot, old):
        return slot["name"] == old[0] and [c.upper() for c in slot["c"]] == [c.upper() for c in old[1:]]

    @staticmethod
    def clean_slots(k, v):
        """檢查自訂色三格的資料；回傳整理過的版本，不合法回傳 None"""
        hexok = lambda x: isinstance(x, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", x)
        nameok = lambda x: isinstance(x, str) and 0 < len(x.strip()) <= SLOT_NAME_MAX

        def one(kind, d):
            if not isinstance(d, dict) or not nameok(d.get("name")):
                return None
            name = d["name"].strip()
            if kind == "ud":
                c = d.get("c")
                return {"name": name, "c": [x.upper() for x in c]} if (
                    isinstance(c, list) and len(c) == 3 and all(map(hexok, c))) else None
            if kind == "bg":
                return {"name": name, "c": d["c"].upper()} if hexok(d.get("c")) else None
            c, base = d.get("c"), d.get("base")
            if not (hexok(base) and isinstance(c, list) and len(c) == 3 and all(map(hexok, c))):
                return None
            return {"name": name, "base": base.upper(), "split": bool(d.get("split")), "c": [x.upper() for x in c]}

        kind = k[:2]
        if kind == "ud":
            out = [one("ud", d) for d in v] if isinstance(v, list) and len(v) == 3 else [None]
            return out if all(out) else None
        if not isinstance(v, dict):
            return None
        out = {}
        for t in ("dark", "light"):
            rows = v.get(t)
            rows = [one(kind, d) for d in rows] if isinstance(rows, list) and len(rows) == 3 else [None]
            if not all(rows):
                return None
            out[t] = rows
        return out

    def set_value(self, k, v):
        """檢查後寫入一個設定值；不合法就忽略。回傳是否有寫入。"""
        if k == "refresh" and v in REFRESH_CHOICES:
            pass
        elif k == "basis" and v in ("settle", "close"):
            pass
        elif k in ("topmost", "mini_top", "show_volume", "mini_code", "disclaimer_ok") and isinstance(v, bool):
            pass
        elif k == "theme" and v in THEME_NAMES:
            pass
        elif k == "layout" and v in LAYOUTS:
            pass
        elif k == "ui_size" and v in ("s", "m", "l"):
            pass
        elif k == "header" and v in ("fixed", "fold", "auto"):
            v = "fold" if v == "auto" else v                  # v3.5 的「自動隱藏」改成「可收合」
        elif k == "header_open" and isinstance(v, bool):
            pass
        elif k == "color_mode" and v in MODE_NAMES:
            pass
        elif k == "color_mode" and v == "soft":              # v3.5 拿掉「柔和」，改成經典紅綠
            v = "color"
        elif k == "color_mode" and v == "pink":              # v3.13 拿掉「粉紅」，改成最接近的粉紫
            v = "purple"
        elif k == "close_main" and v in CLOSE_MAIN:
            pass
        elif k == "close_mini" and v in CLOSE_MINI:
            pass
        elif k == "chart_range" and v in RANGE_NAMES:
            pass
        elif k in ("line_color", "price_color") and v in ("updown", "text"):
            pass
        elif k == "mini_spacing" and v in MINI_SPACINGS:
            pass
        elif k == "text_mode" and v in TEXT_MODES:
            pass
        elif k == "bg_pick":
            if not (isinstance(v, dict) and all(isinstance(v.get(t), str) and (
                    v[t] == "custom" or v[t] in [p[0] for p in BG_PRESETS[t]]) for t in ("dark", "light"))):
                return False
            v = {t: v[t] for t in ("dark", "light")}
        elif k in ("ud_slots", "tx_slots", "bg_slots"):
            v = self.clean_slots(k, v)
            if v is None:
                return False
        elif k == "ud_slot" and isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 2:
            pass
        elif k in ("tx_slot", "bg_slot"):
            if not (isinstance(v, dict) and all(isinstance(v.get(t), int) and 0 <= v[t] <= 2 for t in ("dark", "light"))):
                return False
            v = {t: v[t] for t in ("dark", "light")}
        elif k == "mini_scale" and isinstance(v, (int, float)):
            v = round(min(MINI_SCALE_RANGE[1], max(MINI_SCALE_RANGE[0], float(v))), 3)
        elif k == "mini_alpha" and isinstance(v, (int, float)):
            v = round(min(1.0, max(0.3, float(v))), 2)
        else:
            return False
        self.s[k] = v
        return True

    def save_settings(self):
        with self.lock:
            s = {"items": [{"code": it.key, "name": it.name, "ex": it.kind if it.is_us else it.ex}
                           for it in self.items.values() if it.kind == "stock" or it.is_us],
                 "all_order": self.all_order, "groups": self.groups, "next_gid": self.next_gid,
                 "current_group": self.cur_group}
            s.update(self.s)
            text = json.dumps(s, ensure_ascii=False, indent=1)
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            pass

    # ── 通知畫面更新 ──
    def notify(self, mini=True):
        with self.lock:
            self.version += 1
        self.dirty.set()
        if mini and self.mini:
            self.mini.post_update()

    def say(self, msg, kind="info"):
        """右下角跳出的小提示（kind: info / err）"""
        with self.lock:
            self._flash_id += 1
            self.flash = {"id": self._flash_id, "msg": msg, "kind": kind, "at": time.time()}
        self.notify(mini=False)

    # ── 給網頁的完整狀態 ──
    def state(self, known):
        known = known if isinstance(known, dict) else {}
        t = now_tw()
        with self.lock:
            items = {}
            for k, it in self.items.items():
                d = it.to_json(t, self.s["chart_range"])
                if known.get(k) != it.bars_v:                       # 走勢有變才附上（省流量）
                    d["bars"] = sorted(it.bars.items())
                    d["vols"] = sorted(it.vols.items())
                items[k] = d
            groups = [{"id": ALL, "name": "全部", "items": self.keys_of(ALL)}]
            groups += [{"id": g["id"], "name": g["name"], "items": self.keys_of(g["id"])} for g in self.groups]
            flash = self.flash if self.flash and time.time() - self.flash["at"] < 8 else None
            settings = dict(self.s)
            settings["theme_now"] = self.theme_now
            return {
                "v": self.version, "settings": settings, "groups": groups, "cur": self.cur_group,
                "items": items, "flash": flash, "presets": COLOR_PRESETS,
                "text_presets": [[k, v[0], v[1]] for k, v in TEXT_PRESETS.items()],
                "window_bg": WINDOW_BG, "bg_presets": BG_PRESETS, "bg_now": self.bg_color(),
                "slot_defaults": {"ud": UD_SLOTS_DEFAULT, "tx": TX_SLOTS_DEFAULT, "bg": BG_SLOTS_DEFAULT},
                "status": {"last_ok": self.last_ok, "errors": list(self.errors),
                           "trading": self.any_trading(), "refresh": self.s["refresh"]},
                "app": {"name": APP_NAME, "en": APP_EN, "version": VERSION, "author": AUTHOR,
                        "disclaimer": DISCLAIMER, "disclaimer2": DISCLAIMER2},
            }

    # ── 設定變更（網頁、迷你條都走這裡）──
    def set_settings(self, changes):
        if not isinstance(changes, dict):
            return False
        touched = set()
        with self.lock:
            for k, v in changes.items():
                if k == "mini_br" and v is None:
                    self.s["mini_br"] = None
                    touched.add(k)
                elif k in self.s and self.set_value(k, v):
                    touched.add(k)
            if "theme" in touched:
                self.theme_now = resolve_theme(self.s["theme"])
            if "basis" in touched:
                self.refresh_refs()
            if "refresh" in touched:
                self.next_fetch = min(self.next_fetch, time.time() + self.s["refresh"])
        if not touched:
            return False
        if "theme" in touched:
            self.paint_titlebar()
        if "topmost" in touched and self.window:
            top = self.s["topmost"]
            threading.Thread(target=lambda: setattr(self.window, "on_top", top), daemon=True).start()
        if touched & {"text_mode", "tx_slots", "tx_slot", "bg_pick", "bg_slots", "bg_slot"}:
            self.paint_titlebar()
        if self.mini and touched & {"theme", "color_mode", "ud_slots", "ud_slot", "text_mode", "tx_slots", "tx_slot",
                                    "bg_pick", "bg_slots", "bg_slot",
                                    "price_color",
                                    "mini_scale", "mini_alpha", "mini_code",
                                    "mini_top", "mini_spacing", "mini_br"}:
            self.mini.post(self.mini.apply_settings)
        if "mini_top" in touched and self.in_mini and self.window:
            threading.Thread(target=(self.window.hide if self.s["mini_top"] else self.window.minimize),
                             daemon=True).start()
        if "basis" in touched:
            self.force_fetch()
        self.save_settings()
        self.notify(mini=False)
        return True

    # ── 群組與清單操作 ──
    def after_structure_change(self):
        with self.lock:
            if self.cur_group != ALL and not self.group(self.cur_group):
                self.cur_group = ALL
        self.save_settings()
        self.notify()

    def set_group(self, gid):
        with self.lock:
            if gid != ALL and not self.group(gid):
                gid = ALL
            self.cur_group = gid
        self.after_structure_change()

    def reorder(self, gid, keys):
        with self.lock:
            keys = [k for k in keys if k in self.items]
            if gid == ALL:
                self.all_order = keys + [k for k in self.all_order if k not in keys]
            else:
                g = self.group(gid)
                if not g:
                    return False
                g["items"] = keys + [k for k in g["items"] if k not in keys]
        self.after_structure_change()
        return True

    def toggle_member(self, key, gid):
        with self.lock:
            g = self.group(gid)
            if not g or key not in self.items:
                return None
            if key in g["items"]:
                g["items"].remove(key)
                now_in = False
            else:
                g["items"].append(key)
                now_in = True
        self.after_structure_change()
        return now_in

    def remove_from_group(self, key, gid):
        with self.lock:
            g = self.group(gid)
            if not g or key not in g["items"]:
                return False
            g["items"].remove(key)
        self.after_structure_change()
        return True

    def delete_item(self, key):
        with self.lock:
            it = self.items.get(key)
            if not it or not (it.kind == "stock" or it.is_us):
                return False
            del self.items[key]
            self.all_order = [k for k in self.all_order if k != key]
            for g in self.groups:
                g["items"] = [k for k in g["items"] if k != key]
            name = it.title()
        self.after_structure_change()
        self.say(f"已刪除「{name}」")
        return True

    def check_group_name(self, name, old=None):
        name = str(name or "").strip()
        if not name:
            return None, "群組名稱不能空白"
        if name == "全部":
            return None, "不能叫「全部」"
        if any(g["name"] == name for g in self.groups if g["name"] != old):
            return None, f"已經有叫「{name}」的群組"
        return name, ""

    def new_group(self, name):
        with self.lock:
            name, err = self.check_group_name(name)
            if not name:
                return {"ok": False, "msg": err}
            gid = self.next_gid
            self.groups.append({"id": gid, "name": name, "items": []})
            self.next_gid += 1
        self.after_structure_change()
        return {"ok": True, "id": gid}

    def rename_group(self, gid, name):
        with self.lock:
            g = self.group(gid)
            if not g:
                return {"ok": False, "msg": "找不到這個群組"}
            name, err = self.check_group_name(name, g["name"])
            if not name:
                return {"ok": False, "msg": err}
            g["name"] = name
        self.after_structure_change()
        return {"ok": True}

    def copy_group(self, gid):
        """複製群組（內容與順序都一樣），放在原群組的下一個；「全部」就複製整份清單。"""
        with self.lock:
            src = self.group(gid)
            base = src["name"] if src else "全部"
            names = {g["name"] for g in self.groups}
            name, n = f"{base} (複製)", 2
            while name in names:
                name, n = f"{base} (複製{n})", n + 1
            items = list(src["items"]) if src else list(self.keys_of(ALL))
            new = {"id": self.next_gid, "name": name, "items": items}
            self.next_gid += 1
            pos = self.groups.index(src) + 1 if src else len(self.groups)
            self.groups.insert(pos, new)
        self.after_structure_change()
        self.say(f"已複製成「{name}」")
        return {"ok": True, "id": new["id"]}

    def delete_group(self, gid):
        with self.lock:
            g = self.group(gid)
            if not g:
                return False
            self.groups.remove(g)
            name = g["name"]
        self.after_structure_change()
        self.say(f"已刪除群組「{name}」")
        return True

    def reorder_groups(self, ids):
        with self.lock:
            pos = {int(k): i for i, k in enumerate(ids)}
            self.groups.sort(key=lambda g: pos.get(g["id"], 999))
        self.after_structure_change()
        return True

    def add_code(self, code, gid):
        """把股號加入群組（gid 為「全部」時只加到清單）；清單沒有的會先查詢再新增。"""
        code = str(code or "").strip().upper()
        us = is_us_code(code) and code not in ("TXF", "TWII")
        if us:
            code = norm_us(code)
            if not US_RE.fullmatch(code):
                self.say(f"「{code}」不是有效的美股代號", "err")
                return
        elif not re.fullmatch(r"[0-9A-Z]{4,6}", code):
            self.say(f"「{code}」不是有效的股號", "err")
            return
        with self.lock:
            if code in self.items:
                g = self.group(gid)
                if g and code not in g["items"]:
                    g["items"].append(code)
                    msg = f"已加入「{g['name']}」"
                else:
                    g, msg = None, f"{code} 已經在清單裡"
            else:
                msg = None
        if msg is not None:
            if g:
                self.after_structure_change()
            self.say(msg)
            return
        self.say(f"查詢 {code}…")

        def job():
            try:
                r = lookup_us(code) if us else lookup_stock(code)
            except Exception:
                self.say("查詢失敗，請確認網路連線", "err")
                return
            if not r:
                self.say(f"找不到{'美股代號' if us else '股號'} {code}", "err")
                return
            ex, name = r                                    # 美股時 ex 是種類（us／usidx）
            with self.lock:
                if code not in self.items:
                    self.items[code] = Item(code, ex if us else "stock", name, ex)
                    self.all_order.append(code)
                name = self.items[code].title() if us else name
                g = self.group(gid)
                if g and code not in g["items"]:
                    g["items"].append(code)
            self.after_structure_change()
            self.say(f"已新增 {name}")
            self.force_fetch()
        threading.Thread(target=job, daemon=True).start()

    # ── 抓資料 ──
    def any_trading(self):
        t = now_tw()
        return (fut_trading(t, fut_session_now(t)) or stock_trading(t)
                or any(it.is_us and it.us_cur and it.us_active() for it in self.items.values()))

    def us_due(self):
        """這一輪要抓哪些美股：(代號, 要不要抓盤前盤後)，最久沒更新的先抓"""
        now, due = time.time(), []
        for it in self.items.values():
            if not it.is_us:
                continue
            st = us_state(it.us_cur) if it.us_cur else "pre"
            gap = max(self.s["refresh"], 10) if st == "regular" else US_LIVE if st in ("pre", "post") else CHART_IDLE
            if not it.us_cur or now - it.chart_at >= gap:
                due.append((it.chart_at, it.key, st != "regular"))
        due.sort()
        return [(k, ext) for _at, k, ext in due[:US_PER_CYCLE]]

    def chart_due(self, it, t):
        if it.chart_at == 0:
            return True
        age = time.time() - it.chart_at
        return age >= (CHART_LIVE[it.kind] if it.trading(t) else CHART_IDLE)

    def force_fetch(self, charts=False):
        with self.lock:
            if charts:
                for it in self.items.values():
                    it.chart_at = 0.0
            self.next_fetch = 0.0
        self.wake.set()

    def scheduler(self):
        """背景排程：該抓資料就抓；每 10 秒看一次 Windows 深淺色；每 30 秒讓畫面重整一次（開收盤）"""
        n = 0
        while not self.quitting:
            if time.time() >= self.next_fetch and not self.fetching:
                self.start_fetch()
            if n % 10 == 0 and self.s["theme"] == "system":
                now = resolve_theme("system")
                if now != self.theme_now:
                    with self.lock:
                        self.theme_now = now
                    self.paint_titlebar()
                    if self.mini:
                        self.mini.post(self.mini.apply_settings)
                    self.notify(mini=False)
            if n % 30 == 29:
                self.notify()
            n += 1
            self.wake.wait(1.0)
            self.wake.clear()

    def start_fetch(self):
        t = now_tw()
        with self.lock:
            self.fetching = True
            self.next_fetch = time.time() + (self.s["refresh"] if self.any_trading() else IDLE_REFRESH)
            snap = {
                "stocks": [(it.key, it.ex) for it in self.items.values() if it.kind == "stock"],
                "chart_due": {it.key: self.chart_due(it, t) for it in self.items.values() if not it.is_us},
                "us": self.us_due(),
                "tags": {k: it.bars_tag for k, it in self.items.items()},
                "basis": self.s["basis"],
                "day_close": self.day_close,
            }

        def job():
            try:
                out = fetch_cycle(snap)
            except Exception:
                write_debug("程式錯誤", traceback.format_exc())
                out = {"items": {}, "errors": ["發生錯誤"]}
            try:
                self.apply(out)
            finally:
                self.fetching = False
            self.notify()
        threading.Thread(target=job, name="fetch", daemon=True).start()

    def apply(self, out):
        now = time.time()
        with self.lock:
            for key, d in out["items"].items():
                it = self.items.get(key)
                if not it:
                    continue
                if "last" in d:
                    it.has_data = True
                    for f in ("last", "ref", "open", "high", "low", "vol", "time"):
                        setattr(it, f, d.get(f))
                    it.up, it.down = d.get("up"), d.get("down")
                    if it.kind == "fut":
                        it.session, it.sid, it.dispname = d["session"], d["sid"], d["dispname"]
                        it.fut_ref = d.get("ref")
                    elif (it.kind == "stock" or it.is_us) and d.get("name") and d["name"] != it.name:
                        it.name = d["name"]
                    if it.is_us:
                        it.kind = d.get("us_kind", it.kind)
                        it.us_reg, it.us_cur, it.ext = d["us_reg"], d["us_cur"], d.get("ext")
                if d.get("day_close"):
                    self.day_close = d["day_close"]
                if "chart" in d:
                    bars, vols = dict(d["chart"][1]), dict(d.get("vols") or {})
                    if d["chart"][0] != it.bars_tag or bars != it.bars or vols != it.vols:
                        it.bars_v += 1                   # 有變才讓網頁重拿
                    it.bars_tag, it.bars, it.vols = d["chart"][0], bars, vols
                    it.chart_at = now
                elif d.get("chart_failed"):
                    it.chart_at = now
                if d.get("live"):                        # 兩次重抓走勢之間，用即時價更新當下這一分鐘
                    tag, off, p = d["live"]
                    if tag != it.bars_tag:
                        it.bars_tag, it.bars, it.vols = tag, {}, {}
                    if it.bars.get(off) != p:
                        it.bars[off] = p
                        it.bars_v += 1
            self.refresh_refs()
            self.errors = out["errors"]
            if any("last" in d for d in out["items"].values()):
                self.last_ok = now

    def refresh_refs(self):
        for it in self.items.values():
            if it.kind == "fut":
                ref = it.fut_ref if it.fut_ref is not None else it.ref
                if it.session == "night":
                    dc = self.day_close
                    if self.s["basis"] == "close" and dc and dc[0] == it.sid:
                        it.ref, it.ref_kind = dc[2], "較日盤收盤"
                    else:
                        it.ref, it.ref_kind = ref, "較日盤結算"
                else:
                    it.ref, it.ref_kind = ref, "較昨日結算"
            else:
                it.ref_kind = "較昨收"

    # ── 迷你條要的資料 ──
    def mini_rows(self):
        t = now_tw()
        with self.lock:
            rows = []
            for k in self.keys_of(self.cur_group):
                it = self.items[k]
                arrow, num, pct, d = it.change_cols()
                rows.append({"key": k, "short": it.short(), "code": it.key if it.kind == "stock" else "",
                             "price": it.fmt(it.last), "has_last": bool(it.last),
                             "arrow": arrow, "num": num, "pct": pct, "dir": d,
                             "closed": it.has_data and not it.trading(t)})
            groups = [(ALL, "全部")] + [(g["id"], g["name"]) for g in self.groups]
            return rows, groups, self.cur_group

    def mini_moved(self, scale=None, br=None, alpha=None):
        """迷你條被拖曳、縮放、Ctrl＋滾輪：記下來，並讓設定抽屜的滑桿同步"""
        with self.lock:
            if scale is not None:
                self.set_value("mini_scale", scale)
            if alpha is not None:
                self.set_value("mini_alpha", alpha)
            if br is not None:
                self.s["mini_br"] = [int(br[0]), int(br[1])]
        self.save_settings()
        self.notify(mini=False)

    # ── 主視窗 ↔ 迷你條 ──
    def capture_geom(self):
        w = self.window
        if not w or self.in_mini:
            return
        try:
            x, y, cw, ch = w.x, w.y, w.width, w.height
            if cw >= 420 and ch >= 360 and x > -10000 and y > -10000:
                with self.lock:
                    self.s["win"] = [x, y, cw, ch]
        except Exception:
            pass

    def to_mini(self):
        if self.quitting or not self.window:
            return
        self.capture_geom()
        self.in_mini = True
        self.from_mini = self.previewing = False
        self.save_settings()
        if self.mini:
            self.mini.post(self.mini.show)
        try:
            if self.s["mini_top"]:
                self.window.hide()
            else:
                self.window.minimize()      # 不在最上層：工作列留一個圖示，點它可叫回主視窗
        except Exception:
            pass

    def to_full(self, then_js=None):
        if self.quitting or not self.window:
            return
        self.in_mini = False
        self.from_mini = self.previewing = False
        if self.mini:
            self.mini.post(self.mini.hide)
        try:
            self.window.show()
            self.window.restore()
        except Exception:
            pass
        if then_js:
            try:
                self.window.evaluate_js(then_js)
            except Exception:
                pass

    def open_settings_from_mini(self):
        """迷你條右鍵「設定…」：主視窗與設定抽屜打開，迷你條留著（暫時保持最上層），調整時看得到"""
        if self.quitting or not self.window:
            return
        self.in_mini = False
        self.from_mini = True
        if self.mini:
            self.mini.post(self.mini.pin_top)
        try:
            self.window.show()
            self.window.restore()
            self.window.evaluate_js("window.app&&app.openSettings();1")
        except Exception:
            pass

    def preview_mini(self):
        """在主視窗調迷你條、配色時，讓迷你條浮出來當預覽"""
        if self.in_mini or self.from_mini or self.previewing or not self.mini:
            return
        self.previewing = True
        self.mini.post(self.mini.show)
        self.mini.post(self.mini.pin_top)

    def settings_closed(self):
        if self.from_mini:
            self.from_mini = False
            self.to_mini()
        elif self.previewing:
            self.previewing = False
            if self.mini and not self.in_mini:
                self.mini.post(self.mini.hide)

    def on_closing(self):
        """按主視窗的 ✕：依「關閉方式」縮成迷你條、直接結束，或先詢問"""
        if self.quitting:
            return True
        act = self.s["close_main"]
        if act == "quit":
            threading.Thread(target=self.quit, daemon=True).start()
        elif act == "mini":
            threading.Thread(target=self.to_mini, daemon=True).start()
        else:
            threading.Thread(target=self.ask_close, daemon=True).start()
        return False

    def ask_close(self):
        if self.in_mini:
            self.to_full()
        try:
            self.window.evaluate_js("window.app&&app.askClose();1")
        except Exception:
            pass

    def mini_close(self):
        """按迷你條的 ✕：直接結束，或在迷你條旁邊先詢問"""
        if self.s["close_mini"] == "quit" or not self.mini:
            self.quit()
        else:
            self.mini.post(self.mini.ask_close)

    def on_restored(self):
        """從工作列把主視窗叫回來時，把迷你條收起來"""
        if self.in_mini and not self.quitting and not self.previewing:
            self.in_mini = False
            if self.mini:
                self.mini.post(self.mini.hide)

    def on_shown(self):
        self.paint_titlebar()
        close_splash()
        if IS_WIN:                                  # Windows 關機／登出時直接結束，不要擋關機
            try:
                from Microsoft.Win32 import SystemEvents

                def ending(_sender, _args):
                    self.quitting = True
                    self.save_settings()
                SystemEvents.SessionEnding += ending
                self._session_handler = ending
            except Exception:
                pass

    def quit(self):
        if self.quitting:
            return
        self.capture_geom()
        self.quitting = True
        self.save_settings()
        self.wake.set()
        self.dirty.set()
        if self.window:
            threading.Thread(target=self.window.destroy, daemon=True).start()

    def text_colors(self, theme=None):
        """目前文字配色的三層顏色（主要、次要、輔助）"""
        theme = theme or self.theme_now
        mode = self.s["text_mode"]
        if mode == "custom":
            slot = self.s["tx_slots"][theme][self.s["tx_slot"][theme]]
            return list(slot["c"]) if slot["split"] else text_layers(slot["base"], self.bg_color(theme))
        return list(TEXT_PRESETS.get(mode, TEXT_PRESETS["neutral"])[1][theme])

    def bg_color(self, theme=None):
        """目前主題的底色"""
        theme = theme or self.theme_now
        pick = self.s["bg_pick"].get(theme)
        if pick == "custom":
            return self.s["bg_slots"][theme][self.s["bg_slot"][theme]]["c"]
        return next((c for pid, _n, c in BG_PRESETS[theme] if pid == pick), WINDOW_BG[theme])

    # ── 標題列配色（Windows 11 可以整條換色；Windows 10 只能深／淺）──
    def paint_titlebar(self):
        if not IS_WIN or not self.window:
            return
        try:
            import ctypes
            from ctypes import wintypes
            hwnd = int(self.window.native.Handle.ToInt32())
            bg, fg = self.bg_color(), self.text_colors()[0]

            def ref(h):
                return int(h[1:3], 16) | (int(h[3:5], 16) << 8) | (int(h[5:7], 16) << 16)

            def put(attr, value):
                v = ctypes.c_int(value)
                ctypes.windll.dwmapi.DwmSetWindowAttribute(wintypes.HWND(hwnd), attr, ctypes.byref(v), 4)
            put(20, 1 if self.theme_now == "dark" else 0)          # 深色標題列
            put(35, ref(bg))                                      # 標題列底色（Win11）
            put(36, ref(fg))                                      # 標題列字色（Win11）
        except Exception:
            pass

    # ── 通知網頁：有新資料就叫網頁來拿 ──
    def pusher(self):
        while not self.quitting:
            self.dirty.wait()
            if self.quitting:
                break
            time.sleep(0.05)                                      # 短時間內多次變動合併成一次
            self.dirty.clear()
            if self.window and self.page_ready:
                try:
                    self.window.evaluate_js("window.app&&setTimeout(function(){app.pull()},0);1")
                except Exception:
                    pass


class Api:
    """網頁（JavaScript）呼叫的 Python 函式：window.pywebview.api.xxx()"""

    def __init__(self, core):
        self._core = core

    def ready(self):
        self._core.page_ready = True
        return True

    def state(self, known=None):
        return self._core.state(known)

    def set_settings(self, changes):
        return self._core.set_settings(changes)

    def set_group(self, gid):
        self._core.set_group(int(gid))
        return True

    def reorder(self, gid, keys):
        return self._core.reorder(int(gid), list(keys or []))

    def toggle_member(self, key, gid):
        return self._core.toggle_member(str(key), int(gid))

    def remove_from_group(self, key, gid):
        return self._core.remove_from_group(str(key), int(gid))

    def delete_item(self, key):
        return self._core.delete_item(str(key))

    def add_code(self, code, gid):
        self._core.add_code(code, int(gid))
        return True

    def new_group(self, name):
        return self._core.new_group(name)

    def rename_group(self, gid, name):
        return self._core.rename_group(int(gid), name)

    def copy_group(self, gid):
        return self._core.copy_group(int(gid))

    def delete_group(self, gid):
        return self._core.delete_group(int(gid))

    def reorder_groups(self, ids):
        return self._core.reorder_groups(list(ids or []))

    def refresh_now(self):
        self._core.force_fetch(charts=True)
        self._core.say("立即更新中…")
        return True

    def open_url(self, which):
        url = {"taifex": TAIFEX_WEB, "twse": TWSE_WEB}.get(which)
        if url:
            webbrowser.open(url)
        return True

    def to_mini(self):
        threading.Thread(target=self._core.to_mini, daemon=True).start()
        return True

    def preview_mini(self):
        self._core.preview_mini()
        return True

    def settings_closed(self):
        threading.Thread(target=self._core.settings_closed, daemon=True).start()
        return True

    def quit(self):
        self._core.quit()
        return True


# ═══════════════════════ 迷你條（tkinter，跑在自己的執行緒）═══════════════════════
class MiniBar:
    """右下角的無邊框小條。所有 tkinter 的東西都只在這個執行緒裡碰；
    其他執行緒要它做事，一律用 post() 丟進佇列。"""
    EDGE = 7
    CURSORS = ({"l": "size_we", "r": "size_we", "t": "size_ns", "b": "size_ns",
                "tl": "size_nw_se", "br": "size_nw_se", "tr": "size_ne_sw", "bl": "size_ne_sw"}
               if IS_WIN else
               {"l": "sb_h_double_arrow", "r": "sb_h_double_arrow", "t": "sb_v_double_arrow",
                "b": "sb_v_double_arrow", "tl": "top_left_corner", "br": "bottom_right_corner",
                "tr": "top_right_corner", "bl": "bottom_left_corner"})

    def __init__(self, core):
        self.core = core
        self.q = queue.Queue()
        self.thread = threading.Thread(target=self._run, name="mini")
        self._update_pending = False
        self.root = None

    def start(self):
        self.thread.start()

    def post(self, fn):
        self.q.put(fn)

    def post_update(self):
        if not self._update_pending:
            self._update_pending = True
            self.q.put(self._update)

    def stop(self):
        self.q.put(None)

    # ── 執行緒主體 ──
    def _run(self):
        import tkinter as tk
        self.tk = tk
        root = tk.Tk()
        self.root = root
        root.withdraw()
        root.title(APP_NAME)
        root.overrideredirect(True)
        try:
            self._icons = [tk.PhotoImage(data=d) for d in (ICON_PNG_B64, ICON_PNG32_B64)]
            root.iconphoto(True, *self._icons)
        except Exception:
            pass
        self.box = tk.Frame(root, highlightthickness=1)
        self.box.pack(fill="both", expand=True)
        self.rows = {}
        self._sig = None
        self._drag = self._resize = None
        self.shown = False
        self.pal = None
        self._bind(root)
        self._bind(self.box)
        # 滑鼠移到迷你條上，右上角浮出「□ 開啟主視窗」「✕ 結束程式」
        self.hbar = tk.Frame(root, bd=0, highlightthickness=0)
        self.hbtns = []
        for text, tip, fn in (("□", "開啟主視窗", self.core.to_full), ("✕", "關閉", self.core.mini_close)):
            b = tk.Label(self.hbar, text=text, bd=0, padx=5, pady=0, highlightthickness=0, cursor="hand2")
            b.pack(side="left", padx=(0, 1))
            b.bind("<ButtonPress-1>", lambda e: "break")
            b.bind("<Double-Button-1>", lambda e: "break")
            b.bind("<B1-Motion>", lambda e: "break")
            b.bind("<ButtonRelease-1>", lambda e, f=fn: (threading.Thread(target=f, daemon=True).start(), "break")[1])
            b.bind("<Enter>", lambda e, w=b: w.config(fg=self.pal["FG"], bg=self.pal["REF_LINE"]))
            b.bind("<Leave>", lambda e, w=b: w.config(fg=self.pal["SOFT"], bg=self.pal["BORDER"]))
            self.hbtns.append(b)
        self.apply_settings()
        root.after(100, self._poll)
        root.after(300, self._hover_check)
        root.after(1000, self._tick)
        try:
            root.mainloop()
        finally:
            try:
                root.destroy()
            except Exception:
                pass
            self.rows, self.box, self.root, self._icons = {}, None, None, None
            del root

    def _poll(self):
        try:
            while True:
                fn = self.q.get_nowait()
                if fn is None:
                    self.root.quit()
                    return
                try:
                    fn()
                except Exception:
                    write_debug("迷你條錯誤", traceback.format_exc())
        except queue.Empty:
            pass
        self.root.after(80, self._poll)

    def _hover_check(self):
        """滑鼠在迷你條上就顯示右上角的按鈕，離開就收起來（拖曳、縮放時不顯示）"""
        try:
            inside = False
            if self.shown and not (self._drag or self._resize):
                px, py = self.root.winfo_pointerxy()
                x, y = self.root.winfo_rootx(), self.root.winfo_rooty()
                inside = x <= px < x + self.root.winfo_width() and y <= py < y + self.root.winfo_height()
            if inside and not self.hbar.winfo_ismapped():
                self.hbar.place(relx=1.0, x=-3, y=3, anchor="ne")
                self.hbar.lift()
            elif not inside and self.hbar.winfo_ismapped():
                self.hbar.place_forget()
        except Exception:
            pass
        self.root.after(150, self._hover_check)

    def pin_top(self):
        """設定期間迷你條暫時保持在最上層，不會被主視窗蓋住"""
        self.root.attributes("-topmost", True)

    def ask_close(self):
        """迷你條旁邊跳出的小框：確認關閉？〔結束〕〔取消〕＋記住這次的選擇"""
        if getattr(self, "_ask", None) is not None:
            return
        tk, P, s = self.tk, self.pal, self.core.s["mini_scale"]
        fs = max(8, round(MINI_BASE[1] * max(1.0, s)))
        win = tk.Toplevel(self.root)
        self._ask = win
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        box = tk.Frame(win, bg=P["BG"], highlightthickness=1, highlightbackground=P["BORDER"], highlightcolor=P["BORDER"])
        box.pack(fill="both", expand=True)
        tk.Label(box, text="確認關閉？", fg=P["FG"], bg=P["BG"], font=(F_UI, fs + 2, "bold"), anchor="w").pack(
            fill="x", padx=14, pady=(12, 8))
        remember = {"on": False}
        rmf = tk.Frame(box, bg=P["BG"], cursor="hand2")
        rmf.pack(fill="x", padx=14)
        sq = max(9, fs + 1)                              # 小方框（不靠特殊字元，每台電腦都畫得出來）
        ck = tk.Frame(rmf, width=sq, height=sq, bg=P["BG"], highlightthickness=1,
                      highlightbackground=P["SOFT"], highlightcolor=P["SOFT"])
        ck.pack(side="left", padx=(0, 7))
        rm = tk.Label(rmf, text="記住這次的選擇", fg=P["SOFT"], bg=P["BG"], font=(F_UI, fs), anchor="w")
        rm.pack(side="left")

        def flip(_e=None):
            remember["on"] = not remember["on"]
            ck.config(bg=P["SOFT"] if remember["on"] else P["BG"])
        for wdg in (rmf, ck, rm):
            wdg.bind("<Button-1>", flip)
        tk.Label(box, text="可在 設定 › 關閉方式 中更改", fg=P["REF_LINE"], bg=P["BG"], font=(F_UI, max(7, fs - 1)),
                 anchor="w").pack(fill="x", padx=14, pady=(2, 10))
        row = tk.Frame(box, bg=P["BG"])
        row.pack(fill="x", padx=10, pady=(0, 10))

        def done(quit_):
            try:
                win.destroy()
            except Exception:
                pass
            self._ask = None
            if quit_:
                if remember["on"]:
                    with self.core.lock:
                        self.core.s["close_mini"] = "quit"
                threading.Thread(target=self.core.quit, daemon=True).start()

        for text, q, main in (("結束", True, True), ("取消", False, False)):
            b = tk.Label(row, text=text, font=(F_UI, fs), padx=12, pady=3, cursor="hand2",
                         fg=P["BG"] if main else P["SOFT"], bg=P["FG"] if main else P["BORDER"])
            b.pack(side="right", padx=(6, 0))
            b.bind("<Button-1>", lambda e, q=q: done(q))
        win.bind("<Return>", lambda e: done(True))
        win.bind("<Escape>", lambda e: done(False))
        win.update_idletasks()
        w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        rx, ry, rw = self.root.winfo_rootx(), self.root.winfo_rooty(), self.root.winfo_width()
        x = max(0, rx + rw - w)
        y = ry - h - 8 if ry - h - 8 > 0 else ry + self.root.winfo_height() + 8
        win.geometry(f"{w}x{h}+{x}+{y}")
        win.focus_force()

    def _top(self):
        c = self.core
        return c.s["mini_top"] or c.from_mini or c.previewing

    def _tick(self):
        self._update()                      # 開收盤時更新「收」
        self.root.after(1000, self._tick)

    def _bind(self, w):
        w.bind("<Button-3>", self._menu)
        w.bind("<ButtonPress-1>", self._press)
        w.bind("<B1-Motion>", self._motion)
        w.bind("<ButtonRelease-1>", self._release)
        w.bind("<Motion>", self._hover)
        w.bind("<Double-Button-1>", lambda e: threading.Thread(target=self.core.to_full, daemon=True).start())
        w.bind("<Control-MouseWheel>", self._ctrl_wheel)

    # ── 顯示／隱藏 ──
    def show(self):
        self.shown = True
        self._update(force=True)
        self.root.deiconify()
        self.root.attributes("-topmost", self._top())
        self._place()

    def hide(self):
        self.shown = False
        if getattr(self, "_ask", None) is not None:
            try:
                self._ask.destroy()
            except Exception:
                pass
            self._ask = None
        self.root.withdraw()

    # ── 設定（配色、大小、透明度、最上層、行距、位置）──
    def apply_settings(self):
        c = self.core
        with c.lock:
            pal = mini_palette(c.theme_now, c.s["color_mode"], c.s["ud_slots"][c.s["ud_slot"]]["c"],
                               c.text_colors(), c.bg_color())
            alpha, top = c.s["mini_alpha"], self._top()
        if pal != self.pal:
            self.pal = pal
            self.root.configure(bg=pal["BG"])
            self.box.configure(bg=pal["BG"], highlightbackground=pal["BORDER"], highlightcolor=pal["BORDER"])
            self.hbar.configure(bg=pal["BG"])
            for b in self.hbtns:
                b.configure(bg=pal["BORDER"], fg=pal["SOFT"])
            self._sig = None                                    # 換色：整條重建
        try:
            self.root.attributes("-alpha", alpha)
        except Exception:
            pass
        self.root.attributes("-topmost", top)
        self._update(force=True)

    def _fonts(self):
        s = self.core.s["mini_scale"]
        return ((F_BIG, max(6, round(MINI_BASE[0] * s))), (F_NUM, max(6, round(MINI_BASE[1] * s))),
                (F_UI, max(6, round(MINI_BASE[1] * s))))

    def _fonts_chg(self):
        """漲跌點數、漲跌幅跟現價一樣大（字重較輕）；箭頭小一點"""
        s = self.core.s["mini_scale"]
        return (F_NUM, max(6, round(MINI_BASE[0] * 0.72 * s))), (F_NUM, max(6, round(MINI_BASE[0] * s)))

    def _rebuild(self, rows):
        tk, P = self.tk, self.pal
        for w in self.box.winfo_children():
            w.destroy()
        self.rows = {}
        f_big, f_num, f_ui = self._fonts()
        if not rows:
            lbl = tk.Label(self.box, text="（空群組）", fg=P["MUTED"], font=f_ui, bg=P["BG"], **TIGHT)
            lbl.grid(row=0, column=0, padx=10, pady=4)
            self._bind(lbl)
        for r, row in enumerate(rows):
            # 欄位：價格｜▲▼｜漲跌點數｜漲跌幅｜名稱＋收；數字都靠右對齊
            nmf = tk.Frame(self.box, bg=P["BG"])
            nm = tk.Label(nmf, text=row["short"], fg=P["MUTED"], font=f_ui, anchor="w", bg=P["BG"], **TIGHT)
            nm.pack(side="left")
            if self.core.s["mini_code"] and row["code"]:                     # 名稱後面接股票代號（淡色、小一號）
                cd = tk.Label(nmf, text=row["code"], fg=P["REF_LINE"], font=(F_NUM, max(6, f_ui[1] - 1)),
                              anchor="w", bg=P["BG"], **TIGHT)
                cd.pack(side="left", padx=(round(4 * self.core.s["mini_scale"]), 0))
                self._bind(cd)
            mk = tk.Label(nmf, text="收", fg=P["MUTED"], bg=P["BG"], bd=0, padx=2, pady=0,
                          highlightthickness=1, highlightbackground=P["REF_LINE"], highlightcolor=P["REF_LINE"])
            cells = (
                tk.Label(self.box, text="—", fg=P["FG"], font=f_big, anchor="e", bg=P["BG"], **TIGHT),
                tk.Label(self.box, text="", fg=P["MUTED"], font=f_num, anchor="center", bg=P["BG"], **TIGHT),
                tk.Label(self.box, text="", fg=P["MUTED"], font=f_num, anchor="e", bg=P["BG"], **TIGHT),
                tk.Label(self.box, text="", fg=P["MUTED"], font=f_num, anchor="e", bg=P["BG"], **TIGHT),
                nmf,
            )
            for col, (w, sticky) in enumerate(zip(cells, ("e", "", "e", "e", "w"))):
                w.grid(row=r, column=col, sticky=sticky)
            for w in cells + (nm, mk):
                self._bind(w)
            self.rows[row["key"]] = cells + (nm, mk)
        self._layout()

    def _layout(self):
        """依目前倍率設定字級與間距（拉邊框縮放時只呼叫這裡，不重建）"""
        s = self.core.s["mini_scale"]
        f_big, f_num, f_ui = self._fonts()
        n = len(self.rows)
        edge, gap, vpad = round(10 * s), round(6 * s), round(4 * s)
        extra = round(MINI_SPACINGS.get(self.core.s["mini_spacing"], MINI_SPACINGS["tight"])[1] * s)
        half = extra // 2
        f_mark = (F_UI, max(6, round((MINI_BASE[1] - 2) * s)))
        for hb in self.hbtns:
            hb.config(font=(F_UI, max(7, round((MINI_BASE[1] - 1) * s))))
        for r, cells in enumerate(self.rows.values()):
            py = ((vpad if r == 0 else half), (vpad if r == n - 1 else extra - half))
            pads = ((edge, gap), (0, round(5 * s)), (0, gap), (0, round(9 * s)), (0, edge))
            p, ar, ch, pc, nmf, nm, mk = cells
            f_ar, f_chg = self._fonts_chg()
            for w, f in zip((p, ar, ch, pc, nm), (f_big, f_ar, f_chg, f_chg, f_ui)):
                w.config(font=f)
            mk.config(font=f_mark)
            if mk.winfo_manager():
                mk.pack_configure(padx=(round(5 * s), 0))
            for w, px in zip((p, ar, ch, pc, nmf), pads):
                w.grid_configure(padx=px, pady=py)

    def _update(self, force=False):
        self._update_pending = False
        if self.root is None or (not self.shown and not force):
            return
        rows, _groups, _cur = self.core.mini_rows()
        s = self.core.s
        sig = (tuple(r["key"] for r in rows), s["mini_scale"], s["mini_spacing"], s["mini_code"])
        if sig != self._sig:
            self._sig = sig
            self._rebuild(rows)
        P = self.pal
        for row in rows:
            cells = self.rows.get(row["key"])
            if not cells:
                continue
            p, ar, ch, pc, nmf, nm, mk = cells
            color = {1: P["UP"], -1: P["DOWN"]}.get(row["dir"], P["FLAT"])
            price_fg = color if self.core.s["price_color"] == "updown" and row["has_last"] else P["MUTED"]
            p.config(text=row["price"], fg=price_fg)                  # 現價：預設用文字配色；設定可改成跟漲跌配色
            soft = mix(color, P["BG"], 0.18)                            # 漲跌數字跟現價一樣大，顏色稍淡分出主次
            ar.config(text=row["arrow"], fg=soft)
            ch.config(text=row["num"], fg=soft)
            pc.config(text=row["pct"], fg=soft)
            if nm.cget("text") != row["short"]:
                nm.config(text=row["short"])
            if row["closed"] and not mk.winfo_manager():          # 收盤：顏色不變，名稱後面加「收」
                mk.pack(side="left", padx=(round(5 * s["mini_scale"]), 0))
            elif not row["closed"] and mk.winfo_manager():
                mk.pack_forget()
        if self.shown:
            self._place()

    # ── 位置 ──
    def _work_area(self):
        if IS_WIN:
            try:
                import ctypes
                import ctypes.wintypes
                r = ctypes.wintypes.RECT()
                ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(r), 0)
                return r.left, r.top, r.right, r.bottom
            except Exception:
                pass
        return 0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight() - 40

    def _place(self):
        """以右下角為基準擺放：數字變寬、縮放時右下角不動"""
        self.root.update_idletasks()
        w, h = self.root.winfo_reqwidth(), self.root.winfo_reqheight()
        br = self.core.s["mini_br"]
        if br:
            r, b = br
        else:
            _l, _t, r, b = self._work_area()
            r, b = r - 12, b - 12
        self.root.geometry(f"{w}x{h}+{r - w}+{b - h}")

    # ── 右鍵選單 ──
    def _menu(self, e):
        tk = self.tk
        c = self.core
        _rows, groups, cur = c.mini_rows()
        m = tk.Menu(self.root, tearoff=0)
        m.add_command(label="開啟主視窗", command=lambda: threading.Thread(target=c.to_full, daemon=True).start())
        gm = tk.Menu(m, tearoff=0)
        var = tk.IntVar(value=cur)
        for gid, name in groups:
            gm.add_radiobutton(label=name, value=gid, variable=var, command=lambda g=gid: c.set_group(g))
        m.add_cascade(label="群組", menu=gm)
        code_var = tk.BooleanVar(value=c.s["mini_code"])
        self._code_var = code_var
        m.add_checkbutton(label="顯示股票代號", variable=code_var,
                          command=lambda: threading.Thread(target=c.set_settings,
                                                           args=({"mini_code": code_var.get()},), daemon=True).start())
        m.add_command(label="設定…", command=lambda: threading.Thread(target=c.open_settings_from_mini, daemon=True).start())
        m.add_separator()
        m.add_command(label="結束程式", command=c.quit)
        m.tk_popup(e.x_root, e.y_root)
        return "break"

    # ── 拖曳移動、拉邊框等比縮放、Ctrl＋滾輪透明度 ──
    def _edge(self, e):
        x = e.x_root - self.root.winfo_rootx()
        y = e.y_root - self.root.winfo_rooty()
        W, H = self.root.winfo_width(), self.root.winfo_height()
        v = "t" if y < self.EDGE else "b" if y >= H - self.EDGE else ""
        h = "l" if x < self.EDGE else "r" if x >= W - self.EDGE else ""
        return v + h

    def _hover(self, e):
        if self._resize or self._drag:
            return
        cur = self.CURSORS.get(self._edge(e), "")
        try:
            if e.widget.cget("cursor") != cur:
                e.widget.config(cursor=cur)
        except Exception:
            pass

    def _press(self, e):
        edge = self._edge(e)
        W, H = self.root.winfo_width(), self.root.winfo_height()
        x, y = self.root.winfo_x(), self.root.winfo_y()
        if edge:
            # 記下按下時的位置與大小：拉哪一邊，那一邊跟著滑鼠，對面固定
            self._resize = (edge, e.x_root, e.y_root, self.core.s["mini_scale"], W, H, x, y)
        else:
            self._drag = (e.x_root - x, e.y_root - y)

    def _motion(self, e):
        c = self.core
        if self._resize:
            edge, x0, y0, s0, W, H, wx, wy = self._resize
            dx, dy = e.x_root - x0, e.y_root - y0
            ratios = []
            if "r" in edge:
                ratios.append((W + dx) / W)
            if "l" in edge:
                ratios.append((W - dx) / W)
            if "b" in edge:
                ratios.append((H + dy) / H)
            if "t" in edge:
                ratios.append((H - dy) / H)
            ratio = max(ratios, key=lambda q: abs(q - 1))     # 拉角落時取變化較大的那邊
            lo, hi = MINI_SCALE_RANGE
            s = round(min(hi, max(lo, s0 * ratio)), 3)
            if abs(s - c.s["mini_scale"]) >= 0.01:
                with c.lock:
                    c.s["mini_scale"] = s
                self._layout()
                self.root.update_idletasks()
                w, h = self.root.winfo_reqwidth(), self.root.winfo_reqheight()
                # 拉左邊：右邊固定；其餘：左邊固定。拉上邊：下緣固定；其餘：上緣固定（角落就是固定對角）
                nx = wx + W - w if "l" in edge else wx
                ny = wy + H - h if "t" in edge else wy
                with c.lock:
                    c.s["mini_br"] = [nx + w, ny + h]
                self.root.geometry(f"{w}x{h}+{nx}+{ny}")
        elif self._drag:
            nx, ny = e.x_root - self._drag[0], e.y_root - self._drag[1]
            with c.lock:
                c.s["mini_br"] = [nx + self.root.winfo_width(), ny + self.root.winfo_height()]
            self.root.geometry(f"+{nx}+{ny}")

    def _release(self, _e):
        if self._resize or self._drag:
            self._resize = self._drag = None
            self._sig = (self._sig[0], self.core.s["mini_scale"], self._sig[2], self._sig[3]) if self._sig else None
            threading.Thread(target=self.core.mini_moved, daemon=True).start()

    def _ctrl_wheel(self, e):
        a = round(min(1.0, max(0.3, self.core.s["mini_alpha"] + (0.05 if e.delta > 0 else -0.05))), 2)
        try:
            self.root.attributes("-alpha", a)
        except Exception:
            pass
        threading.Thread(target=self.core.mini_moved, kwargs={"alpha": a}, daemon=True).start()
        return "break"


# ═══════════════════════ 啟動 ═══════════════════════
def ensure_webview():
    """載入 pywebview；沒裝就自動安裝，裝好後重新開啟程式（第一次執行才會發生）"""
    try:
        import webview
        return webview
    except ImportError:
        pass
    if getattr(sys, "frozen", False):
        raise RuntimeError("exe 裡缺少 pywebview，請重新打包")
    print("第一次執行：正在安裝 pywebview（需要網路，約 1 分鐘）…", flush=True)
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pywebview"])
    if r.returncode != 0:
        raise RuntimeError("自動安裝 pywebview 失敗。\n請在命令提示字元執行：pip install pywebview")
    subprocess.Popen([sys.executable] + sys.argv)          # 裝好後用新的程序重新開啟，最穩
    sys.exit(0)


def fatal(msg):
    write_debug("無法啟動", msg)
    close_splash()
    try:
        import tkinter as tk
        from tkinter import messagebox
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(f"{APP_NAME} {APP_EN}", f"{msg}\n\n詳細紀錄：{DEBUG_FILE}")
        root.destroy()
    except Exception:
        print(msg)
    sys.exit(1)


def write_icon_file():
    """主視窗的圖示檔（pywebview 要一個 .ico 檔案路徑）"""
    path = os.path.join(tempfile.gettempdir(), f"{APP_NAME}_icon_v{VERSION}.ico")
    try:
        if not os.path.exists(path):
            with open(path, "wb") as f:
                f.write(base64.b64decode(ICON_ICO_B64))
        return path
    except OSError:
        return None


def main():
    if "--build-exe" in sys.argv:
        sys.exit(build_exe())
    if IS_WIN:
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)   # 高解析度螢幕不模糊
        except Exception:
            pass
    try:
        webview = ensure_webview()
    except SystemExit:
        raise
    except Exception as e:
        fatal(str(e))

    core = Core()
    theme_bg = core.bg_color()
    geo = core.s["win"] or [None, None, 1000, 700]
    try:
        win = webview.create_window(
            APP_NAME, html=UI_HTML, js_api=Api(core),
            width=geo[2], height=geo[3], x=geo[0], y=geo[1], min_size=(420, 360),
            background_color=theme_bg, on_top=core.s["topmost"], text_select=False)
    except Exception:
        fatal("建立主視窗失敗：\n" + traceback.format_exc())
    core.window = win
    win.events.closing += core.on_closing
    win.events.shown += core.on_shown
    win.events.restored += core.on_restored

    core.mini = MiniBar(core)
    core.mini.start()
    threading.Thread(target=core.scheduler, name="scheduler", daemon=True).start()
    threading.Thread(target=core.pusher, name="pusher", daemon=True).start()

    try:
        webview.start(gui=None if IS_WIN else os.environ.get("TIDE_GUI") or None,
                      icon=write_icon_file(), private_mode=True)
    except Exception:
        write_debug("主視窗錯誤", traceback.format_exc())
        close_splash()
    core.quitting = True
    core.save_settings()
    core.mini.stop()
    core.mini.thread.join(timeout=5)


# ═══════════════════════ 打包成 exe（python 瀾_vX.py --build-exe）═══════════════════════
def build_exe():
    """把這支程式打包成單一 exe：dist\\瀾.exe（附圖示與啟動圖）"""
    print(f"{APP_NAME} v{VERSION}：開始打包成 exe")
    import importlib.util
    for mod, pkg in (("PyInstaller", "pyinstaller"), ("webview", "pywebview")):
        if importlib.util.find_spec(mod) is None:
            print(f"找不到 {pkg}，請先執行：pip install pyinstaller pywebview")
            return 1
    src = os.path.abspath(sys.argv[0])
    work = os.path.join(BASE_DIR, "build")
    dist = os.path.join(BASE_DIR, "dist")
    os.makedirs(work, exist_ok=True)
    ico, png = os.path.join(work, "app.ico"), os.path.join(work, "splash.png")
    with open(ico, "wb") as f:
        f.write(base64.b64decode(ICON_ICO_B64))
    with open(png, "wb") as f:
        f.write(base64.b64decode(SPLASH_PNG_B64))
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile", "--windowed",
           "--name", APP_NAME, "--icon", ico, "--splash", png,
           "--exclude-module", "PyQt5", "--exclude-module", "PyQt6", "--exclude-module", "PySide2",
           "--exclude-module", "PySide6", "--exclude-module", "gi", "--exclude-module", "cefpython3",
           "--distpath", dist, "--workpath", work, "--specpath", work, src]
    print("執行：" + " ".join(f'"{c}"' if " " in c else c for c in cmd))
    code = subprocess.call(cmd)
    exe = os.path.join(dist, APP_NAME + (".exe" if IS_WIN else ""))
    if code == 0 and os.path.exists(exe):
        print(f"\n完成！檔案在：{exe}")
        print("設定檔「瀾_設定.json」放在 exe 旁邊，就能沿用你的群組與自選股。")
        print("（也可以把舊的「潮汐_設定.json」放在 exe 旁邊，第一次開啟會自動沿用）")
        if IS_WIN:
            try:
                os.startfile(dist)
            except OSError:
                pass
        return 0
    print("\n打包失敗，請把上面的訊息貼給 Claude。")
    return 1


# ═══════════════════════ 主視窗的網頁（HTML／CSS／JavaScript）═══════════════════════
UI_HTML = r'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>瀾</title>
<style>
:root{--bg:#0E1013;--card:#15181C;--card-h:#191C21;--line:#22262C;--hi:#DFE1E4;--mid:#A2A7AE;--lo:#6B7079;--faint:#3A3F47;
 --sel:#23272D;--panel:#121417;--refc:#3A3F47;--menu:#1A1D22;--menu-line:#2A2E35;--shadow:rgba(0,0,0,.5);
 --scrim:rgba(6,7,9,.55);--err:#E5534B}
body.light{--bg:#F6F7F9;--card:#FFFFFF;--card-h:#FCFCFD;--line:#E3E6EA;--hi:#2F343B;--mid:#6A7079;--lo:#8C929B;--faint:#C9CED5;
 --sel:#EDEFF2;--panel:#FFFFFF;--refc:#C9CED5;--menu:#FFFFFF;--menu-line:#E3E6EA;--shadow:rgba(30,35,45,.18);
 --scrim:rgba(40,44,52,.28);--err:#CF222E}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden}
body{--k:1;--cw:232px;--fp:30px;--fn:14px;--fc:13px;--sh:46px;--pt:15px;--px:18px;--lp:21px;--ln:15px;--lsh:34px;--lpy:11px;
 --up:var(--hi);--down:var(--hi);--flat:var(--mid);--spark:color-mix(in srgb,var(--hi) 55%,var(--mid))}
body{background:var(--bg);color:var(--hi);font-family:"Segoe UI","Microsoft JhengHei UI","Microsoft JhengHei","Noto Sans CJK TC",sans-serif;
 font-size:13px;-webkit-font-smoothing:antialiased;user-select:none;-webkit-user-select:none;cursor:default}
input,textarea{user-select:text;-webkit-user-select:text;font-family:inherit}
button{font-family:inherit;border:0;background:none;color:inherit;cursor:default}
.num{font-family:"Segoe UI","DejaVu Sans",sans-serif;font-variant-numeric:tabular-nums}
::-webkit-scrollbar{width:9px;height:9px}::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--faint);border-radius:5px;border:2px solid var(--bg)}
::-webkit-scrollbar-corner{background:transparent}
[hidden]{display:none!important}

/* ── 上方：分頁＋時鐘＋按鈕 ── */
header{position:absolute;top:0;left:0;right:0;height:66px;display:flex;align-items:center;gap:16px;padding:0 24px;z-index:20;
 background:var(--bg);transition:transform .2s ease,box-shadow .2s}
body.hdr-fold.hdr-closed header{transform:translateY(-100%)}
body.hdr-fold.hdr-closed #dash{top:0;padding-top:24px}
#hdrHandle{position:fixed;left:50%;top:50px;transform:translateX(-50%);z-index:21;width:44px;height:16px;border-radius:8px;
 display:none;place-items:center;color:var(--lo);transition:top .2s ease,background .15s,color .15s}
#hdrHandle:hover{background:var(--sel);color:var(--hi)}
#hdrHandle svg{transition:transform .2s ease}
body.hdr-fold #hdrHandle{display:grid}
body.hdr-fold.hdr-closed #hdrHandle{top:4px}
body.hdr-fold:not(.hdr-closed) #hdrHandle svg{transform:rotate(180deg)}
body.indetail #hdrHandle{display:none!important}
.tabs{display:flex;gap:2px;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:3px;
 overflow-x:auto;scrollbar-width:none;min-width:0;flex:0 1 auto}
.tabs::-webkit-scrollbar{display:none}
.tab{font-size:13px;color:var(--lo);padding:5px 14px;border-radius:7px;white-space:nowrap;flex:none}
.tab:hover{color:var(--mid)}.tab.on{background:var(--sel);color:var(--hi)}
.right{margin-left:auto;display:flex;align-items:center;gap:4px;flex:none}
.status{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--mid);margin-right:8px}
.clock{letter-spacing:.3px}
.dot{width:7px;height:7px;border-radius:50%;background:var(--mid);position:relative;flex:none}
.dot.idle{background:var(--faint)}
.dot.hollow{background:transparent;box-shadow:inset 0 0 0 1.5px var(--mid)}
.dot.err{background:transparent;box-shadow:inset 0 0 0 1.5px var(--err)}
.dot.err::after{content:"!";position:absolute;left:9px;top:-5px;font-size:11px;font-weight:700;color:var(--err)}
.dot.err{margin-right:6px}
.dot.flash{animation:fl .7s ease-out}
@keyframes fl{0%{background:var(--hi);box-shadow:0 0 0 4px color-mix(in srgb,var(--hi) 25%,transparent)}100%{}}
.stag{font-size:11px;color:var(--lo);border:1px solid var(--faint);border-radius:4px;padding:0 5px;line-height:16px}
.ib{width:32px;height:32px;border-radius:8px;display:grid;place-items:center;color:var(--mid)}
.ib:hover,.ib.on{background:var(--sel);color:var(--hi)}
.tabtools{display:flex;gap:2px;flex:none;margin-left:-8px}
.ib.sm{width:28px;height:28px;color:var(--lo);font-size:17px;font-weight:300}
.ib.sm:hover{color:var(--hi)}
.more{position:absolute;top:9px;right:9px;width:28px;height:24px;border-radius:7px;display:grid;place-items:center;color:var(--mid);
 background:var(--sel);font-size:15px;letter-spacing:1px;opacity:0;pointer-events:none;transition:opacity .12s}
.card:hover .more{opacity:1;pointer-events:auto}.card.dragging .more{opacity:0}
.more:hover{color:var(--hi);background:color-mix(in srgb,var(--sel) 60%,var(--faint))}
.card:hover .c-sub{opacity:0}
body.list .card{padding-right:48px}
body.list .more{top:50%;margin-top:-12px;right:10px}
body.list .card:hover .c-sub{opacity:1}
.addcard{border:1.5px dashed var(--faint);border-radius:14px;min-height:calc(var(--fp) * 2.2 + var(--sh) + 40px);display:flex;align-items:center;justify-content:center;gap:8px;
 color:var(--lo);font-size:13px;transition:border-color .15s,color .15s}
.addcard:hover{border-color:var(--lo);color:var(--hi)}
.addcard b{font-size:20px;font-weight:300}
body.list .addcard{min-height:0;border:0;border-radius:10px;justify-content:flex-start;padding:14px 12px}
body.list .addcard:hover{background:var(--card)}
.d-name .more{position:static;display:inline-grid;opacity:1;pointer-events:auto;margin-left:10px;vertical-align:middle;background:transparent}
.d-name .more:hover{background:var(--sel)}
.picklist{max-height:240px;overflow-y:auto;border:1px solid var(--line);border-radius:8px;margin-top:10px;padding:4px}
.pk{display:flex;align-items:center;gap:10px;padding:6px 8px;border-radius:6px;font-size:13px;color:var(--mid)}
.pk:hover{background:var(--card);color:var(--hi)}
.pk small{color:var(--lo);font-size:11px;margin-left:auto}
.modal .lab{font-size:12px;color:var(--lo);margin-top:14px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.chip{font-size:12px;color:var(--mid);background:var(--card);border:1px solid var(--line);border-radius:14px;padding:4px 11px}
.chip:hover{color:var(--hi);border-color:var(--faint)}
.chip.dis{opacity:.35}

/* ── 儀表板 ── */
body.size-s{--cw:188px;--fp:24px;--fn:13px;--fc:12px;--sh:36px;--pt:12px;--px:14px;--lp:18px;--ln:14px;--lsh:28px;--lpy:8px}
body.size-l{--cw:300px;--fp:38px;--fn:16px;--fc:15px;--sh:60px;--pt:18px;--px:22px;--lp:26px;--ln:17px;--lsh:42px;--lpy:14px}
#dash{position:absolute;top:66px;left:0;right:0;bottom:0;overflow-y:auto;padding:2px 24px 24px;transition:top .2s ease,padding-top .2s ease}
.grid{position:relative;display:grid;grid-template-columns:repeat(auto-fill,minmax(calc(var(--cw) * var(--k)),1fr));gap:14px}
.card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:var(--pt) var(--px) 0;overflow:hidden;
 display:grid;grid-template-areas:"head" "body" "sp";grid-template-columns:minmax(0,1fr);touch-action:none;transition:border-color .15s,background .15s}
.card:hover{border-color:var(--faint);background:var(--card-h)}
.card.dragging{z-index:5;pointer-events:none;box-shadow:0 14px 30px var(--shadow);border-color:var(--faint);transition:none}
.c-head{grid-area:head;display:flex;justify-content:space-between;align-items:baseline;gap:10px;min-width:0}
.c-name{font-size:calc(var(--fn) * var(--k));font-weight:500;color:var(--mid);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.c-sub{font-size:11px;color:var(--lo);white-space:nowrap;flex:0 1000 auto;min-width:0;overflow:hidden;display:flex;align-items:center;gap:6px}
.c-sub .st{overflow:hidden;text-overflow:ellipsis;min-width:0}.c-sub .ctag{flex:none}
.ctag{font-size:10px;color:var(--lo);border:1px solid var(--faint);border-radius:4px;padding:0 4px;line-height:15px}
.c-body{grid-area:body;min-width:0}
.c-price{font-size:calc(var(--fp) * var(--k));font-weight:500;letter-spacing:-.3px;margin-top:8px;display:flex;align-items:center;gap:10px;white-space:nowrap}
.lim{font-size:11px;font-weight:600;letter-spacing:1px;padding:2px 7px;border-radius:6px;background:var(--hi);color:var(--bg)}
body:not(.mono) .lim.up{background:var(--up);color:#fff}body:not(.mono) .lim.dn{background:var(--down);color:#fff}
.c-chg{display:flex;gap:calc(12px * var(--k));font-size:calc(var(--fc) * var(--k));font-weight:500;margin-top:2px;white-space:nowrap;color:var(--hi)}
.ar{font-size:12px;margin-right:4px}
.d1{color:var(--up)}.d-1{color:var(--down)}.d0{color:var(--flat)}
body.pc-updown:not(.mono) .pd1>span:first-child{color:var(--up)}body.pc-updown:not(.mono) .pd-1>span:first-child{color:var(--down)}
.muted{color:var(--lo);font-weight:400}
.c-ext{font-size:calc(11px * var(--k));color:var(--lo);margin-top:3px;white-space:nowrap;display:flex;gap:8px;align-items:baseline}
.c-ext:empty{display:none}
.c-ext .el{border:1px solid var(--faint);border-radius:4px;padding:0 4px;font-size:10px;line-height:14px}
.c-ext .ep{color:var(--mid)}
body.list .c-ext{justify-content:flex-end}
#dExt{font-size:12px;margin-top:6px}
.c-sp{grid-area:sp;margin:10px calc(-1 * var(--px)) 0;height:calc(var(--sh) * var(--k))}
.c-sp{overflow:hidden;min-width:0}.c-sp svg{display:block}
.empty{color:var(--lo);font-size:13px;line-height:1.9;padding:40px 4px}

/* 清單版面 */
body.list .grid{grid-template-columns:1fr;gap:0}
body.list .card{grid-template-areas:"head sp body";grid-template-columns:minmax(96px,26%) minmax(0,1fr) var(--nw,150px);align-items:center;
 column-gap:22px;border:0;border-bottom:1px solid var(--line);border-radius:10px;padding:var(--lpy) 12px;background:transparent}
body.list .card:hover{background:var(--card);border-color:transparent}
body.list .card.dragging{background:var(--card)}
body.list .c-head{flex-direction:column;align-items:flex-start;gap:3px}
body.list .c-name{font-size:calc(var(--ln) * var(--k));font-weight:500;color:var(--hi)}
body.list .c-body{text-align:right}
body.list .c-price{font-size:calc(var(--lp) * var(--k));margin-top:0;justify-content:flex-end}
body.list .c-chg{justify-content:flex-end;font-size:12px;margin-top:3px}
body.list .c-sp{margin:0;height:calc(var(--lsh) * var(--k))}
body.list.narrow1 .c-sp{visibility:hidden}
body.list.narrow1 .card{grid-template-columns:minmax(0,1fr) 0 var(--nw,150px);column-gap:12px}
body.list.narrow2 .c-sub{display:none}

/* ── 放大走勢 ── */
#detail{position:absolute;top:0;left:0;right:0;bottom:0;display:flex;flex-direction:column;padding:0 28px 18px;background:var(--bg)}
.d-top{display:flex;justify-content:space-between;align-items:center;height:66px;flex:none}
.back{font-size:13px;color:var(--mid);display:flex;align-items:center;gap:6px;padding:6px 10px 6px 4px;border-radius:7px}
.back:hover{color:var(--hi);background:var(--sel)}
.seg{display:inline-flex;gap:2px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:2px;flex:none}
.seg span{font-size:12px;color:var(--lo);padding:3px 11px;border-radius:6px;white-space:nowrap}
.seg span:hover{color:var(--mid)}.seg span.on{background:var(--sel);color:var(--hi)}
.d-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex:none;flex-wrap:wrap}
.d-name{font-size:20px;font-weight:600}.d-name small{font-size:12px;color:var(--lo);font-weight:400;margin-left:10px}
.d-price{font-size:52px;font-weight:500;letter-spacing:-.5px;margin-top:2px;display:flex;align-items:center;gap:14px;line-height:1.15}
.d-price .lim{font-size:13px;padding:3px 9px}
.d-chg{font-size:15px;font-weight:500;display:flex;gap:14px;align-items:center;margin-top:2px}
.d-chg .ar{font-size:13px}
.basis{font-size:11px;color:var(--lo);font-weight:400}
.stats{display:flex;gap:26px;text-align:right;padding-bottom:4px}
.stats div{font-size:11px;color:var(--lo)}.stats b{display:block;font-size:15px;color:var(--hi);font-weight:500;margin-top:3px}
.chartbox{position:relative;flex:1;min-height:120px;margin-top:16px}
#dchart{position:absolute;inset:0}
#dchart svg{display:block}
.tip{position:absolute;top:2px;font-size:12px;background:var(--sel);border:1px solid var(--line);border-radius:7px;padding:4px 9px;
 color:var(--hi);white-space:nowrap;pointer-events:none}
.tip span{color:var(--lo);margin-right:8px}
.tip .tv{margin:0 0 0 12px}
.loading{position:absolute;inset:0;display:grid;place-items:center;color:var(--lo);font-size:13px}

/* ── 右下角提示 ── */
#toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,10px);background:var(--menu);border:1px solid var(--menu-line);
 color:var(--hi);font-size:13px;padding:9px 16px;border-radius:10px;box-shadow:0 10px 26px var(--shadow);opacity:0;
 transition:opacity .2s,transform .2s;pointer-events:none;z-index:60;max-width:80vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.act{pointer-events:auto}
#toast button{margin-left:14px;color:var(--hi);font-weight:600;text-decoration:underline;text-underline-offset:3px}
#toast.err{border-color:color-mix(in srgb,var(--err) 55%,var(--menu-line))}
#toast.err::before{content:"!";color:var(--err);font-weight:700;margin-right:8px}

/* ── 右鍵選單 ── */
.menu{position:fixed;z-index:50;background:var(--menu);border:1px solid var(--menu-line);border-radius:12px;padding:6px;
 box-shadow:0 14px 34px var(--shadow);min-width:200px;max-width:320px}
.mi{display:flex;justify-content:space-between;align-items:center;gap:16px;font-size:13px;color:var(--mid);padding:7px 12px;border-radius:7px;white-space:nowrap}
.mi:hover,.mi.hv{background:var(--sel);color:var(--hi)}
.mi small{color:var(--lo);font-size:11px}
.mi.danger:hover{color:var(--err)}
.mi .ck{width:14px;color:var(--hi);font-size:12px;margin-right:8px;display:inline-block}
.msep{height:1px;background:var(--line);margin:5px 8px}
.mlbl{font-size:11px;color:var(--lo);letter-spacing:1px;padding:6px 12px 3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}

/* ── 設定抽屜 ── */
#scrim{position:fixed;inset:0;background:var(--scrim);opacity:0;pointer-events:none;transition:opacity .2s;z-index:30}
#scrim.show{opacity:1;pointer-events:auto}
#drawer{position:fixed;top:0;right:0;bottom:0;width:372px;max-width:100vw;background:var(--panel);border-left:1px solid var(--line);
 box-shadow:-20px 0 40px var(--shadow);display:flex;flex-direction:column;z-index:31;transform:translateX(105%);transition:transform .22s ease}
#drawer.show{transform:none}
.dr-hd{display:flex;justify-content:space-between;align-items:center;padding:18px 18px 6px 24px}
.dr-hd b{font-size:16px;font-weight:600}
.dr-bd{flex:1;overflow-y:auto;padding:0 24px 18px}
h4{font-size:11px;color:var(--lo);font-weight:500;letter-spacing:1.5px;margin:18px 0 6px}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:34px;font-size:13px;color:var(--mid);white-space:nowrap}
.row .note,.row.note{font-size:11px;color:var(--lo)}
#tcNote{color:var(--err)}
.sws{display:flex;gap:5px;flex-wrap:wrap;justify-content:flex-end;white-space:normal}
.sw{width:22px;height:22px;border-radius:50%;border:2px solid transparent;position:relative;flex:none}
.sw.on{border-color:var(--hi)}
.sw b{position:absolute;inset:2px;border-radius:50%}
.bsw b{box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--mid) 55%,transparent)}
.swname{font-size:11px;color:var(--lo);text-align:right;margin-top:-2px}
.base{display:block;font-size:11px;color:var(--lo);text-align:right;margin-top:3px;text-decoration:underline;text-underline-offset:2px;text-decoration-color:var(--faint)}
.base:hover{color:var(--hi)}
.ccs{display:flex;gap:12px;align-items:center}
.cc{display:flex;align-items:center;gap:5px;font-size:12px;color:var(--lo)}
.cc input{width:26px;height:22px;border:1px solid var(--line);border-radius:6px;background:var(--card);padding:1px;cursor:default}
.cc input::-webkit-color-swatch-wrapper{padding:0}.cc input::-webkit-color-swatch{border:0;border-radius:4px}
.sl{display:flex;align-items:center;gap:10px}
.sl span{font-size:12px;color:var(--lo);width:40px;text-align:right}
input[type=range]{-webkit-appearance:none;appearance:none;width:150px;height:18px;background:transparent}
input[type=range]::-webkit-slider-runnable-track{height:4px;border-radius:2px;background:linear-gradient(var(--mid),var(--mid)) 0/var(--p,50%) 100% no-repeat,var(--sel)}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:var(--hi);margin-top:-5px}
.tg{width:36px;height:20px;border-radius:10px;background:var(--sel);position:relative;flex:none;transition:background .15s}
.tg::after{content:"";position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:var(--lo);transition:left .15s}
.tg.on{background:var(--hi)}.tg.on::after{left:19px;background:var(--bg)}
.btn{font-size:12px;color:var(--hi);background:var(--sel);border-radius:8px;padding:6px 12px;white-space:nowrap}
.btn:hover{background:color-mix(in srgb,var(--sel) 70%,var(--faint))}
.btn.main{background:var(--hi);color:var(--bg);font-weight:600}
.btn.danger{background:var(--err);color:#fff}
.btns{display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
.dr-ft{border-top:1px solid var(--line);padding:14px 24px;display:flex;align-items:center;gap:12px;flex:none}
.dr-ft .t{font-size:13px;color:var(--hi)}.dr-ft .t small{color:var(--lo);font-size:11px;margin-left:6px}
.dr-ft .m{font-size:11px;color:var(--lo);margin-top:2px}
.dr-disc{font-size:11px;color:var(--lo);line-height:1.6;padding:0 24px 14px;flex:none}
.dr-disc .d2{margin-top:4px}
.modal p.d2{margin-top:8px}
.modal .disc-hd{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.modal .disc-hd b{font-size:15px}.modal .disc-hd small{display:block;font-size:11px;color:var(--lo);font-weight:400;margin-top:2px}

/* ── 說明 ── */
.cust{border-left:2px solid var(--line);padding-left:10px;margin:2px 0 6px}
.slots{display:flex;align-items:center;gap:4px;justify-content:flex-end;flex-wrap:wrap;margin:6px 0 2px}
.slot{font-size:12px;color:var(--lo);padding:3px 9px;border-radius:6px;background:var(--card);border:1px solid var(--line);white-space:nowrap}
.slot:hover{color:var(--hi)}.slot.on{color:var(--hi);border-color:var(--faint);background:var(--sel)}
.sl-act{font-size:11px;color:var(--lo);padding:3px 6px;border-radius:6px;white-space:nowrap}.sl-act:hover{color:var(--hi);background:var(--sel)}
.sl-act.dim{opacity:.35}.sl-act.dim:hover{background:none;color:var(--lo)}
.sl-open{margin-left:4px;color:var(--mid)}
.sl-acts{display:flex;justify-content:flex-end;gap:2px;margin:2px 0}
.cchip{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--lo)}
.cchip b{width:28px;height:20px;border-radius:6px;border:1px solid var(--line);display:block}
.cchip:hover b{border-color:var(--lo)}
.pop.palette{width:auto;padding:12px 12px 10px;z-index:41}
.pgrid{display:grid;grid-template-columns:repeat(12,15px);gap:3px}
.pc{width:15px;height:15px;border-radius:3px;box-shadow:inset 0 0 0 1px rgba(128,128,128,.22);transition:transform .08s}
.pc:hover{transform:scale(1.6);position:relative;z-index:1;box-shadow:0 0 0 1.5px var(--menu),0 2px 6px var(--shadow)}
.pc.on{outline:2px solid var(--hi);outline-offset:1px}
.pfoot .hx{display:flex;align-items:center;gap:6px;font-variant-numeric:tabular-nums}.pfoot .hx i{width:12px;height:12px;border-radius:3px;display:block}
.pfoot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:10px;font-size:11px;color:var(--lo)}
.pop{position:fixed;z-index:40;width:330px;background:var(--menu);border:1px solid var(--menu-line);border-radius:12px;
 box-shadow:0 14px 34px var(--shadow);padding:16px 18px;font-size:12px;color:var(--mid);line-height:1.75}
.pop h5{font-size:11px;color:var(--lo);font-weight:500;letter-spacing:1.5px;margin:2px 0 4px}
.pop h5:not(:first-child){margin-top:12px}
.pop b{color:var(--hi);font-weight:500}
.pop .ft{border-top:1px solid var(--line);margin-top:12px;padding-top:10px;color:var(--lo);display:flex;align-items:center;gap:8px}

/* ── 對話框 ── */
.mwrap{position:fixed;inset:0;z-index:45;background:var(--scrim);display:grid;place-items:center}
.modal{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 20px 50px var(--shadow);width:min(380px,92vw);padding:20px 22px 18px}
.modal h3{font-size:15px;font-weight:600;margin-bottom:10px}
.modal p{font-size:13px;color:var(--mid);line-height:1.7}
.modal .in{width:100%;margin-top:4px;background:var(--card);border:1px solid var(--line);border-radius:8px;color:var(--hi);font-size:14px;padding:8px 10px;outline:none}
.modal .in:focus{border-color:var(--faint)}
.modal .msg{font-size:12px;color:var(--err);min-height:18px;margin-top:6px}
.modal .btns{margin-top:12px}
.modal .remember{display:flex;align-items:center;gap:8px;margin-top:14px;font-size:12px;color:var(--mid);cursor:pointer;user-select:none}
.modal .remember i{width:14px;height:14px;border:1px solid var(--faint);border-radius:4px;display:grid;place-items:center;font-style:normal;font-size:10px;color:var(--hi)}
.modal .remember.on i{background:var(--sel);border-color:var(--lo)}
.modal .cnote{font-size:11px;color:var(--lo);margin-top:6px}

/* ── 排序與顯示 ── */
.mgr{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 20px 50px var(--shadow);
 width:min(780px,94vw);height:min(560px,88vh);display:flex;flex-direction:column;padding:16px 20px 16px}
.mgr-hd{display:flex;align-items:center;gap:14px;flex:none}
.mgr-hd b{font-size:15px;font-weight:600}
.mgr-hd .x{margin-left:auto}
.mgr-bd{flex:1;min-height:0;display:flex;flex-direction:column;margin-top:12px}
.addrow{display:flex;align-items:center;gap:8px;flex:none;margin-bottom:10px}
.addrow input{width:150px;background:var(--card);border:1px solid var(--line);border-radius:8px;color:var(--hi);font-size:13px;padding:6px 10px;outline:none}
.addrow input:focus{border-color:var(--faint)}
.hint{font-size:11px;color:var(--lo)}
.mtx-wrap{flex:1;min-height:0;overflow:auto;border:1px solid var(--line);border-radius:10px}
table.mtx{border-collapse:separate;border-spacing:0;font-size:13px;min-width:100%}
.mtx th{position:sticky;top:0;background:var(--panel);font-weight:500;color:var(--mid);font-size:12px;padding:9px 12px;border-bottom:1px solid var(--line);white-space:nowrap;z-index:1}
.mtx th:first-child,.mtx td:first-child{position:sticky;left:0;background:var(--panel);text-align:left;z-index:2}
.mtx td{padding:6px 12px;border-bottom:1px solid var(--line);text-align:center;white-space:nowrap}
.mtx tr:last-child td{border-bottom:0}
.mtx td small{color:var(--lo);font-size:11px;margin-left:8px}
.mtx tbody tr:hover td{background:var(--card)}
.ckb{display:inline-block;width:18px;height:18px;border-radius:5px;border:1.5px solid var(--faint);position:relative;vertical-align:middle}
.ckb.on{background:var(--hi);border-color:var(--hi)}
.ckb.on::after{content:"";position:absolute;left:5px;top:1.5px;width:4px;height:9px;border:solid var(--bg);border-width:0 2px 2px 0;transform:rotate(45deg)}
.sort{flex:1;min-height:0;display:flex;gap:16px}
.gl{width:210px;display:flex;flex-direction:column;flex:none}
.il{flex:1;min-width:0;display:flex;flex-direction:column}
.lbl{font-size:11px;color:var(--lo);letter-spacing:1px;margin-bottom:6px;flex:none}
.ttl{font-size:14px;font-weight:600;margin-bottom:8px;flex:none}
.list{flex:1;min-height:0;overflow-y:auto;border:1px solid var(--line);border-radius:10px;padding:4px;position:relative}
.li{display:flex;align-items:center;gap:10px;padding:7px 10px;border-radius:7px;font-size:13px;color:var(--mid);background:var(--panel);touch-action:none}
.li:hover{background:var(--card);color:var(--hi)}
.li.sel{background:var(--sel);color:var(--hi)}
.li.dragging{position:relative;z-index:5;pointer-events:none;box-shadow:0 8px 20px var(--shadow);background:var(--sel)}
.li .h{color:var(--faint);font-size:13px;width:10px}
.li .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.li small{color:var(--lo);font-size:11px}
.li .rm{color:var(--lo);width:22px;height:22px;display:grid;place-items:center;border-radius:6px;font-size:12px}
.li .rm:hover{background:var(--faint);color:var(--hi)}
.gbtns{display:flex;gap:4px;margin-top:8px;flex:none;flex-wrap:wrap}
.gbtns span{font-size:12px;color:var(--mid);padding:4px 8px;border-radius:6px}
.gbtns span:hover{background:var(--sel);color:var(--hi)}
.il .hint{margin-top:8px;flex:none}
</style></head>
<body class="mono">
<header>
 <div class="tabs" id="tabs"></div>
 <div class="tabtools"><button class="ib sm" id="btnAddGroup" title="新增群組">＋</button><button class="ib sm" id="btnSort" title="排序與顯示"></button></div>
 <div class="right">
  <div class="status" id="status"><span class="dot" id="dot"></span><span class="clock num" id="clock">--:--:--</span><span class="stag" id="stag" hidden></span></div>
  <button class="ib" id="btnHelp" title="說明"></button>
  <button class="ib" id="btnMini" title="縮成迷你條"></button>
  <button class="ib" id="btnGear" title="設定"></button>
 </div>
</header>
<button id="hdrHandle" title="展開／收起上方列"><svg width="18" height="7" viewBox="0 0 18 7"><path d="M1.5 1.2 L9 5.6 L16.5 1.2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<main id="dash"><div class="grid" id="grid"></div><div class="empty" id="empty" hidden>這個群組還沒有標的</div></main>

<section id="detail" hidden>
 <div class="d-top"><span class="back" id="back">‹ 全部</span>
  <div class="seg" id="rangeSeg"><span data-v="center">昨收中心</span><span data-v="limit">漲跌停</span><span data-v="auto">自動</span></div></div>
 <div class="d-head">
  <div><div class="d-name"><span id="dName"></span><button class="more" id="dMore" title="更多">⋯</button></div>
   <div class="d-price num" id="dPrice"></div>
   <div class="d-chg num" id="dChg"></div><div class="c-ext num" id="dExt"></div></div>
  <div class="stats num" id="dStats"></div>
 </div>
 <div class="chartbox"><div id="dchart"></div></div>
</section>

<div id="toast"></div>
<div id="menu" class="menu" hidden></div>
<div id="submenu" class="menu" hidden></div>
<div id="help" class="pop" hidden></div>
<div id="palette" class="pop palette" hidden></div>
<input type="color" id="fullPick" style="position:fixed;left:-100px;top:0;opacity:0;width:1px;height:1px">
<div id="scrim"></div>
<aside id="drawer"></aside>
<div id="modalRoot"></div>

<script>
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const ALL = 0;
let api = null, uid = 0;

const ICON = {
 gear: '<svg width="15" height="15" viewBox="0 0 24 24"><path d="M12.00 4.40 L13.95 2.19 L15.83 2.76 L16.22 5.68 L17.37 6.63 L20.31 6.44 L21.24 8.17 L19.45 10.52 L19.60 12.00 L21.81 13.95 L21.24 15.83 L18.32 16.22 L17.37 17.37 L17.56 20.31 L15.83 21.24 L13.48 19.45 L12.00 19.60 L10.05 21.81 L8.17 21.24 L7.78 18.32 L6.63 17.37 L3.69 17.56 L2.76 15.83 L4.55 13.48 L4.40 12.00 L2.19 10.05 L2.76 8.17 L5.68 7.78 L6.63 6.63 L6.44 3.69 L8.17 2.76 L10.52 4.55 Z M15.2 12 A3.2 3.2 0 1 0 8.8 12 A3.2 3.2 0 1 0 15.2 12 Z" fill="currentColor" fill-rule="evenodd" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></svg>',
 sort: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M5 7h14M5 12h10M5 17h6"/></svg>',
 mini: '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2.5" opacity=".45"/><rect x="11" y="13" width="8" height="5" rx="1.2" fill="currentColor" stroke="none"/></svg>',
 help: '<svg width="15" height="15" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9.3 9.4a2.8 2.8 0 1 1 3.9 2.6c-.8.4-1.2.9-1.2 1.8v.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.15" fill="currentColor"/></svg>',
 logo: s => {
  const wave = (y, amp, ph, x0, x1, n) => { let d = ''; for (let i = 0; i <= 60; i++) { const x = x0 + (x1 - x0) * i / 60, yy = y + amp * Math.sin(ph + i / 60 * Math.PI * 2 * n); d += (i ? 'L' : 'M') + x.toFixed(2) + ' ' + yy.toFixed(2); } return d; };
  const P = (d, c, w) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  const inner = s <= 32
   ? P(wave(42, 6, .4, 20, 80, 1.2), '#A9AEB5', 8) + P(wave(64, 6, 1.9, 20, 80, 1.2), '#5E636B', 8)
   : P(wave(40, 3.5, .2, 18, 82, 1.8), '#D3D6DB', 3.2) + P(wave(52, 3.5, 1, 18, 82, 1.8), '#9EA3AA', 3.2) + P(wave(64, 3.5, 1.8, 18, 82, 1.8), '#5E636B', 3.2);
  return `<svg width="${s}" height="${s}" viewBox="0 0 100 100"><rect x="1" y="1" width="98" height="98" rx="22" fill="#fff" stroke="#D2D5DA" stroke-width="${s <= 32 ? 2.4 : 1.2}"/>${inner}</svg>`;
 },
};
const UPDOWN = {dark: {color: ['#F0494B', '#2DBE6C'], intl: ['#2DBE6C', '#F0494B'], blue: ['#6CB8FF', '#3D73E0']},
               light: {color: ['#D93025', '#188038'], intl: ['#188038', '#D93025'], blue: ['#2E8FE6', '#1F4FB0']}};

/* ═══════════ 資料：向 Python 拿狀態 ═══════════ */
const app = {
 st: null, bars: {}, vols: {}, known: {}, detailKey: null, pulling: false, again: false, lastFlash: 0, lastOk: null, dragging: false,
 async pull() {
  if (!api) return;
  if (this.pulling) { this.again = true; return; }
  this.pulling = true;
  try { this.merge(await api.state(this.known)); }
  catch (e) { console.log(e); }
  finally { this.pulling = false; if (this.again) { this.again = false; this.pull(); } }
 },
 merge(s) {
  for (const k in s.items) {
   const it = s.items[k];
   if (it.bars) { this.bars[k] = it.bars; this.vols[k] = it.vols || []; this.known[k] = it.bars_v; delete it.bars; delete it.vols; }
  }
  for (const k in this.bars) if (!s.items[k]) { delete this.bars[k]; delete this.vols[k]; delete this.known[k]; }
  this.st = s;
  if (s.flash && s.flash.id !== this.lastFlash) { this.lastFlash = s.flash.id; toast(s.flash.msg, s.flash.kind); }
  if (!s.settings.disclaimer_ok && !this.discShown) { this.discShown = true; setTimeout(showDisclaimer, 300); }
  render();
 },
 openSettings() { closeAll(); openDrawer(); },
 askClose() { askClose(); },
};
window.app = app;

function S() { return app.st.settings; }
function item(k) { return app.st.items[k]; }
function groupOf(gid) { return app.st.groups.find(g => g.id === gid); }
function curGroup() { return groupOf(app.st.cur) || app.st.groups[0]; }
function codeLabel(it) { return it.kind === 'fut' ? '期貨' : it.kind === 'index' ? '指數' : it.kind === 'usidx' ? '美股指數' : it.key; }
function ownItem(it) { return ['stock', 'us', 'usidx'].includes(it.kind); }
function decOf(it, p) {
 if (it.kind === 'fut') return 0;
 if (['index', 'us', 'usidx'].includes(it.kind) || it.etf || p == null) return 2;
 return p < 50 - 1e-9 ? 2 : p < 500 - 1e-9 ? 1 : 0;
}
function fmtP(it, p) {
 if (p == null) return '—';
 const d = decOf(it, p);
 return p.toLocaleString('en-US', {minimumFractionDigits: d, maximumFractionDigits: d});
}
function textPreset(id) { return app.st.text_presets.find(p => p[0] === id); }
function textLayers(base, bg) { return [base.toUpperCase(), hexMix(base, bg, .30).toUpperCase(), hexMix(base, bg, .55).toUpperCase()]; }
function textColors(mode, theme) {
 const s = S(); mode = mode || s.text_mode; theme = theme || s.theme_now;
 if (mode === 'custom') { const sl = s.tx_slots[theme][s.tx_slot[theme]]; return sl.split ? sl.c : textLayers(sl.base, bgOfTheme(theme)); }
 return (textPreset(mode) || app.st.text_presets[0])[2][theme];
}
function bgOfTheme(t) {
 const s = S(), pick = s.bg_pick[t];
 if (pick === 'custom') return s.bg_slots[t][s.bg_slot[t]].c;
 const p = app.st.bg_presets[t].find(x => x[0] === pick); return p ? p[2] : app.st.window_bg[t];
}
function udSlot() { return S().ud_slots[S().ud_slot]; }
function hexMix(a, b, t) {
 const p = h => [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16));
 const x = p(a), y = p(b);
 return '#' + x.map((c, i) => Math.round(c + (y[i] - c) * t).toString(16).padStart(2, '0')).join('');
}
function bgPresets() { return app.st.bg_presets[S().theme_now]; }
function lum(h) {
 const c = [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16) / 255).map(v => v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4));
 return .2126 * c[0] + .7152 * c[1] + .0722 * c[2];
}
function contrast(a, b) { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
function call(name, ...args) { return api[name](...args).then(r => { app.pull(); return r; }); }

/* ═══════════ 外觀：主題、配色、版面 ═══════════ */
function applyLook() {
 const s = S(), b = document.body, r = b.style;
 b.classList.toggle('light', s.theme_now === 'light');
 b.classList.toggle('mono', s.color_mode === 'mono');
 b.classList.toggle('list', s.layout === 'list');
 b.classList.toggle('pc-updown', s.price_color === 'updown');
 b.classList.toggle('size-s', s.ui_size === 's'); b.classList.toggle('size-l', s.ui_size === 'l');
 b.classList.toggle('hdr-fold', s.header === 'fold'); b.classList.toggle('hdr-closed', s.header === 'fold' && !s.header_open);
 const tc = textColors();
 r.setProperty('--hi', tc[0]); r.setProperty('--mid', tc[1]); r.setProperty('--lo', tc[2]);
 // 底色：預設的就用原本調好的配色；換了底色就依底色自動算出卡片、線條、選單…
 const bg = app.st.bg_now, BGV = ['--bg', '--card', '--card-h', '--line', '--faint', '--sel', '--panel', '--menu', '--menu-line', '--refc'];
 if (bg.toUpperCase() === app.st.window_bg[s.theme_now].toUpperCase()) BGV.forEach(v => r.removeProperty(v));
 else {
  const dk = s.theme_now === 'dark', W = '#FFFFFF', K = '#000000';
  const v = dk ? {'--bg': bg, '--card': hexMix(bg, W, .045), '--card-h': hexMix(bg, W, .065), '--line': hexMix(bg, W, .10), '--faint': hexMix(bg, W, .20),
                  '--sel': hexMix(bg, W, .085), '--panel': hexMix(bg, W, .025), '--menu': hexMix(bg, W, .065), '--menu-line': hexMix(bg, W, .13), '--refc': hexMix(bg, W, .20)}
              : {'--bg': bg, '--card': hexMix(bg, W, .9), '--card-h': hexMix(bg, W, .75), '--line': hexMix(bg, K, .075), '--faint': hexMix(bg, K, .19),
                  '--sel': hexMix(bg, K, .04), '--panel': hexMix(bg, W, .9), '--menu': hexMix(bg, W, .9), '--menu-line': hexMix(bg, K, .075), '--refc': hexMix(bg, K, .19)};
  for (const k in v) r.setProperty(k, v[k]);
 }
 if (s.color_mode === 'mono') { r.removeProperty('--up'); r.removeProperty('--down'); r.removeProperty('--flat'); return; }
 let up, down, flat = 'var(--mid)';
 if (s.color_mode === 'custom') [up, down, flat] = udSlot().c;
 else if (presetOf(s.color_mode)) [up, down, flat] = presetOf(s.color_mode).slice(2);
 else [up, down] = UPDOWN[s.theme_now][s.color_mode];
 r.setProperty('--up', up); r.setProperty('--down', down); r.setProperty('--flat', flat);
}

function render() {
 if (!app.st) return;
 applyLook();
 renderTabs();
 if (app.detailKey && !item(app.detailKey)) closeDetail();
 if (app.detailKey) renderDetail(); else renderDash();
 renderStatus(true);
 if ($('#drawer').classList.contains('show')) syncDrawer();
 if (mgr.open) mgrRender();
}

/* ── 分頁 ── */
function renderTabs() {
 const html = app.st.groups.map(g => `<span class="tab${g.id === app.st.cur ? ' on' : ''}" data-gid="${g.id}">${esc(g.name)}</span>`).join('');
 const t = $('#tabs');
 if (t.dataset.h !== html) { t.innerHTML = html; t.dataset.h = html; const on = $('.tab.on', t); if (on) on.scrollIntoView({block: 'nearest', inline: 'nearest'}); }
}
$('#tabs').addEventListener('click', e => {
 const t = e.target.closest('.tab'); if (!t) return;
 const gid = +t.dataset.gid;
 if (app.detailKey) closeDetail();
 app.st.cur = gid; render(); $('#dash').scrollTop = 0;
 call('set_group', gid);
});
$('#tabs').addEventListener('wheel', e => { e.currentTarget.scrollLeft += (e.deltaY || e.deltaX); e.preventDefault(); }, {passive: false});

/* ── 狀態：時鐘＋小圓點 ── */
function twNow() { return new Date(Date.now() + 8 * 3600e3); }
function renderStatus(fromData) {
 const t = twNow().toISOString().slice(11, 19);
 $('#clock').textContent = t;
 if (!app.st) return;
 const s = app.st.status, dot = $('#dot'), tag = $('#stag');
 const age = s.last_ok ? Date.now() / 1000 - s.last_ok : Infinity;
 let cls = '', title = '', tagText = '';
 if (s.errors.length) { cls = 'err'; title = s.errors.join('；'); }
 else if (!s.last_ok) { cls = 'hollow'; title = '連線中…'; }
 else if (s.trading && age > s.refresh * 2 + 8) { cls = 'hollow'; title = `已經 ${Math.round(age)} 秒沒有新資料`; }
 else if (!s.trading) { cls = 'idle'; tagText = '休市'; title = '目前休市'; }
 else title = '資料正常';
 if (s.last_ok) title += `\n最後更新 ${new Date(s.last_ok * 1000 + 8 * 3600e3).toISOString().slice(11, 19)}`;
 const flash = fromData && s.last_ok && s.last_ok !== app.lastOk;
 if (fromData) app.lastOk = s.last_ok;
 dot.className = 'dot' + (cls ? ' ' + cls : '');
 if (flash && !cls) { void dot.offsetWidth; dot.classList.add('flash'); }
 $('#status').title = title;
 tag.hidden = !tagText; tag.textContent = tagText;
}
setInterval(() => renderStatus(false), 1000);

/* ═══════════ 走勢線（卡片小圖與放大圖共用）═══════════ */
function seriesPts(bars, X, Y) {
 // 沒有成交的分鐘沿用上一筆價格，畫成水平線再接到下一筆，線不會斷開
 const pts = []; let prev = null;
 for (const [i, p] of bars) {
  if (prev && i - prev[0] > 1) pts.push([X(i - 1), Y(prev[1])]);
  pts.push([X(i), Y(p)]); prev = [i, p];
 }
 return pts;
}
function lineSVG(it, bars, box, o) {
 // box = {x0, x1, y0, y1}；回傳 SVG 片段（基準虛線、填色、線、終點圓點）
 const len = it.axis.len, [lo, hi] = it.yr;
 const X = i => box.x0 + (box.x1 - box.x0) * i / len;
 const Y = p => box.y0 + (hi - p) / (hi - lo) * (box.y1 - box.y0);
 const pts = seriesPts(bars, X, Y);
 const d = 'M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L');
 const yr = it.ref ? Y(it.ref) : null;
 const base = yr != null ? yr : box.y1;
 const L = pts[pts.length - 1], F = pts[0];
 const area = `${d}L${L[0].toFixed(1)} ${base.toFixed(1)}L${F[0].toFixed(1)} ${base.toFixed(1)}Z`;
 const mono = S().color_mode === 'mono' || S().line_color === 'text', id = 'k' + (++uid);   // 線條跟文字配色時，整條線一個顏色
 let out = '';
 if (yr != null) out += `<line x1="${box.x0}" x2="${o.refTo || box.x1}" y1="${yr.toFixed(1)}" y2="${yr.toFixed(1)}" style="stroke:var(--refc)" stroke-dasharray="2 4"/>`;
 const ln = c => `<path d="${area}" style="fill:${c};fill-opacity:${o.fill}"/><path d="${d}" fill="none" style="stroke:${c}" stroke-width="${o.sw}" stroke-linejoin="round" stroke-linecap="round"/>`;
 if (mono || yr == null) out += ln('var(--spark)');
 else {
  const yc = Math.max(-20, Math.min(o.h + 20, yr));
  out += `<defs><clipPath id="${id}u"><rect x="-5" y="-20" width="${o.w + 10}" height="${yc + 20}"/></clipPath>` +
         `<clipPath id="${id}d"><rect x="-5" y="${yc}" width="${o.w + 10}" height="${Math.max(0, o.h + 20 - yc)}"/></clipPath></defs>` +
         `<g clip-path="url(#${id}u)">${ln('var(--up)')}</g><g clip-path="url(#${id}d)">${ln('var(--down)')}</g>`;
 }
 if (o.dot) {
  const lp = bars[bars.length - 1][1];
  const c = mono ? 'var(--spark)' : !it.ref || lp === it.ref ? 'var(--mid)' : lp > it.ref ? 'var(--up)' : 'var(--down)';
  out += `<circle cx="${L[0].toFixed(1)}" cy="${L[1].toFixed(1)}" r="${o.dot}" style="fill:${c}"/>`;
 }
 return {svg: out, X, Y, yref: yr, pts};
}
function sparkSVG(it, w, h) {
 const bars = app.bars[it.key];
 if (!bars || !bars.length || !it.yr) return `<svg width="${w}" height="${h}"><line x1="0" x2="${w}" y1="${h - 1}" y2="${h - 1}" style="stroke:var(--line)"/></svg>`;
 const list = S().layout === 'list';
 const r = lineSVG(it, bars, {x0: 0, x1: w - (list ? 3 : 4), y0: 4, y1: h - (list ? 4 : 2)}, {w, h, fill: .12, sw: 1.3, dot: 2.3});
 return `<svg width="${w}" height="${h}">${r.svg}</svg>`;
}

/* ═══════════ 儀表板 ═══════════ */
const cardEls = {};
function makeCard(k) {
 const el = document.createElement('div');
 el.className = 'card'; el.dataset.key = k;
 el.innerHTML = '<div class="c-head"><span class="c-name"></span><span class="c-sub"></span></div>' +
  '<div class="c-body"><div class="c-price num"></div><div class="c-chg num"></div><div class="c-ext num"></div></div><div class="c-sp"></div>' +
  '<button class="more" title="更多">⋯</button>';
 $('.more', el).addEventListener('click', e => { e.stopPropagation(); menuAt(e.currentTarget, cardMenu(k)); });
 return el;
}
function chgHTML(it) {
 if (!it.has_data) return '<span class="muted">載入中…</span>';
 if (it.last == null) return '<span class="muted">尚未成交</span>';
 if (!it.num) return '';
 return `<span>${it.arrow ? `<span class="ar">${it.arrow}</span>` : ''}${it.num}</span><span>${it.pct}</span>`;
}
function extHTML(it) {
 // 美股盤前盤後：「盤前 348.40 ▼2.55 −0.73%」，漲跌部分照漲跌配色
 const e = it.ext; if (!e) return '';
 return `<span class="el">${esc(e.label)}</span><span class="ep">${esc(e.price)}</span>` +
  `<span class="d${e.dir}">${e.arrow ? e.arrow + ' ' : ''}${esc(e.num)}　${esc(e.pct)}</span>`;
}
function limHTML(it) { return it.limit ? `<span class="lim ${it.limit > 0 ? 'up' : 'dn'}">${it.limit > 0 ? '漲停' : '跌停'}</span>` : ''; }
function setHTML(el, html) { if (el._h !== html) { el.innerHTML = html; el._h = html; } }
function updateCard(el, it) {
 const nm = $('.c-name', el);
 if (nm.textContent !== it.title) { nm.textContent = it.title; el.title = it.title; }
 setHTML($('.c-sub', el), `<span class="st">${esc(it.sub)}</span>` + (it.closed ? '<span class="ctag">收</span>' : ''));
 setHTML($('.c-price', el), `<span>${esc(it.price)}</span>${limHTML(it)}`);
 $('.c-price', el).className = 'c-price num pd' + (it.has_data && it.last != null ? it.dir : 0);
 const ch = $('.c-chg', el);
 ch.className = 'c-chg num d' + it.dir;
 setHTML(ch, chgHTML(it));
 setHTML($('.c-ext', el), extHTML(it));
 drawSpark(el, it);
}
function drawSpark(el, it) {
 const sp = $('.c-sp', el), w = sp.clientWidth, h = sp.clientHeight;
 if (w < 10) return;
 const sig = [it.bars_v, it.yr && it.yr.join(), it.ref, w, h, S().color_mode, S().line_color, S().text_mode, S().theme_now, S().layout].join('|');
 if (sp._sig === sig) return;
 sp._sig = sig; sp.innerHTML = sparkSVG(it, w, h);
}
function renderDash() {
 if (app.dragging) return;
 const keys = curGroup().items, grid = $('#grid');
 for (const k in cardEls) if (!item(k)) { cardEls[k].remove(); delete cardEls[k]; }
 const cards = keys.map(k => cardEls[k] || (cardEls[k] = makeCard(k)));
 const want = cards.concat([addCard]);
 const kids = grid.children;
 if (kids.length !== want.length || want.some((el, i) => kids[i] !== el)) grid.replaceChildren(...want);
 cards.forEach((el, i) => updateCard(el, item(keys[i])));
 requestAnimationFrame(fitNumbers);
}
const addCard = document.createElement('div');
addCard.className = 'addcard'; addCard.innerHTML = '<b>＋</b>新增個股';
addCard.addEventListener('click', () => askAdd());
new ResizeObserver(() => { if (app.st && !app.detailKey) for (const el of $('#grid').children) { const it = item(el.dataset.key); if (it) drawSpark(el, it); } }).observe($('#grid'));

/* ── 拖曳排序（卡片、排序與顯示的清單共用）── */
function dragSort(container, selector, opt) {
 // 指標鎖定在不會移動的容器上：卡片在 DOM 裡換位置時，事件才不會斷掉
 container.addEventListener('pointerdown', e => {
  if (e.button !== 0) return;
  const el = e.target.closest(selector);
  if (!el || !container.contains(el) || (opt.skip && e.target.closest(opt.skip)) || el.classList.contains('fixed')) return;
  const scroller = opt.scroller ? opt.scroller() : container;
  const st = {x: e.clientX, y: e.clientY, sx: scroller.scrollTop, drag: false, done: false};
  try { container.setPointerCapture(e.pointerId); } catch (_) {}
  const move = ev => {
   if (ev.pointerId !== e.pointerId) return;
   const dx = ev.clientX - st.x, dy = ev.clientY - st.y;
   if (!st.drag) {
    if (Math.hypot(dx, dy) < 6) return;
    st.drag = true; el.classList.add('dragging'); app.dragging = true; closeMenus();
   }
   const r = scroller.getBoundingClientRect();
   if (ev.clientY > r.bottom - 36) scroller.scrollTop += 14; else if (ev.clientY < r.top + 36) scroller.scrollTop -= 14;
   const under = document.elementFromPoint(ev.clientX, ev.clientY);
   const tgt = under && under.closest(selector);
   if (tgt && tgt !== el && tgt.parentNode === el.parentNode && !tgt.classList.contains('fixed')) {
    const ox = el.offsetLeft, oy = el.offsetTop;
    const sib = Array.from(el.parentNode.children);
    if (sib.indexOf(tgt) > sib.indexOf(el)) tgt.after(el); else tgt.before(el);
    st.x += el.offsetLeft - ox; st.y += el.offsetTop - oy;
   }
   el.style.transform = `translate(${ev.clientX - st.x}px,${ev.clientY - st.y + scroller.scrollTop - st.sx}px)`;
  };
  const up = ev => {
   if (ev.pointerId !== undefined && ev.pointerId !== e.pointerId) return;
   if (st.done) return;
   st.done = true;
   for (const [n, f] of [['pointermove', move], ['pointerup', up], ['pointercancel', up], ['lostpointercapture', up]]) container.removeEventListener(n, f);
   try { container.releasePointerCapture(e.pointerId); } catch (_) {}
   if (st.drag) {
    el.classList.remove('dragging'); el.style.transform = '';
    app.dragging = false;
    opt.onDone(Array.from(el.parentNode.children).filter(c => c.matches(selector) && !c.classList.contains('fixed')).map(c => c.dataset.key));
   } else if (ev.type === 'pointerup' && opt.onClick) opt.onClick(el, ev);
  };
  for (const [n, f] of [['pointermove', move], ['pointerup', up], ['pointercancel', up], ['lostpointercapture', up]]) container.addEventListener(n, f);
 });
}
dragSort($('#grid'), '.card', {
 scroller: () => $('#dash'), skip: '.more',
 onClick: el => openDetail(el.dataset.key),
 onDone: keys => { const g = curGroup(); g.items = keys; call('reorder', g.id, keys); },
});

/* ═══════════ 放大走勢 ═══════════ */
function openDetail(k) {
 closeMenus();
 app.detailKey = k;
 $('#dash').hidden = true; $('header').hidden = true; $('#detail').hidden = false; document.body.classList.add('indetail');
 $('#dchart')._sig = null; renderDetail();
}
function closeDetail() {
 app.detailKey = null; hover.x = null;
 $('#detail').hidden = true; $('#dash').hidden = false; $('header').hidden = false; document.body.classList.remove('indetail');
 renderDash();
}
$('#back').addEventListener('click', closeDetail);
$('#rangeSeg').addEventListener('click', e => {
 const v = e.target.dataset.v; if (!v) return;
 S().chart_range = v; renderDetail(); call('set_settings', {chart_range: v});
});
function renderDetail() {
 const it = item(app.detailKey); if (!it) return;
 setHTML($('#back'), '‹ ' + esc(curGroup().name));
 $$('#rangeSeg span').forEach(s => s.classList.toggle('on', s.dataset.v === S().chart_range));
 const sub = [it.sub, it.closed ? '收盤' : '', it.time ? `最後成交 ${it.time}` : ''].filter(Boolean).join(' · ');
 setHTML($('#dName'), `${esc(it.title)}<small>${esc(sub)}</small>`);
 setHTML($('#dPrice'), `<span>${esc(it.price)}</span>${limHTML(it)}`);
 $('#dPrice').className = 'd-price num pd' + (it.has_data && it.last != null ? it.dir : 0);
 const ch = $('#dChg'); ch.className = 'd-chg num d' + it.dir;
 setHTML(ch, chgHTML(it) + (it.ref_txt ? `<span class="basis">${esc(it.ref_txt)}</span>` : ''));
 setHTML($('#dExt'), extHTML(it) + (it.ext && it.ext.time ? `<span>${esc(it.ext.time)}</span>` : ''));
 let st = [['開', it.open], ['高', it.high], ['低', it.low]].map(([a, b]) => `<div>${a}<b>${esc(b)}</b></div>`).join('');
 if (it.vol) st += `<div>量<b>${esc(it.vol)}</b></div>`;
 setHTML($('#dStats'), st);
 drawDetail();
}
const hover = {x: null};
function fmtVol(v, unit) {
 if (unit === '股') return v >= 1e8 ? `${(v / 1e8).toFixed(2)} 億股` : v >= 1e4 ? `${(v / 1e4).toFixed(1)} 萬股` : `${Math.round(v).toLocaleString('en-US')} 股`;
 const n = unit === '億' && v < 100 ? v.toFixed(1) : Math.round(v).toLocaleString('en-US');
 return `${n} ${unit}`;
}
function drawDetail() {
 const box = $('#dchart'), it = item(app.detailKey);
 if (!it) return;
 const W = box.clientWidth, H = box.clientHeight;
 if (W < 80 || H < 60) return;
 const bars = app.bars[it.key], vols = app.vols[it.key];
 const sig = [it.key, it.bars_v, it.yr && it.yr.join(), it.ref, W, H, S().color_mode, S().line_color, S().text_mode, S().theme_now, S().show_volume].join('|');
 if (box._sig !== sig) {
  box._sig = sig;
  const showVol = S().show_volume && vols && vols.length && H > 200;
  const x0 = 1, x1 = W - 66, y0 = 8, yb = H - 22, ax = it.axis;
  const vh = showVol ? Math.max(36, Math.round((yb - y0) * 0.2)) : 0;     // 量柱區高度：約圖表的五分之一
  const y1 = showVol ? yb - vh - 12 : yb, vt = yb - vh;
  let g = '';
  for (const [m, lab] of ax.labels) {
   const x = x0 + (x1 - x0) * m / ax.len;
   if (m > 0 && m < ax.len) g += `<line x1="${x.toFixed(1)}" x2="${x.toFixed(1)}" y1="${y0}" y2="${yb}" style="stroke:var(--line)"/>`;
   if (m > 0 && m < ax.len && x1 - x < 56) continue;
   const anc = m === 0 ? 'start' : m === ax.len ? 'end' : 'middle';
   g += `<text x="${x.toFixed(1)}" y="${yb + 17}" font-size="11" text-anchor="${anc}" style="fill:var(--lo)">${lab}</text>`;
  }
  g += `<line x1="${x0}" x2="${x1}" y1="${yb}" y2="${yb}" style="stroke:var(--line)"/>`;
  box.geom = null;
  if (bars && bars.length && it.yr) {
   const r = lineSVG(it, bars, {x0, x1, y0, y1}, {w: W, h: y1 + 20, fill: .1, sw: 1.6, dot: 3});
   g += r.svg;
   const vals = bars.map(b => b[1]), last = vals[vals.length - 1], mx = Math.max(...vals), mn = Math.min(...vals);
   const lc = S().color_mode === 'mono' ? 'var(--hi)' : `var(--${it.dir > 0 ? 'up' : it.dir < 0 ? 'down' : 'mid'})`;
   const labels = [[r.Y(last), last, lc]];
   if (it.ref) labels.push([r.Y(it.ref), it.ref, 'var(--lo)']);
   labels.push([r.Y(mx), mx, 'var(--lo)'], [r.Y(mn), mn, 'var(--lo)']);
   const placed = [];
   for (const [y, v, c] of labels) {
    if (y < y0 - 4 || y > y1 + 4 || placed.some(p => Math.abs(p - y) < 14)) continue;
    g += `<text x="${x1 + 8}" y="${(y + 4).toFixed(1)}" font-size="11" style="fill:${c}" class="num">${fmtP(it, v)}</text>`;
    placed.push(y);
   }
   let vmap = null, vbar = null;
   if (showVol) {
    // 量柱：文字配色的「輔助」色；右邊標出當天最大的一根
    vmap = new Map(vols);
    const vmax = Math.max(...vols.map(v => v[1]), 1), step = (x1 - x0) / ax.len, bw = Math.max(1, step * .62);
    vbar = {vt, yb, vmax, bw};
    g += '<g style="fill:var(--lo)" fill-opacity=".75">' + vols.map(([i, v]) => {
     const hgt = Math.max(1, v / vmax * (vh - 4));
     return `<rect x="${(r.X(i) - bw / 2).toFixed(1)}" y="${(yb - hgt).toFixed(1)}" width="${bw.toFixed(1)}" height="${hgt.toFixed(1)}"/>`;
    }).join('') + '</g>';
    g += `<text x="${x1 + 8}" y="${vt + 9}" font-size="11" style="fill:var(--lo)" class="num">${fmtVol(vmax, it.vol_unit)}</text>`;
   }
   box.geom = {x0, x1, y0, y1, yb, X: r.X, Y: r.Y, bars, vmap, vbar};
  }
  box.innerHTML = `<svg width="${W}" height="${H}" style="font-family:Segoe UI,DejaVu Sans,sans-serif">${g}<g id="hov"></g></svg>` +
   (box.geom ? '<div class="tip num" id="tip" hidden></div>' : '<div class="loading">載入走勢中…</div>');
 }
 drawHover();
}
function drawHover() {
 const box = $('#dchart'), gm = box.geom, hv = $('#hov'), tip = $('#tip'), it = item(app.detailKey);
 if (!hv) return;
 hv.innerHTML = ''; if (tip) tip.hidden = true;
 if (hover.x == null || !gm || !it) return;
 const {x0, x1, y0, yb, X, Y, bars, vmap, vbar} = gm;
 if (hover.x < x0 || hover.x > x1) return;
 const idx = Math.round((hover.x - x0) / (x1 - x0) * it.axis.len);
 if (idx < bars[0][0] || idx > bars[bars.length - 1][0]) return;     // 開盤前、或還沒走到的時間不顯示
 let p = null;
 for (const [i, v] of bars) { if (i <= idx) p = v; else break; }      // 該分鐘沒成交就沿用上一筆
 const x = X(idx), y = Y(p);
 let h = `<line x1="${x}" x2="${x}" y1="${y0}" y2="${yb}" style="stroke:var(--faint)"/>` +
  `<circle cx="${x}" cy="${y}" r="4.5" style="fill:var(--bg);stroke:var(--hi)" stroke-width="1.5"/>`;
 let vtxt = '';
 if (vmap) {
  const v = vmap.get(idx) || 0;
  if (v) { const hgt = Math.max(1, v / vbar.vmax * (vbar.yb - vbar.vt - 4));
   h += `<rect x="${(x - vbar.bw / 2).toFixed(1)}" y="${(yb - hgt).toFixed(1)}" width="${vbar.bw.toFixed(1)}" height="${hgt.toFixed(1)}" style="fill:var(--mid)"/>`; }
  vtxt = `<span class="tv">${it.vol_unit === '億' ? '額' : '量'} ${fmtVol(v, it.vol_unit)}</span>`;
 }
 hv.innerHTML = h;
 const m = it.axis.start + idx, tm = `${String(Math.floor(m / 60) % 24).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
 tip.innerHTML = `<span>${tm}</span>${fmtP(it, p)}${vtxt}`; tip.hidden = false;
 const left = x < (x0 + x1) / 2;
 tip.style.left = left ? (x + 12) + 'px' : ''; tip.style.right = left ? '' : (box.clientWidth - x + 12) + 'px';
}
$('#dchart').addEventListener('mousemove', e => { const r = e.currentTarget.getBoundingClientRect(); hover.x = e.clientX - r.left; drawHover(); });
$('#dchart').addEventListener('mouseleave', () => { hover.x = null; drawHover(); });
new ResizeObserver(() => { if (app.detailKey) drawDetail(); }).observe($('#dchart'));

/* ═══════════ 右下角提示 ═══════════ */
let toastTimer = null;
function toast(msg, kind, action) {
 // action = {label, on}：提示後面多一個按鈕（例如「復原」）
 const t = $('#toast');
 t.textContent = msg; t.className = (kind === 'err' ? 'err ' : '') + 'show' + (action ? ' act' : '');
 if (action) {
  const b = document.createElement('button'); b.textContent = action.label;
  b.addEventListener('click', () => { t.classList.remove('show'); action.on(); });
  t.appendChild(b);
 }
 clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('show'), action ? 6000 : kind === 'err' ? 5000 : 3200);
}

/* ═══════════ 右鍵選單 ═══════════ */
function menuHTML(items) {
 return items.map((m, i) => m === '-' ? '<div class="msep"></div>'
  : m.label ? `<div class="mlbl">${esc(m.label)}</div>`
  : `<div class="mi${m.danger ? ' danger' : ''}" data-i="${i}"><span>${m.check !== undefined ? `<span class="ck">${m.check ? '✓' : ''}</span>` : ''}${esc(m.text)}</span>${m.sub ? '<small>›</small>' : m.hint ? `<small>${esc(m.hint)}</small>` : ''}</div>`).join('');
}
function placeMenu(el, x, y, alt) {
 el.hidden = false; el.style.left = '0px'; el.style.top = '0px';
 const w = el.offsetWidth, h = el.offsetHeight, W = innerWidth, H = innerHeight;
 if (x + w > W - 6) x = alt != null ? alt - w : W - w - 6;
 if (y + h > H - 6) y = Math.max(6, H - h - 6);
 el.style.left = Math.max(6, x) + 'px'; el.style.top = y + 'px';
}
function openMenu(x, y, items) {
 closeMenus();
 const m = $('#menu');
 m.innerHTML = menuHTML(items); m._items = items;
 placeMenu(m, x, y);
}
function openSub(row, items) {
 const sm = $('#submenu'), r = row.getBoundingClientRect();
 sm.innerHTML = menuHTML(items); sm._items = items;
 $$('#menu .mi').forEach(x => x.classList.toggle('hv', x === row));
 placeMenu(sm, r.right + 4, r.top - 6, r.left - 4);
}
function menuAt(btn, items) { const r = btn.getBoundingClientRect(); openMenu(r.left, r.bottom + 4, items); }
function closeMenus() { $('#menu').hidden = true; $('#submenu').hidden = true; }
$('#menu').addEventListener('mouseover', e => {
 const row = e.target.closest('.mi'); if (!row) return;
 const m = $('#menu')._items[+row.dataset.i];
 if (m.sub) openSub(row, m.sub()); else { $('#submenu').hidden = true; $$('#menu .mi').forEach(x => x.classList.remove('hv')); }
});
for (const id of ['#menu', '#submenu']) {
 $(id).addEventListener('click', e => {
  const row = e.target.closest('.mi'); if (!row) return;
  const m = $(id)._items[+row.dataset.i];
  if (m.sub) { openSub(row, m.sub()); return; }
  if (!m.keep) closeMenus();
  if (m.on) m.on(row);
 });
}
function cardMenu(k) {
 const it = item(k), g = curGroup();
 const list = [{label: it.code ? `${it.title}  ${it.code}` : it.title}, {text: '放大走勢', on: () => openDetail(k)}, '-',
  {text: '加入群組', sub: () => groupSub(k)}];
 if (g.id !== ALL) list.push({text: `從「${g.name}」移出`, on: () => call('remove_from_group', k, g.id)});
 else if (ownItem(it)) list.push({text: '刪除這檔…', danger: true, on: () => askDelete(k)});
 return list.concat(['-'], commonMenu());
}
function groupSub(k) {
 const gs = app.st.groups.filter(g => g.id !== ALL);
 const sub = gs.map(g => ({text: g.name, check: g.items.includes(k), keep: true,
  on: row => { const on = !g.items.includes(k); if (on) g.items.push(k); else g.items.splice(g.items.indexOf(k), 1);
   $('.ck', row).textContent = on ? '✓' : ''; call('toggle_member', k, g.id); }}));
 if (sub.length) sub.push('-');
 sub.push({text: '＋ 新群組…', on: async () => { const r = await askNewGroup(); if (r) call('toggle_member', k, r.id); }});
 return sub;
}
function commonMenu() {
 return [{text: '新增個股…', on: askAdd}, {text: '排序與顯示…', on: () => mgrOpen()}, {text: '設定…', on: openDrawer}, '-',
  {text: '縮成迷你條', on: () => api.to_mini()}, {text: '結束程式', on: () => api.quit()}];
}
document.addEventListener('contextmenu', e => {
 if (e.target.closest('input,textarea')) return;
 e.preventDefault();
 if (!app.st || e.target.closest('.modal,.mgr,#drawer,.pop,.menu')) return;
 const card = e.target.closest('.card');
 if (card) openMenu(e.clientX, e.clientY, cardMenu(card.dataset.key));
 else if (e.target.closest('#detail')) openMenu(e.clientX, e.clientY, cardMenu(app.detailKey));
 else openMenu(e.clientX, e.clientY, commonMenu());
});
document.addEventListener('pointerdown', e => {
 if (!e.target.closest('.menu')) closeMenus();
 if (!e.target.closest('#help,#btnHelp')) closeHelp();
 if (!e.target.closest('#palette,.cchip')) closePalette();
}, true);

/* ═══════════ 對話框 ═══════════ */
function dialog(o) {
 // o: {title, text, input, placeholder, ok, cancel, danger, validate(async → 錯誤訊息或 null)}
 return new Promise(resolve => {
  const root = document.createElement('div');
  root.className = 'mwrap';
  root.innerHTML = `<div class="modal"><h3>${esc(o.title)}</h3>${o.text ? `<p>${o.text}</p>` : ''}` +
   (o.input !== undefined ? `<input class="in" value="${esc(o.input)}" placeholder="${esc(o.placeholder || '')}" spellcheck="false">` : '') +
   `<div class="msg"></div><div class="btns"><button class="btn" data-a="no">${esc(o.cancel || '取消')}</button>` +
   `<button class="btn ${o.danger ? 'danger' : 'main'}" data-a="ok">${esc(o.ok || '確定')}</button></div></div>`;
  $('#modalRoot').appendChild(root);
  const inp = $('.in', root);
  if (inp) { inp.focus(); inp.select(); } else $('[data-a=ok]', root).focus();
  const done = v => { root.remove(); document.removeEventListener('keydown', key, true); resolve(v); };
  const ok = async () => {
   const v = inp ? inp.value.trim() : true;
   if (inp && !v) { $('.msg', root).textContent = '請輸入內容'; return; }
   if (o.validate) { const err = await o.validate(v); if (err) { $('.msg', root).textContent = err; return; } }
   done(v);
  };
  const key = e => {
   if (e.key === 'Escape') { e.stopPropagation(); done(null); }
   else if (e.key === 'Enter') { e.stopPropagation(); e.preventDefault(); ok(); }
  };
  document.addEventListener('keydown', key, true);
  root.addEventListener('click', e => {
   if (e.target === root) done(null);
   const a = e.target.dataset.a; if (a === 'no') done(null); else if (a === 'ok') ok();
  });
 });
}
function askAdd(gid) {
 // 新增個股：輸入股號；在群組裡時，下面也列出清單裡還沒加進這個群組的，直接勾選
 closeMenus();
 const g = groupOf(gid === undefined ? app.st.cur : gid) || curGroup();
 const pick = g.id === ALL ? [] : groupOf(ALL).items.filter(k => !g.items.includes(k));
 const root = document.createElement('div');
 root.className = 'mwrap';
 root.innerHTML = `<div class="modal"><h3>${g.id === ALL ? '新增個股' : `加到「${esc(g.name)}」`}</h3>
  <p>輸入台股股號或美股代號${g.id === ALL ? '，加到清單裡' : ''}</p>
  <input class="in" placeholder="例如 2330、0050、AAPL、NVDA" spellcheck="false">
  <div class="lab">美股指數</div><div class="chips">${[['^DJI', '道瓊'], ['^IXIC', '那斯達克'], ['^GSPC', 'S&P 500'], ['^SOX', '費半']].map(([c, n]) =>
   `<span class="chip${item(c) && g.items.includes(c) ? ' dis' : ''}" data-code="${c}">${esc(n)}</span>`).join('')}</div>
  ${pick.length ? `<div class="lab">或從清單勾選</div><div class="picklist">${pick.map(k => { const it = item(k);
    return `<label class="pk"><span class="ckb" data-k="${esc(k)}"></span>${esc(it.title)}<small>${esc(codeLabel(it))}</small></label>`; }).join('')}</div>` : ''}
  <div class="msg"></div><div class="btns"><button class="btn" data-a="no">取消</button><button class="btn main" data-a="ok">加入</button></div></div>`;
 $('#modalRoot').appendChild(root);
 const inp = $('.in', root); inp.focus();
 const done = () => { root.remove(); document.removeEventListener('keydown', key, true); };
 const ok = async () => {
  const code = inp.value.trim(), keys = $$('.ckb.on', root).map(c => c.dataset.k);
  if (!code && !keys.length) { $('.msg', root).textContent = '請輸入股號，或勾選要加入的標的'; return; }
  done();
  for (const k of keys) await api.toggle_member(k, g.id);
  if (code) await api.add_code(code, g.id); else if (keys.length) toast(`已加入「${g.name}」`);
  app.pull();
 };
 const key = e => {
  if (e.key === 'Escape') { e.stopPropagation(); done(); }
  else if (e.key === 'Enter') { e.stopPropagation(); e.preventDefault(); ok(); }
 };
 document.addEventListener('keydown', key, true);
 root.addEventListener('click', e => {
  if (e.target === root) return done();
  const pk = e.target.closest('.pk'); if (pk) { e.preventDefault(); $('.ckb', pk).classList.toggle('on'); return; }
  const chip = e.target.closest('.chip'); if (chip) { if (!chip.classList.contains('dis')) { done(); call('add_code', chip.dataset.code, g.id); } return; }
  const a = e.target.dataset.a; if (a === 'no') done(); else if (a === 'ok') ok();
 });
}
async function askDelete(k) {
 const it = item(k);
 const yes = await dialog({title: '刪除', text: `確定刪除「${esc(it.title)}」？<br>所有群組都會移除這一檔。`, ok: '刪除', danger: true});
 if (yes) { if (app.detailKey === k) closeDetail(); call('delete_item', k); }
}
async function askNewGroup() {
 let res = null;
 await dialog({title: '新增群組', input: '', placeholder: '群組名稱', ok: '新增',
  validate: async v => { const r = await api.new_group(v); if (!r.ok) return r.msg; res = r; return null; }});
 if (res) app.pull();
 return res;
}
async function askRename(gid) {
 const g = groupOf(gid); if (!g || gid === ALL) return;
 await dialog({title: '群組改名', input: g.name, ok: '改名',
  validate: async v => { const r = await api.rename_group(gid, v); return r.ok ? null : r.msg; }});
 app.pull();
}
async function askDeleteGroup(gid) {
 const g = groupOf(gid); if (!g || gid === ALL) return false;
 const yes = await dialog({title: '刪除群組', text: `確定刪除群組「${esc(g.name)}」？<br>裡面的股票仍會保留在「全部」。`, ok: '刪除', danger: true});
 if (yes) await call('delete_group', gid);
 return yes;
}

/* ═══════════ 免責聲明（第一次開啟時跳一次）═══════════ */
function showDisclaimer() {
 const a = app.st.app, root = document.createElement('div');
 root.className = 'mwrap';
 root.innerHTML = `<div class="modal"><div class="disc-hd">${ICON.logo(40)}<div><b>${esc(a.name)} ${esc(a.en)}</b><small>${esc(a.author)}</small></div></div>
  <p>${esc(a.disclaimer)}</p><p class="d2">${esc(a.disclaimer2)}</p><div class="btns"><button class="btn main" data-a="ok">我知道了</button></div></div>`;
 $('#modalRoot').appendChild(root);
 $('[data-a=ok]', root).focus();
 $('[data-a=ok]', root).addEventListener('click', () => { root.remove(); S().disclaimer_ok = true; call('set_settings', {disclaimer_ok: true}); });
}

/* ═══════════ 說明 ═══════════ */
function openHelp() {
 const h = $('#help'), a = app.st.app;
 h.innerHTML = `<h5>操作</h5>
  <div>‧ <b>點卡片</b>：放大走勢；Esc 或左上「‹」回來</div>
  <div>‧ <b>右鍵卡片</b>：加入群組、移出或刪除、新增個股</div>
  <div>‧ <b>拖曳卡片</b>：調整這個分頁的順序</div>
  <div>‧ <b>按視窗的 ✕ 或右上的迷你條按鈕</b>：縮成右下角的迷你條；雙擊迷你條或按它右上的「□」回到主視窗</div>
  <div>‧ <b>迷你條</b>：拖曳移動、拉邊框縮放、Ctrl＋滾輪調透明度、右鍵選單</div>
  <div>‧ <b>卡片右上「⋯」</b>：跟右鍵一樣的選單（滑鼠移到卡片上才出現）</div>
  <div>‧ <b>分頁右邊「＋」</b>：新增群組；旁邊的按鈕打開「排序與顯示」</div>
  <div>‧ <b>最後一格「＋ 新增個股」</b>：輸入台股股號或美股代號（AAPL），或從清單勾選；美股指數有快捷按鈕</div>
  <div>‧ <b>排序與顯示</b>：一次設定每檔在哪些群組、群組排序與改名</div>
  <div>‧ <b>Ctrl＋滾輪</b>：卡片、清單切換大小（小／標準／大）</div>
  <div>‧ <b>上方列設成可收合時</b>：點最上方中間的小箭頭展開或收起</div>
  <div>‧ <b>右上小圓點</b>：閃一下＝有新資料；空心＝太久沒更新；「!」＝出錯（滑鼠移上去看原因）</div>
  <h5>資料來源</h5>
  <div>台指期：期交所　加權指數、個股：證交所　個股走勢：Yahoo 股市　美股：Yahoo Finance</div>
  <div style="color:var(--lo)">皆為網站背後的非官方介面，偶爾會延遲或改版</div>
  <div class="ft">${ICON.logo(20)}<span>${esc(a.name)} ${esc(a.en)} v${esc(a.version)} · ${esc(a.author)}</span></div>`;
 const b = $('#btnHelp').getBoundingClientRect();
 h.hidden = false; h.style.top = (b.bottom + 8) + 'px'; h.style.left = Math.max(8, b.right - h.offsetWidth) + 'px';
 $('#btnHelp').classList.add('on');
}
function closeHelp() { $('#help').hidden = true; $('#btnHelp').classList.remove('on'); }
$('#btnHelp').innerHTML = ICON.help; $('#btnGear').innerHTML = ICON.gear; $('#btnSort').innerHTML = ICON.sort; $('#btnMini').innerHTML = ICON.mini;
$('#btnAddGroup').addEventListener('click', async () => { const r = await askNewGroup(); if (r) { app.st.cur = r.id; call('set_group', r.id); } });
$('#btnSort').addEventListener('click', () => mgrOpen());
$('#btnMini').addEventListener('click', () => api.to_mini());
$('#dMore').addEventListener('click', e => menuAt(e.currentTarget, cardMenu(app.detailKey)));
$('#btnHelp').addEventListener('click', () => { if ($('#help').hidden && app.st) openHelp(); else closeHelp(); });
$('#btnGear').addEventListener('click', () => openDrawer());

/* ═══════════ 設定抽屜 ═══════════ */
const TEXT_SW = ['neutral', 'low', 'warm', 'cool', 'lilac', 'custom'];
const SWATCHES = [
 {id: 'mono', name: '單色'}, {id: 'color', name: '經典紅綠'}, {id: 'intl', name: '國際色'},
 {id: 'joy', name: '紅的喜氣'}, {id: 'purple', name: '粉紫'}, {id: 'coral', name: '珊瑚薄荷'}, {id: 'orange', name: '橘藍'},
 {id: 'blue', name: '藍色系'},
 {id: 'custom', name: '自訂'},
];
function presetOf(id) { return app.st.presets.find(p => p[0] === id); }
function currentSwatch() { return S().color_mode; }
function currentUpDown() {
 // 目前畫面上的漲、跌、平盤顏色（按「自訂」時從這組開始改）
 const s = S(), p = presetOf(s.color_mode);
 if (s.color_mode === 'custom') return udSlot().c.slice();
 if (p) return p.slice(2);
 const [u, d] = UPDOWN[s.theme_now][s.color_mode === 'mono' ? 'color' : s.color_mode];   // 從單色按自訂：先給經典紅綠
 return [u, d, textColors()[1]];
}
function swatchBg(sw) {
 const t = S().theme_now;
 if (sw.id === 'mono') { const c = textColors(); return `linear-gradient(135deg,${c[0]} 50%,${c[2]} 50%)`; }
 if (UPDOWN[t][sw.id]) { const [u, d] = UPDOWN[t][sw.id]; return `linear-gradient(135deg,${u} 50%,${d} 50%)`; }
 if (sw.id === 'custom') return 'conic-gradient(#C8A0EB,#FF9F43,#3CCFAE,#28AABE,#FF78AF,#C8A0EB)';
 const p = presetOf(sw.id); return `linear-gradient(135deg,${p[2]} 50%,${p[3]} 50%)`;
}
function buildDrawer() {
 const a = app.st.app;
 const seg = (key, opts) => `<div class="seg" data-set="${key}">${opts.map(([v, t]) => `<span data-v="${v}">${t}</span>`).join('')}</div>`;
 const tog = key => `<div class="tg" data-tg="${key}"></div>`;
 const acts = `<div class="sl-acts"><button class="sl-act" data-sa="rename" title="幫這一格改名">✎ 改名</button><button class="sl-act" data-sa="reset">恢復預設</button></div>`;
 $('#drawer').innerHTML = `<div class="dr-hd"><b>設定</b><button class="ib" id="drClose" title="關閉">✕</button></div><div class="dr-bd">
  <h4>外觀</h4>
  <div class="row">主題${seg('theme', [['dark', '深色'], ['light', '淺色'], ['system', '跟隨系統']])}</div>
  <div class="row">版面${seg('layout', [['cards', '卡片'], ['list', '清單']])}</div>
  <div class="row">大小<span style="display:flex;align-items:center;gap:10px"><span class="note">Ctrl＋滾輪</span>${seg('ui_size', [['s', '小'], ['m', '標準'], ['l', '大']])}</span></div>
  <div class="row">上方列${seg('header', [['fixed', '固定顯示'], ['fold', '可收合']])}</div>
  <h4>顏色</h4>
  <div class="row" style="align-items:flex-start;padding-top:6px">漲跌配色<div><div class="sws" id="sws">${SWATCHES.map(sw => `<span class="sw" data-sw="${sw.id}" title="${sw.name || sw.id}"><b></b></span>`).join('')}</div>
   <div class="swname" id="swname"></div><span class="base" id="swbase"></span></div></div>
  <div class="cust" id="udCust" data-area="ud"><div class="slots"></div><div class="cbody">${acts}
   <div class="row">顏色<div class="ccs">${['漲', '跌', '平盤'].map((n, i) => `<button class="cchip" data-area="ud" data-k="${i}">${n}<b></b></button>`).join('')}</div></div></div></div>
  <div class="row" id="pcRow">現價顏色${seg('price_color', [['text', '跟文字配色'], ['updown', '跟漲跌配色']])}</div>
  <div class="row" style="align-items:flex-start;padding-top:10px">文字配色<div><div class="sws" id="tsws">${TEXT_SW.map(id => `<span class="sw" data-tsw="${id}"><b></b></span>`).join('')}</div>
   <div class="swname" id="tswname"></div><span class="base" id="tswbase"></span></div></div>
  <div class="cust" id="txCust" data-area="tx"><div class="slots"></div><div class="cbody">${acts}
   <div class="row">顏色<div class="ccs" id="txChips"></div></div>
   <div class="row">三層分別調<div class="tg" id="txSplit"></div></div>
   <div class="row note" style="min-height:0;justify-content:flex-end"><span>自訂只改目前的<span id="tcTheme"></span>主題</span></div></div>
   <div class="row note" id="tcNote" style="min-height:0;justify-content:flex-end;color:var(--err)"></div></div>
  <div class="row" style="align-items:flex-start;padding-top:10px">底色<div><div class="sws" id="bsws"></div><div class="swname" id="bswname"></div><span class="base" id="bswbase"></span></div></div>
  <div class="cust" id="bgCust" data-area="bg"><div class="slots"></div><div class="cbody">${acts}
   <div class="row">顏色<div class="ccs"><button class="cchip" data-area="bg" data-k="0">底色<b></b></button></div></div></div>
   <div class="row note" id="bcNote" style="min-height:0;justify-content:flex-end;color:var(--err)"></div></div>
  <h4>走勢圖</h4>
  <div class="row">縱軸範圍${seg('chart_range', [['center', '昨收中心'], ['limit', '漲跌停'], ['auto', '自動']])}</div>
  <div class="row" id="lcRow">線條顏色${seg('line_color', [['updown', '跟漲跌配色'], ['text', '跟文字配色']])}</div>
  <div class="row">顯示成交量<span style="display:flex;align-items:center;gap:10px"><span class="note">放大走勢下方</span>${tog('show_volume')}</span></div>
  <h4>資料</h4>
  <div class="row">更新頻率${seg('refresh', [[5, '5 秒'], [10, '10 秒'], [30, '30 秒']])}</div>
  <div class="row">台指期夜盤漲跌${seg('basis', [['settle', '較日盤結算'], ['close', '較日盤收盤']])}</div>
  <h4>迷你條</h4>
  <div class="row">大小<div class="sl"><input type="range" min="60" max="300" step="1" data-rng="mini_scale"><span></span></div></div>
  <div class="row">透明度<div class="sl"><input type="range" min="30" max="100" step="1" data-rng="mini_alpha"><span></span></div></div>
  <div class="row">行距${seg('mini_spacing', [['tight', '緊密'], ['normal', '標準'], ['loose', '寬鬆']])}</div>
  <div class="row">顯示股票代號${tog('mini_code')}</div>
  <div class="row">保持最上層${tog('mini_top')}</div>
  <div class="row">位置<button class="btn" data-act="home">回到右下角</button></div>
  <h4>視窗</h4>
  <div class="row">主視窗最上層${tog('topmost')}</div>
  <h4>關閉方式</h4>
  <div class="row">主視窗 ✕${seg('close_main', [['mini', '縮成迷你條'], ['quit', '直接結束'], ['ask', '關閉前詢問']])}</div>
  <div class="row">迷你條 ✕${seg('close_mini', [['quit', '直接結束'], ['ask', '關閉前詢問']])}</div>
  <h4>其他</h4>
  <div class="btns" style="justify-content:flex-start;margin-top:6px">
   <button class="btn" data-act="refresh">立即更新</button><button class="btn" data-act="mgr">排序與顯示…</button>
   <button class="btn" data-act="taifex">期交所行情網頁</button><button class="btn" data-act="twse">證交所行情網頁</button>
   <button class="btn" data-act="quit">結束程式</button></div>
 </div>
 <div class="dr-ft">${ICON.logo(34)}<div><div class="t">${esc(a.name)} ${esc(a.en)}<small>v${esc(a.version)}</small></div><div class="m">${esc(a.author)}</div></div></div>
 <div class="dr-disc">${esc(a.disclaimer)}<div class="d2">${esc(a.disclaimer2)}</div></div>`;
 $('#drClose').addEventListener('click', closeDrawer);
 $$('#drawer .seg').forEach(sg => sg.addEventListener('click', e => {
  const v0 = e.target.dataset.v; if (v0 === undefined) return;
  const key = sg.dataset.set, v = key === 'refresh' ? +v0 : v0;
  if (key.startsWith('mini_') || key === 'theme') previewMini();
  S()[key] = v; if (key === 'theme' && v !== 'system') S().theme_now = v;
  render(); call('set_settings', {[key]: v});
 }));
 $$('#drawer .tg[data-tg]').forEach(t => t.addEventListener('click', () => {
  const key = t.dataset.tg, v = !S()[key]; S()[key] = v; syncDrawer(); call('set_settings', {[key]: v});
  if (key.startsWith('mini_')) previewMini();
 }));
 $('#sws').addEventListener('click', e => {
  const sw = e.target.closest('.sw'); if (!sw) return;
  previewMini(); setS({color_mode: sw.dataset.sw});
 });
 $('#tsws').addEventListener('click', e => {
  const sw = e.target.closest('.sw'); if (!sw) return;
  previewMini(); setS({text_mode: sw.dataset.tsw});
 });
 $('#bsws').addEventListener('click', e => {
  const sw = e.target.closest('.sw'); if (!sw) return;
  previewMini(); setS({bg_pick: Object.assign({}, S().bg_pick, {[S().theme_now]: sw.dataset.bsw})});
 });
 // ── 自訂三格：切換、改名、恢復預設 ──
 $$('#drawer .cust').forEach(box => box.addEventListener('click', async e => {
  const area = box.dataset.area, s = S(), t = s.theme_now;
  const sl = e.target.closest('.slot'), act = e.target.closest('.sl-act');
  if (act && act.dataset.sa === 'open') { custOpen[area] = !custOpen[area]; syncSlots(); return; }
  if (sl) {
   previewMini();
   const i = +sl.dataset.i;
   if (area === 'ud') setS({ud_slot: i, color_mode: 'custom'});
   else if (area === 'tx') setS({tx_slot: Object.assign({}, s.tx_slot, {[t]: i}), text_mode: 'custom'});
   else setS({bg_slot: Object.assign({}, s.bg_slot, {[t]: i}), bg_pick: Object.assign({}, s.bg_pick, {[t]: 'custom'})});
  } else if (act && act.dataset.sa === 'rename') {
   const cur = slotOf(area);
   const name = await dialog({title: '自訂色改名', input: cur.name, placeholder: `最多 ${SLOT_MAX} 個字`, ok: '改名',
    validate: v => v.length > SLOT_MAX ? `最多 ${SLOT_MAX} 個字` : null});
   if (name) editSlot(area, sl2 => { sl2.name = name; });
  } else if (act && act.dataset.sa === 'reset' && !act.classList.contains('dim')) {
   const key = area + '_slots', before = clone(s[key]);
   editSlot(area, (sl2, idx) => { Object.assign(sl2, clone(slotDefault(area, idx))); });
   toast(`已恢復「${slotOf(area).name}」的預設`, 'info', {label: '復原', on: () => setS({[key]: before})});
  }
 }));
 // ── 自訂色塊：先跳出色票 ──
 $('#drawer').addEventListener('click', e => {
  const chip = e.target.closest('.cchip'); if (!chip) return;
  const area = chip.dataset.area, k = chip.dataset.k, sl = slotOf(area);
  const cur = area === 'ud' ? sl.c[+k] : area === 'bg' ? sl.c : k === 'base' ? sl.base : sl.c[+k];
  const role = area === 'ud' ? 'ud' : area === 'bg' ? 'bg' : 'tx';
  openPalette(chip, role, cur, hex => {
   previewMini();
   editSlot(area, sl2 => {
    if (area === 'ud') sl2.c[+k] = hex;
    else if (area === 'bg') sl2.c = hex;
    else if (k === 'base') { sl2.base = hex; sl2.c = textLayers(hex, bgOf()); }
    else { sl2.c[+k] = hex; if (+k === 0) sl2.base = hex; }
   }, true);
  });
 });
 $('#txSplit').addEventListener('click', () => {
  previewMini();
  editSlot('tx', sl2 => {
   if (!sl2.split) sl2.c = textLayers(sl2.base, bgOf());     // 打開：從自動算出的三層開始調
   else sl2.base = sl2.c[0];
   sl2.split = !sl2.split;
  });
 });
 // ── 以目前的預設組為基礎微調：放進目前選中的那一格 ──
 const rebase = (area, name, put, mode) => {
  previewMini();
  const key = area + '_slots', before = clone(S()[key]), beforeMode = clone(mode.undo);
  editSlot(area, put); setS(mode.ch);
  toast(`已用${name}取代「${slotOf(area).name}」`, 'info', {label: '復原', on: () => setS(Object.assign({[key]: before}, beforeMode))});
 };
 $('#swbase').addEventListener('click', () => {
  const s = S(), name = s.color_mode === 'mono' ? '經典紅綠' : (SWATCHES.find(x => x.id === s.color_mode) || {}).name, c = currentUpDown().map(x => x.toUpperCase());
  rebase('ud', name, sl2 => { sl2.c = c; }, {ch: {color_mode: 'custom'}, undo: {color_mode: s.color_mode}});
 });
 $('#tswbase').addEventListener('click', () => {
  const s = S(), c = textColors().map(x => x.toUpperCase());
  rebase('tx', textPreset(s.text_mode)[1], sl2 => { sl2.split = true; sl2.c = c; sl2.base = c[0]; },
         {ch: {text_mode: 'custom'}, undo: {text_mode: s.text_mode}});
 });
 $('#bswbase').addEventListener('click', () => {
  const s = S(), t = s.theme_now, bp = bgPresets(), pk = s.bg_pick[t], c = app.st.bg_now.toUpperCase();
  rebase('bg', (bp.find(x => x[0] === pk) || bp[0])[1], sl2 => { sl2.c = c; },
         {ch: {bg_pick: Object.assign({}, s.bg_pick, {[t]: 'custom'})}, undo: {bg_pick: clone(s.bg_pick)}});
 });
 $$('#drawer [data-rng]').forEach(r => {
  let tmr = null;
  r.addEventListener('input', () => {
   previewMini();
   const key = r.dataset.rng, v = +r.value / 100; S()[key] = v; syncRange(r);
   clearTimeout(tmr); tmr = setTimeout(() => api.set_settings({[key]: v}), 60);
  });
 });
 $$('#drawer [data-act]').forEach(b => b.addEventListener('click', () => {
  const a = b.dataset.act;
  if (a === 'home') { previewMini(); call('set_settings', {mini_br: null}); }
  else if (a === 'refresh') call('refresh_now');
  else if (a === 'mgr') { closeDrawer(); mgrOpen(); }
  else if (a === 'quit') api.quit();
  else api.open_url(a);
 }));
}
function syncRange(r) {
 const key = r.dataset.rng, v = S()[key], min = +r.min, max = +r.max, pv = Math.round(v * 100);
 if (document.activeElement !== r) r.value = pv;
 r.style.setProperty('--p', ((+r.value - min) / (max - min) * 100) + '%');
 r.nextElementSibling.textContent = r.value + '%';
}
function syncDrawer() {
 if (!$('#drawer').innerHTML) return;
 const s = S();
 $$('#drawer .seg').forEach(sg => $$('span', sg).forEach(sp => sp.classList.toggle('on', String(s[sg.dataset.set]) === sp.dataset.v)));
 $$('#drawer .tg[data-tg]').forEach(t => t.classList.toggle('on', !!s[t.dataset.tg]));
 const cur = currentSwatch();
 $$('#sws .sw').forEach(sw => { sw.classList.toggle('on', sw.dataset.sw === cur); $('b', sw).style.background = swatchBg(SWATCHES.find(x => x.id === sw.dataset.sw)); });
 const csw = SWATCHES.find(x => x.id === cur);
 $('#swname').textContent = s.color_mode === 'custom' ? udSlot().name : csw ? (csw.name || csw.id) : '';
 $('#udCust').hidden = s.color_mode !== 'custom';
 $('#lcRow').style.opacity = s.color_mode === 'mono' ? .4 : 1;
 $('#pcRow').style.opacity = s.color_mode === 'mono' ? .4 : 1;
 $('#pcRow').title = s.color_mode === 'mono' ? '單色模式下兩種一樣' : '';
 $('#lcRow').title = s.color_mode === 'mono' ? '單色模式下兩種一樣' : '';
 $$('#drawer [data-rng]').forEach(syncRange);
 $$('#tsws .sw').forEach(sw => {
  const id = sw.dataset.tsw, c = textColors(id);
  sw.classList.toggle('on', id === s.text_mode);
  $('b', sw).style.background = `linear-gradient(135deg,${c[0]} 36%,${c[1]} 36% 64%,${c[2]} 64%)`;
  sw.title = id === 'custom' ? '自訂' : textPreset(id)[1];
 });
 $('#tswname').textContent = s.text_mode === 'custom' ? slotOf('tx').name : textPreset(s.text_mode)[1];
 $('#txCust').hidden = s.text_mode !== 'custom';
 $('#tcTheme').textContent = s.theme_now === 'light' ? '淺色' : '深色';
 const tc = textColors(), bg = app.st.bg_now, need = [4.5, 3, 1.8], names = ['主要', '次要', '輔助'];
 const bad = tc.map((c, i) => contrast(c, bg) < need[i] ? names[i] : null).filter(Boolean);
 $('#tcNote').textContent = bad.length ? `「${bad.join('、')}」在目前底色上不太好讀` : '';
 $('#tcNote').hidden = !bad.length;
 // 底色
 const bp = bgPresets(), pick = s.bg_pick[s.theme_now];
 const bhtml = bp.map(([id, nm]) => `<span class="sw bsw" data-bsw="${id}" title="${nm}"><b></b></span>`).join('') + '<span class="sw bsw" data-bsw="custom" title="自訂"><b></b></span>';
 setHTML($('#bsws'), bhtml);
 $$('#bsws .sw').forEach(sw => {
  const id = sw.dataset.bsw, p = bp.find(x => x[0] === id);
  sw.classList.toggle('on', id === pick);
  $('b', sw).style.background = p ? p[2] : `conic-gradient(${bp.map(x => x[2]).join(',')},${bp[0][2]})`;
 });
 $('#bswname').textContent = pick === 'custom' ? slotOf('bg').name : (bp.find(x => x[0] === pick) || bp[0])[1];
 $('#bgCust').hidden = pick !== 'custom';
 syncSlots();
 const bgBad = contrast(tc[0], app.st.bg_now) < 4.5;
 $('#bcNote').textContent = bgBad ? '目前底色跟文字太接近，不太好讀' : '';
 $('#bcNote').hidden = !bgBad;
 // 「以○○為基礎微調」：選預設組時才出現
 const cswName = (SWATCHES.find(x => x.id === s.color_mode) || {}).name;
 $('#swbase').textContent = s.color_mode !== 'custom' ? `以${s.color_mode === 'mono' ? '經典紅綠' : cswName}為基礎微調` : '';
 $('#tswbase').textContent = s.text_mode !== 'custom' ? `以${textPreset(s.text_mode)[1]}為基礎微調` : '';
 $('#bswbase').textContent = pick !== 'custom' ? `以${(bp.find(x => x[0] === pick) || bp[0])[1]}為基礎微調` : '';
}
function bgOf() {
 return bgOfTheme(S().theme_now);
}
function openDrawer() {
 if (!app.st) return;
 closeMenus(); closeHelp();
 if (!$('#drawer').innerHTML) buildDrawer();
 syncDrawer();
 $('#drawer').classList.add('show'); $('#scrim').classList.add('show');
}
function closeDrawer() {
 if (!$('#drawer').classList.contains('show')) return;
 $('#drawer').classList.remove('show'); $('#scrim').classList.remove('show'); closePalette();
 if (api) api.settings_closed();          // 迷你條預覽收起來；從迷你條打開的就回到迷你條
}
function previewMini() { if (api) api.preview_mini(); }
$('#scrim').addEventListener('click', closeDrawer);

/* ── 自訂色三格 ── */
const SLOT_MAX = 6;
const custOpen = {ud: false, tx: false, bg: false};      // 自訂色塊預設收起來，點「調色 ▸」才展開
const clone = o => JSON.parse(JSON.stringify(o));
let pendingSet = {}, pendingTimer = null;
function setS(ch, quick) {
 // 先在畫面上套用，再（稍微合併後）存回 Python
 Object.assign(S(), ch); app.st.bg_now = bgOf(); render();
 Object.assign(pendingSet, clone(ch)); clearTimeout(pendingTimer);
 pendingTimer = setTimeout(() => { const c = pendingSet; pendingSet = {}; call('set_settings', c); }, quick ? 150 : 0);
}
function slotOf(area) {
 const s = S(), t = s.theme_now;
 return area === 'ud' ? s.ud_slots[s.ud_slot] : area === 'tx' ? s.tx_slots[t][s.tx_slot[t]] : s.bg_slots[t][s.bg_slot[t]];
}
function slotDefault(area, i) { const d = app.st.slot_defaults; return area === 'ud' ? d.ud[i] : d[area][S().theme_now][i]; }
function sameSlot(area, a, b) {
 const U = x => String(x).toUpperCase();
 if (a.name !== b.name) return false;
 if (area === 'ud') return a.c.map(U).join() === b.c.map(U).join();
 if (area === 'bg') return U(a.c) === U(b.c);
 return U(a.base) === U(b.base) && !!a.split === !!b.split && (!a.split || a.c.map(U).join() === b.c.map(U).join());
}
function editSlot(area, fn, quick) {
 const s = S(), t = s.theme_now, key = area + '_slots', all = clone(s[key]);
 const idx = area === 'ud' ? s.ud_slot : s[area + '_slot'][t], sl = area === 'ud' ? all[idx] : all[t][idx];
 fn(sl, idx);
 const ch = {[key]: all};
 if (area === 'ud') ch.color_mode = 'custom';
 else if (area === 'tx') ch.text_mode = 'custom';
 else ch.bg_pick = Object.assign({}, s.bg_pick, {[t]: 'custom'});
 setS(ch, quick);
}
function syncSlots() {
 const s = S(), t = s.theme_now;
 for (const area of ['ud', 'tx', 'bg']) {
  const list = area === 'ud' ? s.ud_slots : s[area + '_slots'][t], idx = area === 'ud' ? s.ud_slot : s[area + '_slot'][t];
  const isDef = sameSlot(area, list[idx], slotDefault(area, idx)), box = $(`#drawer .cust[data-area=${area}]`), open = !!custOpen[area];
  setHTML($('.slots', box), list.map((x, i) => `<span class="slot${i === idx ? ' on' : ''}" data-i="${i}">${esc(x.name)}</span>`).join('') +
   `<button class="sl-act sl-open" data-sa="open" title="${open ? '收起色塊' : '展開色塊來調整這一格'}">調色 ${open ? '▾' : '▸'}</button>`);
  $('.cbody', box).hidden = !open;
  const rs = $('[data-sa=reset]', box); rs.classList.toggle('dim', isDef); rs.title = isDef ? '目前就是預設' : '把這格的顏色與名稱還原成預設';
 }
 const ud = udSlot(); $$('.cchip[data-area=ud]').forEach(c => { $('b', c).style.background = ud.c[+c.dataset.k]; });
 const tx = slotOf('tx');
 setHTML($('#txChips'), tx.split
  ? ['主要', '次要', '輔助'].map((n, i) => `<button class="cchip" data-area="tx" data-k="${i}">${n}<b style="background:${tx.c[i]}"></b></button>`).join('')
  : `<button class="cchip" data-area="tx" data-k="base">文字<b style="background:${tx.base}"></b></button>`);
 $('#txSplit').classList.toggle('on', !!tx.split);
 $('.cchip[data-area=bg] b').style.background = slotOf('bg').c;
}

/* ── 色票 12×12：橫向 12 個色相，直向由淺到深，最下面一列是灰；依用途與深淺主題挑過亮度範圍 ── */
function hsl(h, s, l) {
 s /= 100; l /= 100;
 const k = n => (n + h / 30) % 12, a = s * Math.min(l, 1 - l), f = n => l - a * Math.max(-1, Math.min(k(n) - 3, Math.min(9 - k(n), 1)));
 return '#' + [f(0), f(8), f(4)].map(x => Math.round(x * 255).toString(16).padStart(2, '0')).join('').toUpperCase();
}
function paletteColors(role, theme) {
 const H = [0, 18, 32, 45, 58, 90, 135, 170, 195, 220, 265, 320];
 const R = {                                   // 11 列：[飽和度…], [亮度…]（由淺到深）
  ud: {dark: [[58, 66, 72, 76, 80, 82, 80, 76, 70, 62, 54], [86, 81, 76, 71, 66, 61, 56, 51, 47, 43, 39]],
       light: [[62, 68, 72, 76, 78, 78, 76, 72, 66, 60, 52], [70, 65, 60, 55, 50, 46, 42, 38, 34, 30, 26]]},
  tx: {dark: [[70, 64, 58, 52, 46, 40, 36, 32, 28, 24, 20], [95, 92, 89, 86, 83, 80, 76, 72, 68, 64, 60]],
       light: [[24, 28, 32, 36, 40, 44, 48, 50, 52, 54, 56], [48, 44, 40, 36, 32, 28, 25, 22, 19, 16, 13]]},
  bg: {dark: [[20, 22, 25, 28, 30, 32, 34, 36, 38, 40, 40], [21, 19, 17, 15, 13, 11.5, 10, 8.5, 7, 5.5, 4]],
       light: [[30, 36, 42, 48, 52, 55, 55, 55, 50, 45, 40], [99, 98, 97, 96, 95, 94, 93, 92, 90, 88, 86]]},
 }[role][theme];
 const G = {
  ud: {dark: [92, 86, 80, 74, 68, 62, 56, 50, 45, 40, 35, 30], light: [72, 66, 60, 55, 50, 45, 40, 35, 31, 27, 23, 19]},
  tx: {dark: [100, 97, 94, 91, 88, 85, 82, 78, 74, 70, 66, 62], light: [48, 44, 40, 37, 34, 31, 28, 25, 22, 18, 14, 9]},
  bg: {dark: [22, 20, 18, 16, 14, 12.5, 11, 9.5, 8, 6, 4, 0], light: [100, 99, 98, 97, 96, 95, 94, 93, 92, 90, 88, 86]},
 }[role][theme];
 const out = [];
 R[1].forEach((l, i) => H.forEach(h => out.push(hsl(h, R[0][i], l))));
 G.forEach(l => out.push(hsl(220, l === 100 || l === 0 ? 0 : 6, l)));
 return out;
}
let palPick = null;
function openPalette(anchor, role, cur, onPick) {
 closeMenus();
 const p = $('#palette'), cols = paletteColors(role, S().theme_now), C = String(cur || '').toUpperCase();
 palPick = onPick;
 p.innerHTML = `<div class="pgrid">${cols.map(c => `<span class="pc${c === C ? ' on' : ''}" data-c="${c}" style="background:${c}"></span>`).join('')}</div>
  <div class="pfoot"><span class="hx"><i id="palSw" style="background:${esc(C)}"></i><span id="palCur">${esc(C)}</span></span><button class="btn" id="palFull">全色域…</button></div>`;
 p.dataset.cur = C;
 p.hidden = false;
 const r = anchor.getBoundingClientRect(), w = p.offsetWidth, h = p.offsetHeight;
 p.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.right - w)) + 'px';
 p.style.top = (r.bottom + 6 + h > innerHeight - 8 ? Math.max(8, r.top - h - 6) : r.bottom + 6) + 'px';
}
function closePalette() { $('#palette').hidden = true; palPick = null; }
$('#palette').addEventListener('click', e => {
 const pc = e.target.closest('.pc');
 if (pc && palPick) {
  $$('#palette .pc').forEach(x => x.classList.toggle('on', x === pc));
  palShow(pc.dataset.c, true); palPick(pc.dataset.c);
 } else if (e.target.id === 'palFull') {
  const f = $('#fullPick'); f.value = ($('#palette').dataset.cur || '#888888').toLowerCase();
  try { f.showPicker(); } catch (_) { f.click(); }
 }
});
$('#fullPick').addEventListener('input', e => {
 const c = e.target.value.toUpperCase();
 if (palPick) { palShow(c, true); $$('#palette .pc').forEach(x => x.classList.toggle('on', x.dataset.c === c)); palPick(c); }
});
function palShow(c, keep) {
 // 下方顯示色碼：滑過時顯示那一格，離開回到目前選的；keep = 這就是新選的顏色
 const p = $('#palette'); if (keep) p.dataset.cur = c;
 const cur = $('#palCur'), sw = $('#palSw'); if (!cur) return;
 cur.textContent = c; sw.style.background = c;
}
$('#palette').addEventListener('mouseover', e => { const pc = e.target.closest('.pc'); if (pc) palShow(pc.dataset.c); });
$('#palette').addEventListener('mouseleave', () => { const c = $('#palette').dataset.cur; if (c) palShow(c); });

/* ═══════════ 排序與顯示 ═══════════ */
const mgr = {open: false, tab: 'matrix', gid: ALL, root: null};
function mgrOpen() {
 if (!app.st) return;
 closeMenus(); closeHelp();
 if (mgr.open) return;
 mgr.open = true; mgr.gid = app.st.cur;
 const root = document.createElement('div');
 root.className = 'mwrap'; mgr.root = root;
 root.innerHTML = `<div class="mgr"><div class="mgr-hd"><b>排序與顯示</b>
  <div class="seg" id="mgrTabs"><span data-t="matrix">勾選表</span><span data-t="sort">排序</span></div>
  <button class="ib x" id="mgrClose" title="關閉">✕</button></div><div class="mgr-bd" id="mgrBody"></div></div>`;
 $('#modalRoot').appendChild(root);
 root.addEventListener('pointerdown', e => { if (e.target === root) mgrClose(); });
 $('#mgrClose').addEventListener('click', mgrClose);
 $('#mgrTabs').addEventListener('click', e => { const t = e.target.dataset.t; if (t) { mgr.tab = t; mgrBuild(); } });
 mgrBuild();
}
function mgrClose() { if (mgr.root) mgr.root.remove(); mgr.open = false; mgr.root = null; }
function mgrBuild() {
 $$('#mgrTabs span').forEach(s => s.classList.toggle('on', s.dataset.t === mgr.tab));
 const body = $('#mgrBody');
 if (mgr.tab === 'matrix') {
  body.innerHTML = `<div class="addrow"><input id="mAdd" placeholder="輸入股號，例如 2330" spellcheck="false"><button class="btn" id="mAddBtn">新增</button>
   <span class="hint">新增到清單，再勾選要放進哪些群組</span></div><div class="mtx-wrap" id="mtx"></div>
   <div class="hint" style="margin-top:8px">打勾＝加到該群組最後面　·　取消＝移出（不影響其他群組的順序）</div>`;
  const add = () => { const v = $('#mAdd').value.trim(); if (v) { $('#mAdd').value = ''; call('add_code', v, ALL); } };
  $('#mAddBtn').addEventListener('click', add);
  $('#mAdd').addEventListener('keydown', e => { if (e.key === 'Enter') add(); });
  $('#mtx').addEventListener('click', e => {
   const c = e.target.closest('[data-g]'); if (!c) return;
   const g = groupOf(+c.dataset.g), k = c.dataset.k;
   if (g.items.includes(k)) g.items.splice(g.items.indexOf(k), 1); else g.items.push(k);
   c.querySelector('.ckb').classList.toggle('on', g.items.includes(k));
   call('toggle_member', k, g.id);
  });
 } else {
  body.innerHTML = `<div class="sort"><div class="gl"><div class="lbl">群組</div><div class="list" id="glist"></div>
   <div class="gbtns"><span data-g="new">＋ 新增</span><span data-g="copy">複製</span><span data-g="rename">改名</span><span data-g="del">刪除</span></div></div>
   <div class="il"><div class="ttl" id="iTitle"></div>
    <div class="addrow"><input id="mAdd2" placeholder="輸入股號" spellcheck="false"><button class="btn" id="mAdd2Btn">加入</button></div>
    <div class="list" id="ilist"></div><div class="hint" id="iHint"></div></div></div>`;
  const add = () => { const v = $('#mAdd2').value.trim(); if (v) { $('#mAdd2').value = ''; call('add_code', v, mgr.gid); } };
  $('#mAdd2Btn').addEventListener('click', add);
  $('#mAdd2').addEventListener('keydown', e => { if (e.key === 'Enter') add(); });
  const gl = $('#glist');
  gl.addEventListener('dblclick', e => { const r = e.target.closest('.li'); if (r && +r.dataset.key !== ALL) askRename(+r.dataset.key); });
  dragSort(gl, '.li', {
   onClick: el => { mgr.gid = +el.dataset.key; mgrRender(); },
   onDone: ids => { const map = new Map(app.st.groups.map(g => [String(g.id), g])); app.st.groups = [app.st.groups[0]].concat(ids.map(i => map.get(i))); call('reorder_groups', ids.map(Number)); },
  });
  gl.addEventListener('click', e => { const r = e.target.closest('.li.fixed'); if (r) { mgr.gid = ALL; mgrRender(); } });
  $('.gbtns').addEventListener('click', async e => {
   const a = e.target.dataset.g; if (!a) return;
   if (a === 'new') { const r = await askNewGroup(); if (r) { mgr.gid = r.id; } }
   else if (a === 'copy') { const r = await api.copy_group(mgr.gid); if (r && r.ok) mgr.gid = r.id; app.pull(); }
   else if (a === 'rename') askRename(mgr.gid);
   else if (a === 'del') { if (await askDeleteGroup(mgr.gid)) mgr.gid = ALL; }
  });
  const il = $('#ilist');
  il.addEventListener('click', e => {
   const rm = e.target.closest('.rm'); if (!rm) return;
   const k = rm.closest('.li').dataset.key;
   if (mgr.gid === ALL) askDelete(k); else call('remove_from_group', k, mgr.gid);
  });
  dragSort(il, '.li', {skip: '.rm', onDone: keys => { const g = groupOf(mgr.gid); if (g) g.items = keys; call('reorder', mgr.gid, keys); }});
 }
 mgrRender();
}
function mgrRender() {
 if (!mgr.open || app.dragging) return;
 const gs = app.st.groups, real = gs.filter(g => g.id !== ALL);
 if (!groupOf(mgr.gid)) mgr.gid = ALL;
 if (mgr.tab === 'matrix') {
  const keys = groupOf(ALL).items;
  const html = !real.length ? '<div class="hint" style="padding:16px">還沒有群組，到「排序」分頁新增</div>' :
   `<table class="mtx"><thead><tr><th>標的</th>${real.map(g => `<th>${esc(g.name)}</th>`).join('')}</tr></thead><tbody>` +
   keys.map(k => { const it = item(k); return `<tr><td>${esc(it.title)}<small>${esc(codeLabel(it))}</small></td>` +
    real.map(g => `<td data-k="${esc(k)}" data-g="${g.id}"><span class="ckb${g.items.includes(k) ? ' on' : ''}"></span></td>`).join('') + '</tr>'; }).join('') +
   '</tbody></table>';
  setHTML($('#mtx'), html);
 } else {
  setHTML($('#glist'), gs.map(g => `<div class="li${g.id === ALL ? ' fixed' : ''}" data-key="${g.id}">` +
   `<span class="h">${g.id === ALL ? '' : '≡'}</span><span class="t">${esc(g.name)}</span><small>${g.items.length}</small></div>`).join(''));
  $$('#glist .li').forEach(r => r.classList.toggle('sel', +r.dataset.key === mgr.gid));
  const g = groupOf(mgr.gid);
  $('#iTitle').textContent = g.name;
  setHTML($('#ilist'), g.items.map(k => { const it = item(k); const rm = mgr.gid !== ALL || ownItem(it);
   return `<div class="li" data-key="${esc(k)}"><span class="h">≡</span><span class="t">${esc(it.title)}</span><small>${esc(codeLabel(it))}</small>${rm ? '<span class="rm" title="' + (mgr.gid === ALL ? '刪除' : '移出') + '">✕</span>' : ''}</div>`; }).join('') ||
   '<div class="hint" style="padding:12px">這個群組還沒有標的，上面輸入股號加入</div>');
  $('#iHint').textContent = '拖曳排序　·　✕ ' + (mgr.gid === ALL ? '整檔刪除（會先確認）' : '移出這個群組') + '　·　雙擊群組可改名';
  $$('.gbtns span').forEach(s => s.style.opacity = (mgr.gid === ALL && ['rename', 'del'].includes(s.dataset.g)) ? .35 : 1);
 }
}

/* ═══════════ 鍵盤、關閉 ═══════════ */
/* ── 主視窗按 ✕：關閉前詢問 ── */
let askingClose = false;
function askClose() {
 if (askingClose) return;
 askingClose = true;
 const root = document.createElement('div');
 root.className = 'mwrap';
 root.innerHTML = `<div class="modal"><h3>確認關閉？</h3>
  <div class="btns"><button class="btn" data-a="no">取消</button><button class="btn" data-a="mini">縮成迷你條</button><button class="btn main" data-a="quit">結束</button></div>
  <div class="remember"><i></i>記住這次的選擇</div>
  <div class="cnote">可在 設定 › 關閉方式 中更改</div></div>`;
 $('#modalRoot').appendChild(root);
 const rem = $('.remember', root);
 rem.addEventListener('click', () => { rem.classList.toggle('on'); $('i', rem).textContent = rem.classList.contains('on') ? '✓' : ''; });
 const done = a => {
  root.remove(); document.removeEventListener('keydown', key, true); askingClose = false;
  if (a === 'no') return;
  if (rem.classList.contains('on')) { S().close_main = a; api.set_settings({close_main: a}); }
  if (a === 'quit') api.quit(); else api.to_mini();
 };
 const key = e => {
  if (e.key === 'Escape') { e.stopPropagation(); done('no'); }
  else if (e.key === 'Enter') { e.stopPropagation(); e.preventDefault(); done('quit'); }
 };
 document.addEventListener('keydown', key, true);
 root.addEventListener('click', e => { if (e.target === root) done('no'); const a = e.target.dataset.a; if (a) done(a); });
 $('[data-a=quit]', root).focus();
}
function closeAll() { closeMenus(); closeHelp(); closeDrawer(); }
document.addEventListener('keydown', e => {
 if (e.key === 'F5' || (e.ctrlKey && (e.key === 'r' || e.key === 'R' || e.key === 'p' || e.key === 'P'))) { e.preventDefault(); return; }
 if (e.key !== 'Escape') return;
 if ($('#modalRoot .modal')) return;
 if (!$('#menu').hidden) closeMenus();
 else if (!$('#palette').hidden) closePalette();
 else if (!$('#help').hidden) closeHelp();
 else if (mgr.open) mgrClose();
 else if ($('#drawer').classList.contains('show')) closeDrawer();
 else if (app.detailKey) closeDetail();
});
window.addEventListener('blur', closeMenus);

/* ═══════════ 大小（Ctrl＋滾輪）、上方列自動隱藏 ═══════════ */
let wheelAt = 0;
document.addEventListener('wheel', e => {
 if (!e.ctrlKey || !app.st) return;
 e.preventDefault();
 if (Date.now() - wheelAt < 250 || e.target.closest('.modal,.mgr,#drawer')) return;
 wheelAt = Date.now();
 const order = ['s', 'm', 'l'], i = order.indexOf(S().ui_size), j = Math.max(0, Math.min(2, i + (e.deltaY < 0 ? 1 : -1)));
 if (j === i) return;
 S().ui_size = order[j]; render(); toast('大小：' + ['小', '標準', '大'][j]); call('set_settings', {ui_size: order[j]});
}, {passive: false});
$('#hdrHandle').addEventListener('click', () => {
 const v = !S().header_open; S().header_open = v; render(); call('set_settings', {header_open: v});
});

/* ── 視窗變窄：字跟著縮小；再窄就先收走勢小圖、再收小字；清單右欄寬度跟著最長的數字 ── */
function fitLayout() {
 const w = window.innerWidth, b = document.body;
 const k = Math.max(.62, Math.min(1, w / 720));
 b.style.setProperty('--k', k.toFixed(3));
 b.classList.toggle('narrow1', w < 560);
 b.classList.toggle('narrow2', w < 470);
 fitNumbers();
}
function fitNumbers() {
 if (!app.st || S().layout !== 'list') return;
 const grid = $('#grid');
 let mx = 0;
 for (const el of grid.querySelectorAll('.card')) {
  for (const row of el.querySelectorAll('.c-price,.c-chg')) {
   const kids = row.children; if (!kids.length) continue;
   const wd = kids[kids.length - 1].getBoundingClientRect().right - kids[0].getBoundingClientRect().left;
   if (wd > mx) mx = wd;
  }
 }
 if (mx > 0) grid.style.setProperty('--nw', Math.ceil(mx + 6) + 'px');
}
window.addEventListener('resize', fitLayout);

/* ═══════════ 啟動 ═══════════ */
async function boot() {
 if (api || !(window.pywebview && window.pywebview.api && window.pywebview.api.state)) return;
 api = window.pywebview.api;
 await api.ready();
 app.pull();
}
window.addEventListener('pywebviewready', boot);
setTimeout(boot, 300); setTimeout(boot, 1500);
renderStatus(false);
fitLayout();
</script>
</body></html>
'''


# ═══════════════════════ 內嵌圖片（圖示、啟動圖）═══════════════════════
# LOGO「四-1」：白底圓角框，三道由淺到深的浪；32px 以下改用兩道粗浪
# 視窗圖示 64px
ICON_PNG_B64 = (
    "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"
    "REFUAwAMRyJLz92RqwAAAABJRU5ErkJggg=="
)
# 視窗圖示 32px（兩道粗浪）
ICON_PNG32_B64 = (
    "iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAEQklEQVR4nMSX/08bZRzH33e9trTAYC1QSlu+VMoolLFMMtGZaEyM"
    "MWYmixq/JGTZzPBH/UmNGuOMiYn/gdHEOA2ZkmwuqMnCcJsj6GTIt66WQUv5VugX2AYtvd5dOe+5habAdWEbK6+kSe/53PO8n34+"
    "7+d6Hwab8E4EPqYpHIFIWfX6PF4QUnl4CNSMio3FExqKxkxqTTzvdNR8mRmn1r94PAGzSoMus6nElafVatVqBjsJx/NIJrlkcCHy"
    "L8+KR5ua7KH0Bny+YCWtErutlrI6htlZ4c0IgoCZuQV3iqdedDisszQZ5NfYjlyIE4iG1VLuSol8h3zt8freM5tKnbkQX0ctaZWb"
    "jI0e7+S7DKNWvaHLyzMgxxBNjYZ+nZHcbtlpw20HjUaNVEqsZHR6LYddQp+vSzICn1JhlxA4gaGxyzxw8UVRhD8wg1A4iiTHEVPB"
    "Xm1DWanxvtZ5oA2Eo4voHxhBfDWxYXx6NohSowEtB5tQWJC/rbUUSyBKn0SCVZww6hnD5avX0uI0TaPEuDcdjywuoedKH6ZngtgO"
    "ihkYHLoBX2AaDfW1qLVXQavRyIIDQ24shCLyPeQZXuewo9HpAKNSkec8+gdHEZwPgeN4/H19SM5UU8M+aLWarBugJqfmAtWVFVWZ"
    "g92XenHr9nLWSfl6HQ63Po7ioj1bYsQXZKPEI5nU19mxv7F+w1hgKjitWILWlgMwGoqVQrBZzXj+uacVxQnEiC+98CwMxUUbxiOR"
    "JcX7FTOwTjiyiEh0CXeWV1BUVAibxYw9hQXYLku372B+Pozo0i25nMSgmZAM3PMUkCOVeazGJ/w4+0uXXOdyUxlcUkoPtRzMOp9k"
    "YXMmNnPPDKwTjkTx3ekOeP67uSVWXVWJ9rfbYKkw437J6oFM+q8P4sNPPt8gXmmzZCwyjc+++AoX/7iiPH9gCO9/dAp9f/2jGM9a"
    "gpWVGM50nkNv37X0WOsTLXj16BGUlhhlX3T9dgHdPZflY/dDRycGBodx8ngbDIa9iMXiOHv+V/RcuirP/f3CRTz15KEtOoolIItl"
    "/iKKotB+ok1xgRG3B19/8z1i8TiyodfpcPzYm1v8ktWE4xO+9Pdaew3eOXlMMmOJ0q3Y72rAqU8/wOkff8Lw6I0tcXtNNU5I4jar"
    "RXG+YgZGpIV8/oDkcicctXZsl7GbExgadsM3GZDe+ypwoNklbzAbJAPUbDDktZjL9mEXmJsPjzGx+KoOu0Q8vqqnJX9NkaYh15CT"
    "I5nbT3NJvpNluShyTIJlF4UU/7PcGXnH/b2PVdsO56o34HlB+ruf/dNZV/PM3c6IxSszwdC41IniUUPEJfONc4nl18h1ujkdHfWb"
    "GC11xlxe4tRptSby3r6TkJqvJti5+VDUy7MrbzU3N4c3bGCdEfdEu1ZDvyxSlKtArxMFYe3h2nO1il2Jr9LSe55bakzPuRoc32bG"
    "/wcAAP//N9ILqAAAAAZJREFUAwArz8ONKHzpPAAAAABJRU5ErkJggg=="
)
# exe 與主視窗圖示（ICO，16～256 多種尺寸）
ICON_ICO_B64 = (
    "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"
)
# 打包成 exe 時的啟動圖
SPLASH_PNG_B64 = (
    "iVBORw0KGgoAAAANSUhEUgAAASwAAACqCAIAAACYgeVTAAAQAElEQVR4nOydCXgb1bn3x5K1WLa8SLYsyfse23GcOPtO9gRS2lKa"
    "W8jlFhqWCy209MJtL+1XCl0+6Aptoc2ltOX2oaUFUi57ErIvTmLHjhM7i9d412rZkizJ1uL7l8ZRhOItqeNxMu/vGfs5OnNmNJpn"
    "/vO+5z0z74msb2plCILgjkj85WWnMwRBcEFDc5uAIQiCU0iEBMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmCY0iE"
    "BMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmCY0iEBMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmC"
    "Y0iEBMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmCY0iEBMExJEKC4BgSIXEVOByOq2rf0dmFhSHGhETIU55+9seP"
    "ffNbf3/rHz09ltB6yOy+Bx7Zf/DwiFs9/uRTd92zrVunD9YcPHTk7X+8O6I4UfnoN5780tb7RtsbwRJR39Sal53OEDxjYGDwa994"
    "oqKyCuVNG9Y98fijSqWCCShnycr1KKSmaDesXyMUCoObnD5dd+xEBQpyufy5Hz69dMkilP/6t7ee/9kLEol4/do1Gk1y6FdUnqyu"
    "qq5hy1++5+7HH3uEIa6gobktkiF4CWTz61/+5P5/f6y27uxHO3dDjf/zx+1ajTrYAG4kVBQZefkKsdnslwq2r379iTf/+lpebg5b"
    "A0kfPlKenZ0Z+hVWqy1Yfu3Pf4mOlj247V6GuAISIX+RSqU/fe4Hd2z5V6fTaTKbt7/yh2e+91Rogxd+9lxCQnzwI4T6wMOPoVCQ"
    "n7v95Rfj4+JCGy+YX/b8j58NrTl0pBzuKFve/tILCxfMY4iRIBEO4/P5cDsfGHQPut1er8/t9jDXH7EoUigUiIEoEqZJIJjqLrpG"
    "nfzIQ9t+/sJvUD5RcXKCW8XExIQpcJz20dGkwDEgEaIX5Orts0F9koAaomAgJGImgpkKhoYge4jf4XAODA7i6xPi5FFRUmYK+eKd"
    "n3/z7Xfa2jvYPh4x9fBdhEazxevxJqsUoRGIqUQkEsVEy9iy1+s1mix2hzNJmcBMFVKJ5N0dbzQ2NefmZIetWrV+84R3w+zcvRcL"
    "Q1w9/BWh0+nSG3uUiji5MpqZHuBGoE5OtNrsF9s61apEWGRmqrhSgeAXP/kRAqHBj+frG37+y1+Ptof5c8sevP/e0BqEfF78ze8Y"
    "Yjx4KkK4f5Y+W1qKGl0yZpoRK4+BbezSmRQJsbKpdU0xeLj51o3Bj3PmlCbEx09wW4Uifv68stAa18AAQ0wAPg7WwwaiE5iiUU1D"
    "BbIgQpOqVVksVqdr6q5jOMPHTlQWF81giKmFj5YQXihsIDPtUScrOzr1GelaZvJwuVzP/PD5pUsW3rJyOYKWoauOHjtRWJAfWvPH"
    "114PdYm7unRj7LmxqeXl7b8PrWlv72SICcA7ESISg37gtLWBoaCLqEiIM5ktiZMXp0HoNz4+7rtP/xDlhx647ytfvgdDI+yqXbv3"
    "zpk9K7RxzekzIw7Wj0hPj+Vk1anQmr4+K0NMAH6JEKMRiIVOn0jMuMjl0XYdOrCuSewcfuuJbzQ2NlecrNr+yh/3Hzj08q9+oVQq"
    "MEzyyd79X/zC50JbjjZYL5GMEDH63O23ff3Rh0NrQgfriTHglwjRFcRoBHNDkZSYYDD1Tm6E5ifPPXv7579ks9sv1Dc+9b1nt7/0"
    "wr4DB4eGhmaVFI/xnoRcHrNx/dpbVi67ZcWyX720vbe3N0WrNff0bL1ry6ySmRvWrWaIa4JHgRmfz4cRea7GA68ZOIQDAwM+3xAz"
    "eSDm+eAD97Hl4ycq7f39uz7ZF+aLXsmMgvznfvR96BA+LYYfdrzz3q9f3h4REfHkNx9jFXj46LGvff2J/v6re92J4JEI4XFJxGLm"
    "BkQqEQ+63cykcsdnPyMOnA2VKsnn9e3dd2Be2Rzm6oEC2UK3Tv9f330GOvy3rzyk0+sZYsLwyB0dGHSLxSLmBgSHjTuIVDKZd5Do"
    "aNnzP37mkz37vvrwg7v37EPNvLkjiLCyqnrEZ0qDr+oGI6L7Dxy22fyvTTQ1t2z98gMvvfgzhpgYPBIhjEmUdErHvicLiNDlGmQm"
    "m1Url2NB4YOPdspkstJZM69sIxQIw2KeLLZLrykF16LHOLdsNjN8wOKxQ6lEKDwSodfrm1xjMmVIJRKb/Xp1tIwmU1V1zYplS0Zc"
    "i47iq9t/c2X9g498nbWQoWvRG4y+9BwsE4iOMsQE4FGf0P920tS8G3Ed8Hi8zPXhkz378X/+/LmjNWi52IqRBsRvmDGBw/zo40/e"
    "/W/3hya/ICYCvcrEd959/yP8nzundLQGGLqATcOSlZmhUAw/NlBf38gWtj30NbZgNvdcbG1D4V+23vvjHzy9jF6MmjAkQl7T3tF5"
    "7vwFDDkUFY7/yGhqirawsIAtOxxObBgTHR3sB6ITyIrQarW9+fY7JMKJQ9nWeM3f3nwb/8tGN4OhZGSkVVRWbb514yMP3V8UUCOC"
    "MShHCiMNBuOiS+/Ob7vvnhd//hxDTBiyhLzmgw93Mf5XASc0QpieluZ0uu6578H/efVTbwl+8PGu1ta2mtO1DHFNkCXkLwcPH7X0"
    "9qKQeylp2rhsvWtLX5/1hV//NlgDpxQKhPX7zQs/ZYhrgkTIX9753/fZwoiv1Y9IdlZmcrJKpzcEaz78aNftmzc9+shDDHGtkDt6"
    "LTicLpu93+FwCQQRUVHS+Fj51T6L4/P5MPTnT/HkdEnEIplMGhcrZ6aE+oZGWDMc/d79B/ERw/QadfJENmxta0ef8K4td8pkUYeP"
    "HmP8DyENMhERt25aj3qMNzLENUEivDr6rHaj2eIKeeEdWjIYe+QxskRlQrQsatw9eL1eg8nSY+lD6J+tsfczZkufb2goIS6Wuf7s"
    "eOe9N/7+dvBjUlLiBDd8/a9/xxJa09Nj+fPrb2BhiH8CckcnCqxWfWNre6cOChSJIhPiY1WJCixxsTFCgQBSbGnt7Oo2QGNj7KS3"
    "z9bY3G7u6YUCxSJRUmAPSYkJ0HB01PgCnhS+/eTjBz75cO3qW9iPMSHPuIzNU9/6j1MVh7/7X596RRA17PLBO8P6RPyGIa4GsoTD"
    "9DucEBhsEQxa2Hv3cB11BjNsFxN4sUiVmKBIiAtrYDT3Gk09Pb1Wi/+VRSUaCCI+9XiO2+3RGUwwpOxONMnKKfM/ryQuLvbb//n4"
    "J3v3M+MlrWBRKhUb1q2Bbi2W3hdDojJg8+e2ZGSkFxfN2LB2zSu//RW6l6HvARMTgUQ4jNfr83i8cDWhk4RLac5QOeh2Q10o4GN8"
    "nFyrVqEfGLatQCBITlLAmukNZohZpzfBQVUnJ4pFkRERETB62KfV1g8jKRQK0TJMw5yQCGEpEuBPIkDa2dmVkjJqJhsEY/Z8/C5b"
    "/uZ/fsdm/9ST2b976YXvfO/Z//79n7DcsmLZ09/9NkNcJeSODhMrj87OSIWQoDpoCb4llraObiiKffI7PycjVZt8pQKDQLdZGSkp"
    "GlWkUAjbCNf0YlsXdoL/ll4rFAgzm5uVNh0UyAIdsoWKk9UTab/9lT/u3XcAhX+9e8uCS8+apqZoX3v1dxvWr0F5/8HDd92zLWyu"
    "NWJcSISXQYgyI02bl5MBnSDEwi7wTlGZm50+wfgn+ooz8rMg19CdoO83Iy8rRatCZ5KZNgSTDGCsb9zGH36867f//SoK92z90hOP"
    "Pxa29vkfPfNQ4FV9nV7/3E9/yRBXA7mj4WDAQKtOYv454LhiYaY3Hs/wpDfnL9SP3RKDGU/9P/+MS88+/R2MCo7Y5uEHt5nNlrd2"
    "vMM+QUpMHBLhRHE4nWfPN+j0RnQRGb/Fi0tNUedmZ8ZfzbhCW0dXfUOzqcfidLrgtSYlKbMz0/NzsxgucDqdbGFsB3Ln7r3feup7"
    "OdlZz/3o+3ljPlvz2FcfUioTNq5fy34MjsEQY0MiHB97f391TV1jc2topaW3D8uZugs52RlLFpSF5ucckT6rbd/BcmwSrPF4vd06"
    "A5aT1WeKZuSVlhQyUwv7zBoTSEk+Whu4oOgKwgX9j298bcyd+XuMRUUz5pXNMZnMWBj/m4r72FXjnhyeQ2dnHM5daKw+XYdBQpTz"
    "cjJTtZoUrdo1MNDbZz1Td15vMDU1t7a3d82eVVxcmDfiHuD1HT1+sqll2EkryMvOz81GV9Nm7+/s0rVcbNcZjFU1tbhSR9vDdSKY"
    "Fm20sU2YMgyKvrvjjfS0VGY8EKGpqKyqPnX6TG1d2KrgW4jEiJAIR6Vbbzh6vIqd81mjVi1dNE8eM5w1GPEVlNNSNB1duqpTtRhD"
    "PHHyVFtH58qlC2WffmgGhu7Q0Yr+QDLP7Kz0slnFcnkMuwp7mJGfgwVSrD1Xr9WomCkkNL8oBvpGbIPxlYlPNH/brRtuYzYw/oHH"
    "7nvvf9hgvPwU2+JFCxhidEiEwxiM5v2Hj2EUQiwRez3ezm59j8XvrcVER5eVFsPnHHGrVK0aS1NLK+SK7uLfdryPQGiSUoGd2O0O"
    "nd5gD1gb9BtXr1wy2ug8TCsWZmqRyWQ5OVlNTS0o3/2lO69soE5OHmPYvSA/r7hwRugUTkG0Ws0j//7A93/w/9mP69eufvSRBxli"
    "dCLqm1rzstMZHtDWodOoE0Wj9E8uNDTDaQytgX9YkJdVOrNIMoH0UIOD7gsNTXXnG8L6V4lKRUlRQWbG+O7cGLjdnm69KT11koWK"
    "4YT3P9iJkc1NG9aF1r+8/fdxsbFb79rCXCswhi++9Lv83NyFC+bOLC5iiNFpaG4jEV4GfTO93uQb8kUwEaokZVKi8hqG9Zpb2voC"
    "6Teh4VSNOmEyhuavkwiJ6QBESO7oZdSqJCwjrjKZe4yBiJ9UIsnKHOuehY7faKs6OrsQjEEhLVUbNi0ZwWdIhONw6Mixj3ftDSac"
    "ZgIS2rBu9fKlE01kZDCYPty5e9+BI6GV6mTVxvWrV61cxhC8h9zRUSk/XvnG3//R2zc8spedlSESiaBGNrIfFxd764a1ENIYe3C7"
    "3QcOlb+5412Xy99RROA0LTUFlc0tw0OOKVrN/fdtzc7KHPtIyB29iaE+4chgrPnPf3nzVCBzEXRy++aNM4tnBB1I1L+14732Dv80"
    "tDMK8r74hdtzs0d45MVi6f3Fr37bFpitVqNO/uIdt88tG05q5nA43/tw5/6DR1DAxwXzyr7y5bujRp/8jER4E0MiDMfe3//WjneD"
    "ruNdW+4YzdZVVFa/+trrbCx047rVm29bL48ZHgCE8A4fPQYPlAm8iXfn5z+zZNH8K/fQZ7V98NGuvfsOuT0eeKfb7t2anzfyQ2Ek"
    "wpsYCsxcplunf/VPrzc0NrMfZ5UUb7v37vi4UWOb8+fNgWY++Hg3xPbx7r1YYmKiYTa7unXBuVDWrl7x2c2bYkcZHsSw4d3/8oWV"
    "y5f84U9/aWxuYa0i4PtX1QAAD+dJREFUwUPIEg5z+OjxV/7wZxRKS4o3rFtVXDR+RmoW6BaRm+aWi+zgPhNQ15rVK1ffsixoG8el"
    "s6sbAh5t7SRaQqvVdurMOQR7tZpkDGAG529xugbqG5tLZ/qfX61vbBGLRZnp/rHNiqrTc2eXBN+i1BtN9Q0tbFkuj55dcnkMcGBw"
    "8PyFphGfgMVO5s0piYi4YWcCuZ6QJbzMsiULtRo1oi/MVZKXm42FCajR4/Umq5IUV5/fYQwFTi7vfbRn4fw5C+aWNre2uwYGgiKU"
    "SsTlJ6pZEdaevSAUCiFC6Op07fn5ZZdn8DUazb191lnF/jtU2DMMAwODtefqRxThqdNnoWTS4GiQCC9zDQoMhZXiNMfhdKkSFVKp"
    "pKggN7QeZipJqejWGZSKhMjISP8MVv7ObVeKNjwbIux8RnoKQ0weJEJ+sXnj6l37Dg8OutNSNEsXzQvN1pGWqmnr6Op3OLHK3u+A"
    "INs7ujEoGraHcxcaOwO5oSDFJQvnMsQ/DYmQX2jUqjs/uwljlXsOlB8ur1ix9PL7DelpKUfKK/v7nSXFBf0OR3tnd0dX9+KFZWF7"
    "KCzIDd2K+OehHDP8gk1bLBKJsjJS+y5Nec2iViUi7mI0m5MSFalaTcvFdo/HGyWVMMR1hkeW0P809o2acGFIPEkZot76349ksiiJ"
    "WAzP8zMb14StVauS2PBJZKTQ4/GkpowQjw26oxiS+cymT+3B3NP71zf9yRER19lyx22hq954+z3W8V27ahlEzhAh8GiIwmjqiYqS"
    "Tjzh9PTBbkc8ZSApcXLeT3c6XVa7XZWopDGD6QC/hijEYjHC6DeiCF0Dg1c74cwY4E40xiNyxNTDoz4hPDpEBZkbEMRRJvJiMXGD"
    "wiNLiOvYP5XXDYjfEoomzRIS0w0eWUKBQCASiceeNWkaggOWSsRjpN8nbnT4NUShiJcbTTfYTAkGkyU+firmLSS4gl8iREBCGCm0"
    "2uzMDUKf1S6KFNJg3c0N7wbrk5QJPZY+n8/HTHu8Xl9vny1RSZlzb3L4+MSMWpXYrbsBJljXGUzJKiVD3OzwUYRSqSQhIbZzvKmt"
    "OQQ2sLNLnxAfK6WRCR7A0we4ZVHSiIiIjk69IiFOLp9e2QfRD+wNzLlNCuQJ/H2AG9GOjHQtRg67dcbgTH3cAsvcrTdhaD4jTUMK"
    "5A98f5UJYQ+H02U09boGBnDdi8UiLFLJlEUjhwYG3BiLh/DwHweA0QiKhfINep/Q75pi8fmGIIWBgUGXa9DW7/C4p6K7KMb4g1AI"
    "2cfEyMQi0RSMyLe2dzqdrhn5/rRuCBHXnDmXlqpJVI71WoPd3t/Y0hqaTmZEDpdXLls8j5kY5p5eHIkgIkKlStQkJ/H8UXIS4TAQ"
    "AAzRTe8Etnd06wzGjLQUDJm2dXQ1NrdGyaLGFqHH6w1783BEgnmuJgIaQ9s5WentHV0NjS0rly1keAyJkF/A5GSmpza1tM4sKmi5"
    "2J6RnsLaoM5ufW3dBd+QTxYVtWzxfKFQAP/80NEK+MnBrMdut+d45Sl7fz+s95xZxWEDmOjQ7jtUbrP1a9Sq+WWzBgfdu/Ye2rzR"
    "n7W1+vTZmGhZXk5maPtoWVSKVh0bK993sJytOXqiClYaG+ZmZ4Q1vrkhEfIOrVpVU3suJzsjQhABH5h9zTlFk4yFCaRag6OYnZkG"
    "TxX/c7Iyas/Wmy3+Z/1qzpxNT9Omp2phGE+eql29YnHobiEeKDMuNvbgkeMdXbpUCEweYzT1JCUqYO5u2xCeQ9lgMlfV1MEkzikt"
    "ZmuMRvOtG1aJ+De3NomQfwQSq52sPpOdmd7TM+xDNl9sb23vgNGz2uzszFQowFoy/rlrklgR9lpteqO57lwDyrHy8JSqEkSV4vzP"
    "uKqSlH19VogwPy+rsfni4OBgUqISpjWsfbRMhsPoswI7E8jeVlpSWH68SiAQzCzKZ3fFE0iE/MKf32NoKDcn88TJmlStJijCtvbO"
    "ubNLIK3K6jNsEhB5TDS0BKext8/KtomLlSerEtOvyL/GgpgWxnsQYIad1AaMqlqVVFl1BsHnObNGCOpE+6fH0Wg1qvc/3gu5wgDC"
    "T8aCLmt1Td2qT5vZmxsSIR+BnVm/enloDWRTUXUa9soRSHmIGkRQy09U6wym3t4+YaQQNcWF+Xv2H2lt60RHEbGcWTM/laRcJBZV"
    "nKyRSqUQ7YK5s9nKzIzUi20dY2RDRvcS4Rl4vLNLCnfuOYgDg2jZA+APPMoxQ4xNv8M5MDAQKhiPx2vusaiSEkNHEDC6IMeAiniE"
    "MDIsIcxgklIZbI9eH0Iy+blZzMRAF1Euj+FVt5DS4BOXgX+IJbQmMlII/zOsmVIxqlmDL6pKvPzEOaKdPq939kiJ8UfjGmYQuAkg"
    "ERLXiyULyhhiAlDyX4LgGBIhQXAMiZAgOIZESBAcQyIkCI4hERIEx5AICYJjSIQEwTEkQoLgGBIhQXAMiZAgOIZESBAcQyIkCI4h"
    "ERIEx5AICYJjSIQEwTEkQoLgGBKhnz6rLZhTLMjg4GBXt/7yR7e7s0sX2sDc04utsJjM1zgFd3NL28Qbt3V0BcstrR3MVWLC4V7x"
    "G4O0tneOuInN3o+C0dSDU4ElmGZ7aGioM+TkhKEzGB1OF9o0Xwz/gU0tbS7XgL3fgTY4n0NDDMHr9Ba1Z+shrezMtPP1Tfho6e1L"
    "iI9DzYolCxqaLsqipHqjub2zu6gg93TdhVnFBV06Q4pWzQQuSrfbjY9sFmp8hGIjIiI0apXX6/1g577UFI3D4YiPi+vWG5SKBFzN"
    "pSWFyUmJH+7aj2ZDQz51sooJJBrsDWSYn1mULxaJxj5and6Ynqo939DscDg7OrtxtKgsnTlDKBSWn6guKcq32uxJiQqRSAQBVJ2q"
    "ZWeGOHS0Alc848+f7XZ7PLIofxaZmGjZ8iXzQ3fe2taZrEoMnQnncHml0WTGzjMzUvHVbKp8q9V2y/JFKOC0dHbp9QaTydQTFyfH"
    "bQi/Hd/OJkqTiMWnTtfhJEBvYb9CqYhvbm3v7tZLJGKb3YG7iUwWhTMs5fE0OPwVIdQCvTGB+320LApXcEx0tFQqLSzIRSWuJ+jQ"
    "5/NBG3J5zIz8nB5LX3Bbc48FFzquSFaE2BYXqyAgQiaQBletSrT0WmEKUF9WWgy1sxvKY6Jx9e8/dEwdSKCkNxjZglAgHONQoZ4z"
    "Zy9ERkZW1dT5p5FyONl6UWA+Gf/mQoHX54uKkpZXVOMOYrPZ42Llw9t6PAvnlYaKAc0qqk4zAdPKZvKFhYyPi9138BjboLAgB2rH"
    "vUksFkG0gWS+tpmF+dCkPWAYQd25+lXLF+/ed1hyKe0adoKThsKFhuZ+h1MikZw4WZOdmX7k2ElovjSQ7qm9o7utoxOnFCczJzsD"
    "dwccOT7yWYEMn0XIykNvNMHLMhjMaakaXIg6gwk+Uqw8Bg5qwGvqVyTEn6tv0iQnKZUJBpOZ3RZGw+l0BSe+R3toCZfsuF8KSeDr"
    "fEND3TqDwdQD9dbUnsc1ymbLZcFuYYXml82CWtgaiK2vz+oaGEyIj21qbnX5p44agBXCquyMtOhomVAg8Hl9CQlxMGW4snFbiY8f"
    "zmC9esXiPQeOFgamYWICbmTNmXNs0lEoDYvPN7R776ENa1eEHqfH461vbBGLxbjdOF2uwOnCTSaiLJCyHr4rfFusxQ8X+m8/gpgY"
    "mShSxAqyIC8b/2tqz8kCxw8DbOnrw1HhZ+IkJ6uU/h9u78cZw90EBvbKZN58g+/Z1k7Xni+ekQdHkf0I07Rp3S0oZKSliCIjYSsW"
    "zJ0Nm3n85KnSmZdT98HK9foTuNuSlIohZoi1hLJL0xsNDAxCzKw7Otr3zp1TwhYOHDm+ZGF4VjKYaHibQREy/tT1/lSe6EHNmlkI"
    "DbCZCBUJcVAgCgKh0Ovzz+W2YG4p/nfrjTMuqY5FF1BsYA/hnTCb3Y6O30e7DzB+7XlSteo5pcWRkUI4k/iNHq8nJysdlnPnnoNw"
    "oc+eb1y7ail+b2rALYeuWOPvP3VGU3BmxY5OHe5l7GxqEJtfz5ecbRjzK9Mo8hy+ixCeXvACZQL6Ga73eNBdwdXW2t6RmZ66eP6c"
    "rm4DjA8cS/Tf4KoNDrprzpyVSMUwSugIhea3Zd1Rp2sAV1vQeLJA2DB6FxqbK6vPwOLBw4Snd+r0WUgL5o5tgy+Fl5nMzghxCfiE"
    "MIDwZtlJxWJioiEneHc4NsbvzQq8Xh/6aTA0Vpst6KYGKbs06cqVwCbjF7GihXiwOVsvl/u/SxEfH8FEwCmFvctMT2EPsqSoAF1N"
    "FMyW3gjBcGzPYDThzsUEuovVNXU44NATC9cUfVT4F/AssjLSDEYzOrdwPaB/LMF5LPgJ5R0dGXRs0tO0iLhAJBAMLmpplDQ2NqYg"
    "3+9rHTxyAiGc1o6ustkl7Z1duOzY4MfMwjxc/ejhQEKf7D8MG4JK9C2NZnNqit90sDZHIIjAR/TH1qxcAkM0e1ZRqGZgAJcvWRA2"
    "gwquWui8saXVH/1QxCvi4wKxx3asglMHp/FiW0eKJhmXOCSN/hjsUtC8MwH7EywjGvS5zevZMuwiDm/d6mXsR7jf0TK/acUtpupU"
    "ncvlwoFh5wKBICcr4+DRik3rVo552vw3NcR48MNxBuAawJWAF+sXbblftAjw4JibAjFhCDJ4y5OSCHkLrmMYqy6dHq4mrrPKqtO4"
    "f8OkQACqRCXEABGWXkogDZkh4MFmaF+6aC5MQUFuNiuVUEsIO4aow849B6AEKBk1eTmZwdn2UrTJQbe2t9fqDkSGwpCIx5qoFJ1D"
    "TbIqtKajSwcTlJWZBi/0yLHKRfPnwGDuPVgumX35ylaHeIBwudkCTPGxilOwgcGgKH4vmzAb/VvoDcYqNiYaphs/Fr8LLiWcTMRa"
    "gruC7BuaW9GxxDlMiIuNkkphKmFXz9RdiI+P63c4zGYL4rewqMHuIttjBJ/sOwLPliF4LsKTp2rh121au5I1ROqNq3GfPlN3HqYJ"
    "akT8MybQ42KB3nBxs+WLbZ3paSlwShn/XVwSasfgYSKmkqLx2z2ENHAhhn5jaMcSV/+R4ydj5fIw13FE2KGR4hn5kBBMNBMwsKz7"
    "x+rfYumDnVm9cklkYG+LF5RBMKwI4y9FSlmCgVM42OrkJPZXtLV3NbW0JiYq5CFhEkRW2DknoElYRcgSQR1IFzcsOAWQFsob1iyH"
    "9iDd+qaLiNbAwlutftsO4+b2eHGEZy804piLCvLCflF8nJwhAtCEMATBJQ3NbfTEDEFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmC"
    "Y0iEBMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQCAmCY0iEBMExJEKC4BgSIUFwDImQIDiGREgQHEMiJAiOIRESBMeQ"
    "CAmCY0iEBMExJEKC4BgSIUFwDImQIDiGREgQHOOfEKahuY0hCIIj/g8AAP//VPsjywAAAAZJREFUAwCFN6ufYII1hQAAAABJRU5E"
    "rkJggg=="
)


if __name__ == "__main__":
    main()
