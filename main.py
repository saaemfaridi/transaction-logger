import src.tracker as tracker
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
FILEPATH=BASE_DIR / "data" / "earnings.txt"
SAVEPATH=BASE_DIR / "data" / "filtered_data.txt"
tracker = tracker.FinanceTracker(FILEPATH)
data = tracker.read_earnings()
total, avg = tracker.total_avg_earnings(data)
print(f'Total Earnings: {total}\nAverage Earnings: {avg}')