import pandas as pd

def load_dataset(path):
    df = pd.read_csv(path)
    return list(zip(df['question'], df['expected_answer']))