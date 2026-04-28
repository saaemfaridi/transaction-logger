#The Transaction Logger
import json

class FinanceTracker:
    def __init__(self, filepath):
        with open(filepath) as f:
            self.data = []
            for i in f:
                self.data.append(i.strip())

    def read_earnings(self):
        filtered_data = list()
        for i in self.data:
            line = i.split(', ')
            try:
                amount = int(line[1])
                filtered_data.append([line[0], amount])
            except ValueError:
                print(f"Skipping bad line: {line[1]} for {line[0]}!")
        return filtered_data

    def total_avg_earnings(self, data: list):
        amount = [item[1] for item in data]
        return sum(amount), sum(amount)/len(amount) if amount else 0
    
    def save_earnings(self, savepath: str, data: list):
        with open(savepath, 'w') as f:
            json.dump(data, f, indent=4)