#!/usr/bin/env python3

import argparse
import json
import urllib.request
import urllib.parse
from datetime import datetime
from typing import List, Dict, Optional
import sys

class NFLScheduleCLI:
    def __init__(self):
        self.base_url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl"
        
    def fetch_schedule(self, year: Optional[int] = None) -> Dict:
        """Fetch NFL schedule data from ESPN API"""
        if year is None:
            year = datetime.now().year
            
        url = f"{self.base_url}/scoreboard"
        params = {
            'seasontype': 2,  # Regular season
            'year': year,
            'limit': 1000
        }
        
        query_string = urllib.parse.urlencode(params)
        full_url = f"{url}?{query_string}"
        
        try:
            with urllib.request.urlopen(full_url) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            print(f"Error fetching schedule: {e}")
            return {}
    
    def get_full_season_schedule(self, year: Optional[int] = None) -> List[Dict]:
        """Get the full season schedule by week"""
        if year is None:
            year = datetime.now().year
            
        all_games = []
        
        # Get schedule for weeks 1-18 (regular season)
        for week in range(1, 19):
            url = f"{self.base_url}/scoreboard"
            params = {
                'seasontype': 2,  # Regular season
                'year': year,
                'week': week
            }
            
            query_string = urllib.parse.urlencode(params)
            full_url = f"{url}?{query_string}"
            
            try:
                with urllib.request.urlopen(full_url) as response:
                    data = json.loads(response.read().decode())
                    
                    if 'events' in data:
                        for event in data['events']:
                            game_info = self.parse_game(event, week)
                            if game_info:
                                all_games.append(game_info)
                                
            except Exception as e:
                print(f"Error fetching week {week}: {e}")
                continue
                
        return all_games
    
    def parse_game(self, event: Dict, week: int) -> Optional[Dict]:
        """Parse individual game data"""
        try:
            competitions = event.get('competitions', [])
            if not competitions:
                return None
                
            competition = competitions[0]
            competitors = competition.get('competitors', [])
            
            if len(competitors) != 2:
                return None
                
            # Get teams
            away_team = next((c for c in competitors if c.get('homeAway') == 'away'), None)
            home_team = next((c for c in competitors if c.get('homeAway') == 'home'), None)
            
            if not away_team or not home_team:
                return None
            
            # Parse date
            date_str = event.get('date', '')
            date_obj = datetime.fromisoformat(date_str.replace('Z', '+00:00')) if date_str else None
            
            return {
                'week': week,
                'date': date_obj.strftime('%Y-%m-%d %H:%M') if date_obj else 'TBD',
                'away_team': {
                    'name': away_team.get('team', {}).get('displayName', ''),
                    'abbreviation': away_team.get('team', {}).get('abbreviation', ''),
                    'score': away_team.get('score', 0) if competition.get('status', {}).get('type', {}).get('completed') else None
                },
                'home_team': {
                    'name': home_team.get('team', {}).get('displayName', ''),
                    'abbreviation': home_team.get('team', {}).get('abbreviation', ''),
                    'score': home_team.get('score', 0) if competition.get('status', {}).get('type', {}).get('completed') else None
                },
                'status': competition.get('status', {}).get('type', {}).get('description', 'Scheduled'),
                'venue': competition.get('venue', {}).get('fullName', 'TBD')
            }
            
        except Exception as e:
            print(f"Error parsing game: {e}")
            return None
    
    def filter_by_week(self, games: List[Dict], week: int) -> List[Dict]:
        """Filter games by week number"""
        return [game for game in games if game.get('week') == week]
    
    def filter_by_team(self, games: List[Dict], team: str) -> List[Dict]:
        """Filter games by team (name or abbreviation)"""
        team_lower = team.lower()
        filtered_games = []
        
        for game in games:
            away = game.get('away_team', {})
            home = game.get('home_team', {})
            
            if (team_lower in away.get('name', '').lower() or
                team_lower in away.get('abbreviation', '').lower() or
                team_lower in home.get('name', '').lower() or
                team_lower in home.get('abbreviation', '').lower()):
                filtered_games.append(game)
                
        return filtered_games
    
    def display_games(self, games: List[Dict]):
        """Display games in a formatted table"""
        if not games:
            print("No games found matching your criteria.")
            return
            
        print(f"\n{'Week':<6} {'Date':<17} {'Away Team':<20} {'Home Team':<20} {'Status':<15} {'Venue':<30}")
        print("-" * 120)
        
        for game in sorted(games, key=lambda x: (x.get('week', 0), x.get('date', ''))):
            week = game.get('week', 'N/A')
            date = game.get('date', 'TBD')
            
            away = game.get('away_team', {})
            home = game.get('home_team', {})
            
            away_display = f"{away.get('abbreviation', 'TBD')}"
            home_display = f"{home.get('abbreviation', 'TBD')}"
            
            # Add scores if available
            if away.get('score') is not None and home.get('score') is not None:
                away_display += f" ({away.get('score')})"
                home_display += f" ({home.get('score')})"
            
            status = game.get('status', 'Scheduled')
            venue = game.get('venue', 'TBD')
            
            # Truncate venue if too long
            if len(venue) > 28:
                venue = venue[:25] + "..."
            
            print(f"{week:<6} {date:<17} {away_display:<20} {home_display:<20} {status:<15} {venue:<30}")
    
    def list_teams(self):
        """Display list of NFL teams"""
        teams = [
            "Arizona Cardinals (ARI)", "Atlanta Falcons (ATL)", "Baltimore Ravens (BAL)",
            "Buffalo Bills (BUF)", "Carolina Panthers (CAR)", "Chicago Bears (CHI)",
            "Cincinnati Bengals (CIN)", "Cleveland Browns (CLE)", "Dallas Cowboys (DAL)",
            "Denver Broncos (DEN)", "Detroit Lions (DET)", "Green Bay Packers (GB)",
            "Houston Texans (HOU)", "Indianapolis Colts (IND)", "Jacksonville Jaguars (JAX)",
            "Kansas City Chiefs (KC)", "Las Vegas Raiders (LV)", "Los Angeles Chargers (LAC)",
            "Los Angeles Rams (LAR)", "Miami Dolphins (MIA)", "Minnesota Vikings (MIN)",
            "New England Patriots (NE)", "New Orleans Saints (NO)", "New York Giants (NYG)",
            "New York Jets (NYJ)", "Philadelphia Eagles (PHI)", "Pittsburgh Steelers (PIT)",
            "San Francisco 49ers (SF)", "Seattle Seahawks (SEA)", "Tampa Bay Buccaneers (TB)",
            "Tennessee Titans (TEN)", "Washington Commanders (WSH)"
        ]
        
        print("\nNFL Teams:")
        print("-" * 40)
        for i, team in enumerate(teams, 1):
            print(f"{i:2}. {team}")

def main():
    parser = argparse.ArgumentParser(description="NFL Schedule CLI - View NFL games by week or team")
    parser.add_argument('--week', '-w', type=int, metavar='N', 
                       help='Show games for specific week (1-18)')
    parser.add_argument('--team', '-t', type=str, metavar='TEAM',
                       help='Show games for specific team (name or abbreviation)')
    parser.add_argument('--year', '-y', type=int, metavar='YEAR',
                       help='Year for the season (default: current year)')
    parser.add_argument('--list-teams', '-l', action='store_true',
                       help='List all NFL teams')
    
    args = parser.parse_args()
    
    cli = NFLScheduleCLI()
    
    if args.list_teams:
        cli.list_teams()
        return
    
    print("Fetching NFL schedule data...")
    games = cli.get_full_season_schedule(args.year)
    
    if not games:
        print("No schedule data available.")
        return
    
    # Apply filters
    if args.week:
        if args.week < 1 or args.week > 18:
            print("Week must be between 1 and 18")
            return
        games = cli.filter_by_week(games, args.week)
        print(f"\nGames for Week {args.week}:")
    
    if args.team:
        games = cli.filter_by_team(games, args.team)
        print(f"\nGames for {args.team}:")
    
    if not args.week and not args.team:
        print(f"\nFull NFL Schedule ({args.year or datetime.now().year}):")
    
    cli.display_games(games)

if __name__ == "__main__":
    main()