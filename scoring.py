from dataclasses import dataclass

@dataclass
class ScoreBreakdown:
    data_quality: int
    form: int
    home_away: int
    goals_profile: int
    schedule_context: int

    @property
    def total(self) -> int:
        return sum((self.data_quality, self.form, self.home_away,
                    self.goals_profile, self.schedule_context))

def score_match(match: dict) -> ScoreBreakdown:
    # Conservative V1 baseline. Missing evidence earns no points.
    # This intentionally does not invent form, injuries, odds, or live stats.
    home = match.get("homeTeam", {})
    away = match.get("awayTeam", {})
    has_teams = bool(home.get("name") and away.get("name"))
    has_date = bool(match.get("utcDate"))
    data_quality = 20 if has_teams and has_date else 0
    return ScoreBreakdown(
        data_quality=data_quality,
        form=0,
        home_away=0,
        goals_profile=0,
        schedule_context=0,
    )

def decision(score: ScoreBreakdown) -> str:
    # Until validated historical features and market odds are connected,
    # the safe default is PASS.
    return "PASS"
