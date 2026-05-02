# MLB Player Value Analyzer
## Patrick Gareau
## 4/29/2026

# Project Overview
- This is a mini-project for Notre Dame CSE 20289, Data Structures and Algorithms
- Using Pandas, the program loads data from the *Lahman Baseball Database* into a DataFrame, performs various statistical operations, and outputs information pertaining to a player's statistical output in relation to their salary.

## Relevant Data Structure Concepts

- The functions `get_top_undervalued` and `get_top_overpaid` both use heaps of dictionaries in order to locate the largest and smallest value scores.

- The function `build_player_lookup` uses a dictionary as a lookup table, providing quick access to players and their stats. In this case, the key is the players name, and the value is their stats in a given season.

- Almost all functions throughout the program utilize DataFrames from the Pandas library in order to organize and process baseball statistics.

## Expected Input

- Optional year between 1985 and 2016, or pressing Enter to analyze all years.
- Menu option selected by the user.
- Number of players to display for ranking results.
- Player name when using the player lookup feature.

## Expected Output

- A table of the top undervalued players.
- A table of the top overpaid players.
- Career statistics for a searched player.
- Visualizations saved in the `output/` folder.
- Timing analysis showing how long the program takes on different dataset sizes.

## Performance

- Loading and merging data is approximately O(n), where n is the number of rows being read and combined.
- Calculating metrics is O(n), since the program calculates each statistic once for each row.
- Adding or removing players from the heap is an O(log n) operation
- Dictionary lookup is O(1) after lookup table has been built.

## Space Complexity

- The main DataFrame stores the merged player data, so the space complexity is O(n).

## Use of AI Tools
- In line with the rubric, AI was used substantially throughout the creation of this project. This included brainstorming project ideas, debugging errors, reviewing code, writing and explaining unit tests, improving the Makefile, and checking the README against the rubric. AI was also used to help explain where data structures were being used in the project, especially heaps and dictionaries. I still reviewed the suggestions, tested the code, and made sure I understood the changes before including them.

## How to Run the Project
```bash
make
```

## Run Unit Tests

```bash
make test
```

## Generate Charts

```bash
make charts
```

## Clean Up Generated Files (in the output directory)

```bash
make clean
```
