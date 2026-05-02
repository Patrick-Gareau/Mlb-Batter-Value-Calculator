import sys
import time
sys.path.append("src")

from loader import load_data
from metrics import run_all_metrics
from ranking import get_top_undervalued, get_top_overpaid, build_player_lookup, lookup_player
from visualize import plot_top_undervalued, plot_top_overpaid, plot_salary_vs_value, plot_player_career

def get_number_to_display():
    n = input("How many players to display? (press Enter for 10): ").strip()
    if n == "":
        return 10
    try:
        n = int(n)
        if n <= 0:
            print("Invalid number - using 10 instead")
            return 10
        return n
    except ValueError:
        print("Invalid number - using 10 instead")
        return 10

def run_timing_analysis(df):
    """Runs metric calculations on two differently sized datasets and compares execution time."""
    print("\n--- Timing Analysis ---")
    
    # Start timer for five year span analysis
    start = time.time()
    brief_df = df[df["year"] >= 2012]
    run_all_metrics(brief_df)
    end = time.time()
    print(f"5 year dataset ({len(brief_df)} players): {end - start:.3f} seconds")
    
    # Start timer for full dataset analysis
    start = time.time()
    run_all_metrics(df)
    end = time.time()
    print(f"Full dataset ({len(df)} players): {end - start:.3f} seconds")

# Prints top undervalued players to terminal
def display_undervalued(df):
    print("\n--- Top N Most Undervalued Players ---")
    n = get_number_to_display()
    
    top = get_top_undervalued(df, n=n)
    if top.empty:
        print("Not enough data - try a different year or use all years.")
        return
    top = top.reset_index(drop=True)
    top.index += 1 # Display 1 based index for list, more intuitive for user
    print(top[["name", "year", "salary", "ops", "value_score"]])
    
# Prints top overpaid players to terminal 
def display_overpaid(df):
    print("\n--- Top N Most Overpaid Players ---")
    n = get_number_to_display()
    
    top = get_top_overpaid(df, n=n)
    if top.empty:
        print("Not enough data - try a different year or use all years.")
        return
    top = top.reset_index(drop=True)
    top.index += 1
    print(top[["name", "year", "salary", "ops", "value_score"]])
    
def player_lookup(df, lookup):
    """Handles player lookup and career chart generation."""
    player_name = input("Enter a player name: ")
    result = lookup_player(lookup, player_name)
    if result is not None:
        print(result[["name", "year", "salary", "ops", "value_score"]].to_string(index=False))
        chart = input("Generate career chart? (y/n): ")
        if chart.lower() == "y":
            plot_player_career(result, player_name)
            print(f"Career chart saved to output/")
    else:
        print(f"Player '{player_name}' not found - check spelling and try again")

def generate_charts(df):
    """Generates and saves all charts to output/ folder."""
    print("Generating charts...")
    plot_top_undervalued(get_top_undervalued(df))
    plot_top_overpaid(get_top_overpaid(df))
    plot_salary_vs_value(df)
    print("Charts saved to output/")

def main():
    print("=============================")
    print("  MLB Player Value Analyzer  ")
    print("    Data from 1985 - 2016    ")
    print("=============================\n")

# Load data
    print("Loading data...")
    df = load_data()
    
    # Build full lookup before year filter
    df_full = run_all_metrics(df.copy())
    lookup = build_player_lookup(df_full)

    # Optional year filter
    year = input("Enter year to filter 1985-2016 (or press Enter for all years): ").strip()
    
    if year != "":
        # Try except block to catch invalid input (strings, chars, floats, etc)
        try:
            year = int(year)
            if year < 1985 or year > 2016:
                print("Year out of range - using all years instead")
    
            else:
                df = df[df["year"] == year]
                print(f"Filtered to {year} season")
                
        except ValueError:
            print("Invalid year - using all years instead")

    # Run metrics on filtered data
    print("Running analysis...")
    df = run_all_metrics(df)
    print("Ready!\n")
    
    while True:
        print("\n=============================")
        print("1. View top undervalued players")
        print("2. View top overpaid players")
        print("3. Look up a player")
        print("4. Generate charts")
        print("5. Run timing analysis")
        print("6. Exit")
        print("=============================")

        choice = input("Select an option: ").strip()

        if choice == "1":
            display_undervalued(df)
        elif choice == "2":
            display_overpaid(df)
        elif choice == "3":
            player_lookup(df, lookup)
        elif choice == "4":
            generate_charts(df)
        elif choice == "5":
            run_timing_analysis(load_data())
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option - please enter a number between 1 and 6")

if __name__ == "__main__":
    main()
