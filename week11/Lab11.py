import io
import os
import glob
import pandas as pd
import numpy as np
import requests
import urllib3

DATA_URL = (
    "https://data.moenv.gov.tw/api/v2/aqx_p_488"
    "?api_key=b7df779e-71a6-4148-8379-5afbd441d803"
    "&limit=1000&sort=datacreationdate%20desc&format=CSV"
)


def load_data():
    """載入空氣品質觀測資料 CSV 檔（優先讀取同資料夾內的 CSV，若無則從連結下載）。"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_csv = os.path.join(base_dir, "aqx_p_488.csv")

    if os.path.exists(default_csv):
        df = pd.read_csv(default_csv, encoding="utf-8-sig")
    else:
        csv_files = sorted(glob.glob(os.path.join(base_dir, "*.csv")))
        if csv_files:
            df = pd.read_csv(csv_files[0], encoding="utf-8-sig")
        else:
            try:
                resp = requests.get(DATA_URL, timeout=15)
            except requests.exceptions.SSLError:
                urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
                resp = requests.get(DATA_URL, timeout=15, verify=False)
            resp.encoding = "utf-8-sig"
            text = resp.text.strip()
            if "每日呼叫API的次數" in text or "," not in text.splitlines()[0]:
                raise RuntimeError(
                    f"無法從 API 下載 CSV（伺服器回傳：{text}）。\n"
                    f"請手動下載資料檔後放到 {base_dir} 並命名為 aqx_p_488.csv，再按執行。"
                )
            df = pd.read_csv(io.StringIO(text))

    df.columns = df.columns.str.strip().str.lower()

    pm25_col = "pm2.5_conc" if "pm2.5_conc" in df.columns else "pm2.5"
    required_cols = {"sitename", "county", "aqi", pm25_col, "datacreationdate"}
    if not required_cols.issubset(df.columns):
        raise ValueError(
            "CSV 欄位格式不符，請確認檔案包含 sitename, county, aqi, pm2.5 (或 pm2.5_conc), datacreationdate。"
        )

    df["aqi"] = pd.to_numeric(df["aqi"], errors="coerce")
    df["pm2.5_value"] = pd.to_numeric(df[pm25_col], errors="coerce")
    return df


def aqi_statistics(df):
    """功能 1：全資料 AQI 統計。"""
    aqi_values = df["aqi"].dropna().to_numpy()
    print(f"平均 AQI: {np.mean(aqi_values):.1f}")
    print(f"最高 AQI: {np.max(aqi_values):.1f}")
    print(f"最低 AQI: {np.min(aqi_values):.1f}")
    print(f"AQI 標準差: {np.std(aqi_values):.1f}")


def pm25_statistics(df):
    """功能 2：全資料 PM2.5 統計。"""
    pm25_values = df["pm2.5_value"].dropna().to_numpy()
    print(f"平均 PM2.5: {np.mean(pm25_values):.1f}")
    print(f"最高 PM2.5: {np.max(pm25_values):.1f}")
    print(f"最低 PM2.5: {np.min(pm25_values):.1f}")
    print(f"PM2.5 標準差: {np.std(pm25_values):.1f}")


def county_aqi_ranking(df):
    """功能 3：縣市平均 AQI 排名（由大到小排序）。"""
    county_avg = (
        df.groupby("county")["aqi"]
        .mean()
        .dropna()
        .sort_values(ascending=False)
    )
    for county, avg_aqi in county_avg.items():
        print(f"{county}:{avg_aqi:.1f}")


def county_max_aqi(df):
    """功能 4：找出每個縣市 AQI 最高的一筆資料。"""
    valid_df = df.dropna(subset=["county", "aqi"])
    max_indices = valid_df.groupby("county")["aqi"].idxmax()
    max_rows = valid_df.loc[max_indices]

    for _, row in max_rows.iterrows():
        print(f"{row['county']} {row['sitename']} {row['aqi']:.1f} {row['datacreationdate']}")


def main():
    df = load_data()

    while True:
        try:
            user_input = input("請輸入功能(1-4):").strip()
        except EOFError:
            break

        try:
            choice = int(user_input)
        except ValueError:
            print("Error")
            continue

        if choice == 1:
            aqi_statistics(df)
        elif choice == 2:
            pm25_statistics(df)
        elif choice == 3:
            county_aqi_ranking(df)
        elif choice == 4:
            county_max_aqi(df)
        else:
            print("Error")


if __name__ == "__main__":
    main()
