# NFL Schedule CLI

A command-line tool to view the NFL schedule for the entire season with filtering options by week or team.

## Features

- Fetch the complete NFL regular season schedule
- Filter games by specific week (1-18)
- Filter games by team (name or abbreviation)
- Display results in a clean, formatted table
- Show game scores for completed games
- List all NFL teams with abbreviations

## Installation

### Quick Install
1. Make sure you have Python 3.6+ installed
2. Run the installation script:
   ```bash
   ./install.sh
   ```

### Manual Install
1. Make sure you have Python 3.6+ installed
2. Make the script executable:
   ```bash
   chmod +x nfl_schedule.py
   ```

No external dependencies are required - the script uses Python's built-in libraries.

## Usage

### View entire season schedule
```bash
python nfl_schedule.py
```

### View games for a specific week
```bash
python nfl_schedule.py --week 5
python nfl_schedule.py -w 5
```

### View games for a specific team
```bash
python nfl_schedule.py --team "Dallas Cowboys"
python nfl_schedule.py --team "Cowboys"
python nfl_schedule.py --team "DAL"
python nfl_schedule.py -t "DAL"
```

### Combine filters (team games in specific week)
```bash
python nfl_schedule.py --week 5 --team "DAL"
```

### View games for a different year
```bash
python nfl_schedule.py --year 2023
python nfl_schedule.py -y 2023
```

### List all NFL teams
```bash
python nfl_schedule.py --list-teams
python nfl_schedule.py -l
```

## Command Line Options

- `--week, -w`: Show games for specific week (1-18)
- `--team, -t`: Show games for specific team (name or abbreviation)
- `--year, -y`: Year for the season (default: current year)
- `--list-teams, -l`: List all NFL teams with abbreviations
- `--help, -h`: Show help message

## Examples

```bash
# Show all games for Week 1
python nfl_schedule.py -w 1

# Show all Dallas Cowboys games
python nfl_schedule.py -t Cowboys

# Show Patriots games in Week 8
python nfl_schedule.py -w 8 -t Patriots

# Show 2023 season schedule
python nfl_schedule.py -y 2023

# List all teams
python nfl_schedule.py -l
```

## Output Format

The schedule is displayed in a table with the following columns:
- **Week**: NFL week number (1-18)
- **Date**: Game date and time
- **Away Team**: Away team abbreviation (with score if completed)
- **Home Team**: Home team abbreviation (with score if completed)
- **Status**: Game status (Scheduled, Final, etc.)
- **Venue**: Stadium where the game is played

## Data Source

This tool uses the ESPN API to fetch NFL schedule data. The data includes:
- Regular season games (weeks 1-18)
- Game dates and times
- Team information
- Scores for completed games
- Venue information

## Notes

- The tool fetches data for the regular season only (not preseason or playoffs)
- Week numbers range from 1 to 18
- Team names can be searched using full names, partial names, or abbreviations
- Scores are only shown for completed games