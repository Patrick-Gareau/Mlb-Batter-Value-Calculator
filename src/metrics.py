import pandas as pd
import numpy as np

def calculate_batting_average(df):
    
    df["ba"] = df["h"] / df["ab"]
    df["ba"] = df["ba"].fillna(0)  # handle division by zero
    return df

def calculate_obp(df): # on base percentage
    
    df["obp"] = (df["h"] + df["bb"] + df["hbp"]) / (df["ab"] + df["bb"] + df["hbp"] + df["sf"])
    df["obp"] = df["obp"].fillna(0)
    return df

def calculate_slg(df): # slugging (power hitting)
    
    df["slg"] = (df["h"] + df["double"] + 2*df["triple"] + 3*df["hr"]) / df["ab"].replace(0, np.nan)
    df["slg"] = df["slg"].fillna(0)
    return df

def calculate_ops(df): # ops
    
    df["ops"] = df["obp"] + df["slg"]
    df["ops"] = df["ops"].fillna(0)
    return df

def calculate_iso(df): # isolated power
    
    df["iso"] = df["slg"] - df["ba"]
    df["iso"] = df["iso"].fillna(0)
    return df
    
def calculate_bb_rate(df): # walk rate
    
    df["bb_rate"] = df["bb"] / (df["ab"] + df["bb"])
    df["bb_rate"] = df["bb_rate"].fillna(0)
    return df

def calculate_so_rate(df): # strikeout rate
    
    df["so_rate"] = df["so"] / df["ab"]
    df["so_rate"] = df["so_rate"].fillna(0)
    return df

def calculate_babip(df): # batting average on balls in play

    df["babip"] = (df["h"] - df["hr"]) / (df["ab"] - df["so"] - df["hr"] + df["sf"])
    df["babip"] = df["babip"].fillna(0)
    return df

def calculate_value_score(df):
    
    df = df[df["salary"] > 0] # filter out players with no salary
    df = df[df["ab"] >= 50] # filter out players with less than 50 AB's (mostly pitchers)
    
    df["value_score"] = (df["ops"] + df["iso"] + df["bb_rate"] - df["so_rate"] + df["babip"]) / np.log(df["salary"])
    df["value_score"] = df["value_score"].fillna(0)
    df = df[df["value_score"] != np.inf]   # remove infinite values
    df = df[df["value_score"] != -np.inf]  # remove negative infinite values
    return df

def label_players(df):
    
    mean = df[df["value_score"] > 0]["value_score"].mean()
    std = df[df["value_score"] > 0]["value_score"].std()

    df["label"] = "Fair"
    df.loc[df["value_score"] > mean + std, "label"] = "Undervalued"
    df.loc[df["value_score"] < mean - std, "label"] = "Overpaid"
    
    return df
    

def run_all_metrics(df):
    df = calculate_batting_average(df)
    df = calculate_obp(df)
    df = calculate_slg(df)
    df = calculate_ops(df)
    df = calculate_iso(df)
    df = calculate_bb_rate(df)
    df = calculate_so_rate(df)
    df = calculate_babip(df)
    df = calculate_value_score(df)
    df = label_players(df)
    return df



if __name__ == "__main__":
    
    import sys
    sys.path.append("src")
    from loader import load_data
    
    df = load_data()
    df = run_all_metrics(df)
    print(df[["name", "year", "salary", "ops", "value_score", "label"]].head(10))
    print("\nLabel counts:")
    print(df["label"].value_counts())
