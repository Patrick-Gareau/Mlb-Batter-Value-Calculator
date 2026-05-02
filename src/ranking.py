import heapq # heap data structure
import pandas as pd

def get_top_undervalued(df, n=10): # N defaults to 10

    # filter df to only "Undervalued" players
    undervalued = df[df["label"] == "Undervalued"]
    
    # Handle empty data
    if undervalued.empty:
        return pd.DataFrame()  # return empty DataFrame
    
    records = undervalued.to_dict("records")
    
    # find top n players using heap
    # lambda specifies ranking criteria, value_score in this case
    # heapq.nlargest finds the largest value in value_score
    top = heapq.nlargest(n, records, key=lambda x: x["value_score"])
    
    return pd.DataFrame(top) # return top n undervalued players

def get_top_overpaid(df, n=10):

    # filter df to only "Overpaid" players
    overpaid = df[df["label"] == "Overpaid"]
    
    if overpaid.empty:
        return pd.DataFrame()
    
    records = overpaid.to_dict("records")
    
    top = heapq.nsmallest(n, records, key=lambda x: x["value_score"])
    
    return pd.DataFrame(top)


def build_player_lookup(df):
    
    lookup_table = {} # initialize dict for table
    
    for key, row in df.iterrows():
        key = row["name"].lower()
        
        # if player not seen yet, start empty list
        if key not in lookup_table:
            lookup_table[key] = []
        lookup_table[key].append(row)  # add this season's row to their list

    return lookup_table

def lookup_player(player_lookup, name):

    key = name.lower()
    
    if key in player_lookup:
        return pd.DataFrame(player_lookup[key])
    else:
        return None