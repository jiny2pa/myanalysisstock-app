import os
import yfinance as yf

OUTPUT_DIR = "Data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

ASSETS = {
    "SPY": "spy_15m_60d.csv",
    "QQQ": "qqq_15m_60d.csv",
    "TLT": "tlt_15m_60d.csv",
    "237350.KS": "kospi100_15m_60d.csv",   # KODEX 코스피100
    "229200.KS": "kosdaq150_15m_60d.csv",  # KODEX 코스닥150
}


def download_15m_csv(ticker: str, filename: str, period: str = "60d") -> None:
    df = yf.download(ticker, period=period, interval="15m", progress=False)
    if df is None or df.empty:
        print(f"[경고] 데이터 없음: {ticker}")
        return

    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = df.columns.get_level_values(0)

    required_cols = [c for c in ["High", "Low", "Close"] if c in df.columns]
    if len(required_cols) < 3:
        print(f"[경고] 필수 컬럼 누락: {ticker} -> {list(df.columns)}")
        return

    df = df.dropna(subset=["High", "Low", "Close"])
    output_path = os.path.join(OUTPUT_DIR, filename)
    df.to_csv(output_path)
    print(f"[완료] {ticker} -> {output_path} ({len(df)}행)")


def main() -> None:
    for ticker, filename in ASSETS.items():
        download_15m_csv(ticker, filename, period="60d")


if __name__ == "__main__":
    main()