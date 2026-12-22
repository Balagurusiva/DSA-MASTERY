"""Small Altair chart helpers with a consistent, accessible style.

Colour by job:
  * single series            → blue (slot 1)
  * up to three series       → fixed categorical order blue, orange, aqua (never cycled)
  * magnitude (heat map)     → one-hue blue ramp, light → dark
Every chart has tooltips; multi-series charts have a legend.
"""
from __future__ import annotations

import altair as alt
import pandas as pd

SERIES = ["#257de0", "#f47230", "#00b894"]   # categorical slots 1–3
SEQ_BLUE = ["#e3effc", "#a9cdf5", "#5fa2ec", "#257de0", "#16589f"]
AXIS = {"labelColor": "#666666", "titleColor": "#666666", "gridColor": "#ececec", "domainColor": "#cccccc"}


def _style(chart: alt.Chart, height: int) -> alt.Chart:
    return (chart.properties(height=height)
            .configure_axis(**AXIS, labelFontSize=11, titleFontSize=11)
            .configure_view(strokeWidth=0)
            .configure_legend(labelColor="#191919", titleColor="#666666", orient="top"))


def bar(df: pd.DataFrame, category: str, value: str, horizontal: bool = True, height: int = 260,
        value_title: str | None = None, sort: str | list | None = "-x") -> alt.Chart:
    tip = [alt.Tooltip(category), alt.Tooltip(value, title=value_title or value)]
    if horizontal:
        enc = dict(y=alt.Y(category, sort=sort, title=None),
                   x=alt.X(value, title=value_title or value))
    else:
        enc = dict(x=alt.X(category, sort=sort if sort != "-x" else None, title=None),
                   y=alt.Y(value, title=value_title or value))
    chart = alt.Chart(df).mark_bar(color=SERIES[0], cornerRadiusEnd=4, size=14).encode(**enc, tooltip=tip)
    return _style(chart, height)


def grouped_lines(df: pd.DataFrame, x: str, series: list[str], height: int = 260, x_title: str | None = None,
                  y_title: str = "count", names: dict | None = None) -> alt.Chart:
    """Up to three series on ONE axis (same unit)."""
    names = names or {}
    x_field = x.split(":")[0]
    long = df.melt(id_vars=[x_field], value_vars=series, var_name="series", value_name="value")
    long["series"] = long["series"].map(lambda s: names.get(s, s))
    domain = [names.get(s, s) for s in series][:3]
    chart = alt.Chart(long).mark_line(point=alt.OverlayMarkDef(size=60, filled=True), strokeWidth=2).encode(
        x=alt.X(x, title=x_title),
        y=alt.Y("value:Q", title=y_title),
        color=alt.Color("series:N", scale=alt.Scale(domain=domain, range=SERIES[:len(domain)]), title=None),
        tooltip=[alt.Tooltip(x, title=x_title or x), alt.Tooltip("series:N", title="Series"),
                 alt.Tooltip("value:Q", title=y_title)],
    )
    return _style(chart, height)


def line(df: pd.DataFrame, x: str, y: str, height: int = 220, x_title: str | None = None,
         y_title: str | None = None, y_domain: tuple | None = None) -> alt.Chart:
    yenc = alt.Y(y, title=y_title or y, scale=alt.Scale(domain=list(y_domain)) if y_domain else alt.Undefined)
    chart = alt.Chart(df).mark_line(color=SERIES[0], strokeWidth=2,
                                    point=alt.OverlayMarkDef(size=60, filled=True, color=SERIES[0])).encode(
        x=alt.X(x, title=x_title), y=yenc, tooltip=[alt.Tooltip(x, title=x_title or x),
                                                    alt.Tooltip(y, title=y_title or y)])
    return _style(chart, height)


def activity_heatmap(df: pd.DataFrame, value: str = "minutes", height: int = 150) -> alt.Chart:
    """GitHub-style calendar: weeks × weekday, one-hue blue ramp."""
    d = df.copy()
    d["date"] = pd.to_datetime(d["date"])
    d["weekday"] = d["date"].dt.day_name().str[:3]
    d["week"] = d["date"] - pd.to_timedelta(d["date"].dt.day_of_week, unit="D")
    chart = alt.Chart(d).mark_rect(cornerRadius=2, stroke="#ffffff", strokeWidth=2).encode(
        x=alt.X("week:T", title=None, axis=alt.Axis(format="%d %b", labelAngle=0, tickCount=6)),
        y=alt.Y("weekday:N", sort=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], title=None),
        color=alt.Color(f"{value}:Q", scale=alt.Scale(range=SEQ_BLUE), title=value,
                        legend=alt.Legend(orient="right")),
        tooltip=[alt.Tooltip("date:T", format="%a %d %b %Y"), alt.Tooltip(f"{value}:Q"),
                 alt.Tooltip("attempted:Q", title="problems"), alt.Tooltip("revisions:Q")],
    )
    return _style(chart, height)


def stacked_difficulty(rows: list[dict], height: int = 160) -> alt.Chart:
    """Solved vs remaining per difficulty: two segments, blue = solved, light gray = remaining."""
    data = []
    for diff, r in rows:
        data.append({"difficulty": diff, "part": "Solved", "n": r["solved"], "order": 0})
        data.append({"difficulty": diff, "part": "Remaining", "n": r["total"] - r["solved"], "order": 1})
    df = pd.DataFrame(data)
    chart = alt.Chart(df).mark_bar(size=18, stroke="#ffffff", strokeWidth=2).encode(
        y=alt.Y("difficulty:N", sort=["Easy", "Medium", "Hard"], title=None),
        x=alt.X("n:Q", stack="zero", title="problems"),
        color=alt.Color("part:N", scale=alt.Scale(domain=["Solved", "Remaining"], range=[SERIES[0], "#d9d9d9"]),
                        title=None),
        order=alt.Order("order:Q"),
        tooltip=["difficulty:N", "part:N", "n:Q"],
    )
    return _style(chart, height)
