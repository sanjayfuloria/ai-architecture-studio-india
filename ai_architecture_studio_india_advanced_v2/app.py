
from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Dict, List, Tuple

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="AI Architecture Studio India",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================
# Domain model
# =========================
@dataclass
class CityProfile:
    name: str
    climate: str
    heat: int
    humidity: int
    monsoon: int
    density: int
    seismic_note: str
    vernacular_note: str
    planning_note: str


CITY_PROFILES: Dict[str, CityProfile] = {
    "Hyderabad": CityProfile(
        "Hyderabad", "Hot semi-arid", 8, 4, 5, 7,
        "Check local structural and seismic detailing requirements per applicable Indian codes.",
        "Deep shading, heat control, terrace management, and hybrid contemporary-vernacular logic can work well.",
        "Rapid urban growth, apartment demand, and mixed gated/community development patterns."
    ),
    "Mumbai": CityProfile(
        "Mumbai", "Tropical wet and dry", 7, 9, 10, 10,
        "Marine exposure and wind/rain detailing are critical for durability.",
        "Shading, drainage, corrosion resistance, and serviceability matter more than spectacle.",
        "Very high density, constrained parcels, parking trade-offs, and pressure on services."
    ),
    "Delhi": CityProfile(
        "Delhi", "Composite", 9, 5, 5, 8,
        "Thermal buffering and façade performance matter across both summer and winter extremes.",
        "Courtyard reinterpretation, shaded edges, and pollution-aware ventilation strategies are valuable.",
        "Large mixed-use demand, institutional campuses, and redevelopment contexts."
    ),
    "Bengaluru": CityProfile(
        "Bengaluru", "Mild tropical savanna", 5, 6, 6, 7,
        "Moderate climate allows stronger daylight and open-space integration if glare is controlled.",
        "Campus and tech-park influences combine well with climate-responsive detailing.",
        "Office, education, and residential mixed programs remain highly relevant."
    ),
    "Jaipur": CityProfile(
        "Jaipur", "Hot semi-arid", 9, 3, 3, 6,
        "Water stress and high solar gain make passive strategies especially valuable.",
        "Stone, lime, jaali reinterpretation, courtyards, and shaded transitional spaces are contextually strong.",
        "Heritage sensitivity can affect material expression and skyline choices."
    ),
    "Kochi": CityProfile(
        "Kochi", "Tropical monsoon", 7, 9, 10, 6,
        "Moisture control, ventilation, mold resistance, and rain resilience must be designed from the outset.",
        "Sloped-roof logic, shaded verandahs, and breathable envelopes are contextually strong.",
        "Hospitality, housing, and climate-adaptive institutional work are relevant."
    ),
    "Ahmedabad": CityProfile(
        "Ahmedabad", "Hot semi-arid", 9, 4, 4, 7,
        "Extreme heat pushes envelope performance and passive cooling up the agenda.",
        "Pol-house lessons, deep recesses, thermal mass, and courtyard typologies are highly teachable.",
        "Affordable housing and heat-resilient urbanism are especially relevant."
    ),
}

BUILDING_TYPES = [
    "Affordable Housing", "Apartment Block", "Luxury Villa", "School", "College Campus Block",
    "Hospital", "Community Centre", "Mixed-Use Urban Block", "Heritage-sensitive Infill", "Transit Hub"
]

MATERIAL_OPTIONS = [
    "RCC + Brick",
    "Fly Ash Brick + RCC",
    "Precast Concrete",
    "Stone + Lime Plaster",
    "Compressed Stabilized Earth Blocks",
    "Steel + Glass",
    "Bamboo Hybrid",
]

STYLE_OPTIONS = [
    "Climate-responsive Vernacular",
    "Traditional Courtyard-based",
    "Contemporary Minimal",
    "High-density Urban Modern",
    "Institutional Functional",
    "Parametric Experimental",
]

AI_MODES = ["Conservative", "Balanced", "Experimental"]

CLIMATE_PRESETS = {
    "Hot-Dry": {"shading": 9, "ventilation": 7, "water": 7, "daylight": 7},
    "Warm-Humid": {"shading": 8, "ventilation": 9, "water": 8, "daylight": 8},
    "Composite": {"shading": 8, "ventilation": 7, "water": 6, "daylight": 7},
    "Monsoon-Intensive": {"shading": 8, "ventilation": 8, "water": 9, "daylight": 7},
}

SPACE_PROGRAM_DEFAULTS = {
    "Affordable Housing": {"builtup": 60000, "occupancy": 350},
    "Apartment Block": {"builtup": 90000, "occupancy": 500},
    "Luxury Villa": {"builtup": 6000, "occupancy": 8},
    "School": {"builtup": 40000, "occupancy": 900},
    "College Campus Block": {"builtup": 70000, "occupancy": 1500},
    "Hospital": {"builtup": 120000, "occupancy": 1200},
    "Community Centre": {"builtup": 25000, "occupancy": 600},
    "Mixed-Use Urban Block": {"builtup": 150000, "occupancy": 2200},
    "Heritage-sensitive Infill": {"builtup": 18000, "occupancy": 200},
    "Transit Hub": {"builtup": 100000, "occupancy": 3000},
}


def bounded(value: float, low: float = 0, high: float = 100) -> float:
    return max(low, min(high, value))


def normalize_weights(weights: Dict[str, float]) -> Dict[str, float]:
    total = sum(weights.values()) or 1
    return {k: v / total for k, v in weights.items()}


def score_design(
    city: CityProfile,
    building_type: str,
    material: str,
    style: str,
    ai_mode: str,
    budget_per_sqft: int,
    site_area: int,
    builtup_area: int,
    floors: int,
    occupancy: int,
    parking_ratio: float,
    shading_priority: int,
    ventilation_priority: int,
    daylight_priority: int,
    water_priority: int,
    cultural_priority: int,
    heritage_priority: int,
    weights: Dict[str, float],
):
    sustainability = 50
    cost = 50
    cultural = 50
    functionality = 50
    innovation = 50
    compliance = 50

    fs_index = builtup_area / max(site_area, 1)
    people_density = occupancy / max(builtup_area / 1000, 1)

    # City climate effects
    sustainability += (shading_priority - 5) * (1 + city.heat / 10)
    sustainability += (ventilation_priority - 5) * (1 + city.humidity / 12)
    sustainability += (water_priority - 5) * (1 + city.monsoon / 12)
    functionality += (daylight_priority - 5) * 2

    if city.density >= 8:
        functionality += 5
        compliance -= 1
        if style == "High-density Urban Modern":
            functionality += 7

    # Material effects
    if material == "Compressed Stabilized Earth Blocks":
        sustainability += 16
        cultural += 8
        innovation += 4
        if city.monsoon >= 9:
            functionality -= 6

    if material == "Stone + Lime Plaster":
        sustainability += 10
        cultural += 10
        if budget_per_sqft < 2600:
            cost -= 8

    if material == "Precast Concrete":
        cost += 10
        functionality += 8
        innovation += 3

    if material == "Steel + Glass":
        innovation += 14
        if city.heat >= 8:
            sustainability -= 12
            cost -= 7

    if material == "Fly Ash Brick + RCC":
        sustainability += 7
        cost += 5

    if material == "Bamboo Hybrid":
        sustainability += 13
        innovation += 10
        if city.monsoon >= 9:
            compliance -= 5

    # Style effects
    if style == "Climate-responsive Vernacular":
        sustainability += 13
        cultural += 15
        innovation -= 1

    if style == "Traditional Courtyard-based":
        sustainability += 10
        cultural += 16
        functionality += 5
        if floors >= 8:
            functionality -= 8

    if style == "Parametric Experimental":
        innovation += 18
        cost -= 10
        cultural -= 5

    if style == "Institutional Functional":
        functionality += 10
        compliance += 7

    # Building-type effects
    if building_type == "Affordable Housing":
        cost += 10
        if budget_per_sqft < 2400:
            cost += 6
        if material in ["Fly Ash Brick + RCC", "Precast Concrete", "RCC + Brick"]:
            cost += 8
        innovation -= 4

    if building_type in ["School", "College Campus Block", "Hospital"]:
        functionality += 10
        compliance += 10
        if daylight_priority >= 7:
            sustainability += 5
            functionality += 6

    if building_type == "Heritage-sensitive Infill":
        cultural += 14
        compliance += 4
        cultural += (heritage_priority - 5) * 3
        if style == "Parametric Experimental":
            cultural -= 10

    if building_type == "Transit Hub":
        functionality += 12
        compliance += 8
        if parking_ratio < 0.25:
            functionality -= 6

    # Budget effects
    if budget_per_sqft <= 2000:
        cost += 8
        innovation -= 7
        compliance -= 2
    elif budget_per_sqft >= 5000:
        innovation += 8
        cost -= 8

    # Basic planning and code-like sanity checks (teaching approximation only)
    if fs_index > 5.5:
        compliance -= 10
        functionality -= 6
    elif fs_index < 1.0:
        functionality -= 2

    if people_density > 40:
        functionality -= 8
        compliance -= 6

    if parking_ratio >= 0.8:
        functionality += 5
    elif parking_ratio < 0.2 and building_type in ["Apartment Block", "Mixed-Use Urban Block"]:
        functionality -= 5

    # User priorities
    cultural += (cultural_priority - 5) * 3

    # AI mode
    if ai_mode == "Conservative":
        cost += 7
        functionality += 6
        innovation -= 8
        compliance += 6
    elif ai_mode == "Balanced":
        sustainability += 4
        functionality += 4
        innovation += 4
    elif ai_mode == "Experimental":
        innovation += 14
        cost -= 8
        compliance -= 5
        cultural -= 3

    metrics = {
        "Sustainability": bounded(sustainability),
        "Cost Efficiency": bounded(cost),
        "Cultural Fit": bounded(cultural),
        "Functionality": bounded(functionality),
        "Innovation": bounded(innovation),
        "Compliance Readiness": bounded(compliance),
    }

    weights = normalize_weights(weights)
    weighted_total = round(sum(metrics[k] * weights[k] for k in metrics), 1)

    return metrics, weighted_total, {
        "fsi_estimate": round(fs_index, 2),
        "people_per_1000_sqft": round(people_density, 1),
        "parking_ratio": parking_ratio,
        "weights": weights,
    }


def make_prompt(city, building_type, material, style, ai_mode, budget_per_sqft, site_area, builtup_area, floors, occupancy, priorities):
    return f"""Act as an expert Indian architect, climate-responsive designer, and urban design critic.

Develop three design concepts for a {building_type.lower()} in {city.name}, India.
Primary material strategy: {material.lower()}.
Design language: {style.lower()}.
AI exploration mode: {ai_mode.lower()}.
Budget target: ₹{budget_per_sqft:,} per sq ft.
Site area: {site_area:,} sq ft.
Built-up area target: {builtup_area:,} sq ft.
Floors: {floors}.
Estimated occupancy: {occupancy}.

Context:
- Climate: {city.climate}
- Vernacular note: {city.vernacular_note}
- Planning note: {city.planning_note}

Priorities:
- Shading / heat control: {priorities["shading"]}/10
- Ventilation / thermal comfort: {priorities["ventilation"]}/10
- Daylight quality: {priorities["daylight"]}/10
- Water / rain resilience: {priorities["water"]}/10
- Cultural fit / Indian user expectations: {priorities["cultural"]}/10
- Heritage sensitivity: {priorities["heritage"]}/10

Please provide:
1. A concept narrative for each option
2. Massing strategy
3. Façade logic
4. Passive design strategy
5. Space-planning assumptions
6. Material feasibility in India
7. Likely cost and execution trade-offs
8. Risks, blind spots, and where an architect must overrule the AI
9. A final recommendation with justification
"""


def make_codex_prompt(project_name: str):
    return f"""You are Codex working on a Streamlit repository named {project_name}.
Objective: improve an architecture-teaching simulation for the Indian context.

Tasks:
1. Refactor scoring logic into reusable functions
2. Add unit-testable helpers for scoring and report generation
3. Improve Streamlit UX with better state management and scenario comparison
4. Keep the app fully deployable on Streamlit Community Cloud and Render
5. Do not add heavyweight dependencies unless justified
6. Preserve a clear disclaimer that this is a teaching simulation, not statutory compliance software
7. Add concise comments only where they increase maintainability

Deliverables:
- Updated app.py
- requirements.txt
- README.md
- any small deployment files required
- brief changelog in markdown
"""


def html_report(project_title: str, city: CityProfile, metrics: Dict[str, float], total: float, assumptions: Dict, narrative: str, prompt: str):
    rows = "".join(
        f"<tr><td>{k}</td><td>{v:.1f}</td></tr>" for k, v in metrics.items()
    )
    return f"""
    <html>
    <head>
        <meta charset="utf-8"/>
        <title>{project_title} - AI Architecture Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 32px; color: #222; }}
            h1, h2 {{ color: #123; }}
            table {{ border-collapse: collapse; width: 100%; margin-top: 16px; }}
            th, td {{ border: 1px solid #bbb; padding: 10px; text-align: left; }}
            .box {{ background: #f5f7fb; padding: 16px; border-radius: 8px; margin: 18px 0; }}
            code {{ white-space: pre-wrap; display: block; background: #f8f8f8; padding: 12px; border-radius: 8px; }}
        </style>
    </head>
    <body>
        <h1>{project_title}</h1>
        <div class="box">
            <strong>City:</strong> {city.name}<br/>
            <strong>Climate:</strong> {city.climate}<br/>
            <strong>Generated:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M")}
        </div>

        <h2>Overall Score</h2>
        <p><strong>{total}/100</strong></p>

        <h2>Score Table</h2>
        <table>
            <tr><th>Metric</th><th>Score</th></tr>
            {rows}
        </table>

        <h2>Planning Assumptions</h2>
        <div class="box">{json.dumps(assumptions, indent=2)}</div>

        <h2>Interpretive Narrative</h2>
        <div class="box">{narrative}</div>

        <h2>AI Prompt Used for Iteration</h2>
        <code>{prompt}</code>

        <h2>Important Disclaimer</h2>
        <p>This is an academic teaching simulation for early-stage scenario analysis. It is not statutory approval software, not a structural design engine, and not a substitute for Indian codes, local byelaws, consultant review, or professional judgment.</p>
    </body>
    </html>
    """


# =========================
# Session state
# =========================
if "saved_scenarios" not in st.session_state:
    st.session_state.saved_scenarios = []

# =========================
# Sidebar inputs
# =========================
st.sidebar.title("Studio Controls")
project_title = st.sidebar.text_input("Project title", "AI Architecture Studio Demo")
city_name = st.sidebar.selectbox("Indian city", list(CITY_PROFILES.keys()), index=0)
city = CITY_PROFILES[city_name]

building_type = st.sidebar.selectbox("Building type", BUILDING_TYPES, index=0)
defaults = SPACE_PROGRAM_DEFAULTS[building_type]

material = st.sidebar.selectbox("Primary material", MATERIAL_OPTIONS, index=1)
style = st.sidebar.selectbox("Design language", STYLE_OPTIONS, index=0)
ai_mode = st.sidebar.radio("AI exploration mode", AI_MODES, index=1)

preset_name = st.sidebar.selectbox("Climate priority preset", list(CLIMATE_PRESETS.keys()), index=0)
preset = CLIMATE_PRESETS[preset_name]

st.sidebar.subheader("Program and Scale")
site_area = st.sidebar.slider("Site area (sq ft)", 2000, 250000, 12000, 500)
builtup_area = st.sidebar.slider("Built-up area (sq ft)", 2000, 300000, defaults["builtup"], 1000)
floors = st.sidebar.slider("Floors", 1, 30, 4, 1)
occupancy = st.sidebar.slider("Occupancy", 5, 5000, defaults["occupancy"], 5)
budget_per_sqft = st.sidebar.slider("Budget per sq ft (₹)", 1200, 9000, 2800, 100)
parking_ratio = st.sidebar.slider("Parking ratio (spaces per unit-equivalent)", 0.0, 1.5, 0.4, 0.05)

st.sidebar.subheader("Design Priorities")
shading_priority = st.sidebar.slider("Shading / heat control", 1, 10, preset["shading"])
ventilation_priority = st.sidebar.slider("Ventilation / thermal comfort", 1, 10, preset["ventilation"])
daylight_priority = st.sidebar.slider("Daylight quality", 1, 10, preset["daylight"])
water_priority = st.sidebar.slider("Water / rain resilience", 1, 10, preset["water"])
cultural_priority = st.sidebar.slider("Cultural fit / Indian user expectations", 1, 10, 7)
heritage_priority = st.sidebar.slider("Heritage sensitivity", 1, 10, 5)

st.sidebar.subheader("Evaluation Weights")
w_s = st.sidebar.slider("Weight: Sustainability", 0.0, 1.0, 0.22, 0.01)
w_c = st.sidebar.slider("Weight: Cost Efficiency", 0.0, 1.0, 0.16, 0.01)
w_cf = st.sidebar.slider("Weight: Cultural Fit", 0.0, 1.0, 0.16, 0.01)
w_f = st.sidebar.slider("Weight: Functionality", 0.0, 1.0, 0.18, 0.01)
w_i = st.sidebar.slider("Weight: Innovation", 0.0, 1.0, 0.14, 0.01)
w_cr = st.sidebar.slider("Weight: Compliance Readiness", 0.0, 1.0, 0.14, 0.01)

weights = {
    "Sustainability": w_s,
    "Cost Efficiency": w_c,
    "Cultural Fit": w_cf,
    "Functionality": w_f,
    "Innovation": w_i,
    "Compliance Readiness": w_cr,
}

run = st.sidebar.button("Run Advanced Simulation", type="primary", use_container_width=True)

# =========================
# Main view
# =========================
st.title("🏛️ AI Architecture Studio — India")
st.caption("Advanced teaching simulation for architecture faculty and students. Use it for scenario analysis, critique, prompting, and comparative discussion.")

hero1, hero2, hero3, hero4 = st.columns(4)
hero1.metric("City", city.name)
hero2.metric("Climate", city.climate)
hero3.metric("Building Type", building_type)
hero4.metric("AI Mode", ai_mode)

if run or True:
    metrics, total, assumptions = score_design(
        city=city,
        building_type=building_type,
        material=material,
        style=style,
        ai_mode=ai_mode,
        budget_per_sqft=budget_per_sqft,
        site_area=site_area,
        builtup_area=builtup_area,
        floors=floors,
        occupancy=occupancy,
        parking_ratio=parking_ratio,
        shading_priority=shading_priority,
        ventilation_priority=ventilation_priority,
        daylight_priority=daylight_priority,
        water_priority=water_priority,
        cultural_priority=cultural_priority,
        heritage_priority=heritage_priority,
        weights=weights,
    )

    strongest = max(metrics, key=metrics.get)
    weakest = min(metrics, key=metrics.get)

    narrative = (
        f"This scenario scores **{total}/100**. It is strongest on **{strongest}** and weakest on **{weakest}**. "
        f"For {city.name}, the combination of **{style}** and **{material}** produces a design profile that should be treated as "
        f"an early-stage option set, not a final architectural answer. The current assumptions imply an estimated FSI-like ratio of "
        f"**{assumptions['fsi_estimate']}** and an occupancy density of **{assumptions['people_per_1000_sqft']} people per 1000 sq ft**. "
        f"This makes the scenario useful for critique around climate responsiveness, cost realism, and context-fit in India."
    )

    priorities = {
        "shading": shading_priority,
        "ventilation": ventilation_priority,
        "daylight": daylight_priority,
        "water": water_priority,
        "cultural": cultural_priority,
        "heritage": heritage_priority,
    }

    llm_prompt = make_prompt(
        city, building_type, material, style, ai_mode, budget_per_sqft, site_area,
        builtup_area, floors, occupancy, priorities
    )
    codex_prompt = make_codex_prompt(project_title)

    tabs = st.tabs(["Dashboard", "Scenario Comparison", "AI Studio", "Deploy & Host", "Teaching Notes"])

    with tabs[0]:
        top_left, top_right = st.columns([1.2, 1])

        with top_left:
            st.subheader("Interpretation")
            st.markdown(narrative)

            st.subheader("Context Notes")
            st.info(
                f"**Vernacular / climatic note:** {city.vernacular_note}\n\n"
                f"**Planning note:** {city.planning_note}\n\n"
                f"**Technical caution:** {city.seismic_note}"
            )

            assumptions_df = pd.DataFrame(
                [{"Metric": k, "Value": v} for k, v in assumptions.items() if k != "weights"]
            )
            st.subheader("Approximate Planning Assumptions")
            st.dataframe(assumptions_df, use_container_width=True)

            report_bytes = html_report(project_title, city, metrics, total, assumptions, narrative, llm_prompt).encode("utf-8")
            st.download_button(
                "Download HTML report",
                data=report_bytes,
                file_name="ai_architecture_report.html",
                mime="text/html",
            )

        with top_right:
            score_df = pd.DataFrame({"Metric": list(metrics.keys()), "Score": list(metrics.values())})
            fig = px.bar(score_df, x="Metric", y="Score", title="Design Scorecard", range_y=[0, 100])
            st.plotly_chart(fig, use_container_width=True)

            radar = px.line_polar(score_df, r="Score", theta="Metric", line_close=True, title="Radar Profile")
            st.plotly_chart(radar, use_container_width=True)

        st.subheader("Save current scenario")
        if st.button("Add current scenario to comparison table"):
            row = {
                "Scenario": f"{city.name} | {building_type} | {style}",
                "City": city.name,
                "Building": building_type,
                "Material": material,
                "Style": style,
                "AI Mode": ai_mode,
                "Overall": total,
            }
            row.update(metrics)
            st.session_state.saved_scenarios.append(row)
            st.success("Scenario added.")

    with tabs[1]:
        st.subheader("Saved Scenarios")
        if st.session_state.saved_scenarios:
            comp_df = pd.DataFrame(st.session_state.saved_scenarios)
            st.dataframe(comp_df, use_container_width=True)

            melt_df = comp_df.melt(
                id_vars=["Scenario", "City", "Building", "Material", "Style", "AI Mode", "Overall"],
                value_vars=["Sustainability", "Cost Efficiency", "Cultural Fit", "Functionality", "Innovation", "Compliance Readiness"],
                var_name="Metric",
                value_name="Score",
            )
            fig2 = px.bar(melt_df, x="Scenario", y="Score", color="Metric", barmode="group", title="Scenario Comparison")
            st.plotly_chart(fig2, use_container_width=True)

            st.download_button(
                "Download saved scenarios as CSV",
                data=comp_df.to_csv(index=False).encode("utf-8"),
                file_name="saved_scenarios.csv",
                mime="text/csv",
            )

            st.download_button(
                "Download saved scenarios as JSON",
                data=json.dumps(st.session_state.saved_scenarios, indent=2).encode("utf-8"),
                file_name="saved_scenarios.json",
                mime="application/json",
            )
        else:
            st.warning("No scenarios saved yet. Run a case and add it from the Dashboard tab.")

    with tabs[2]:
        st.subheader("Prompt for Claude / ChatGPT / Similar Tools")
        st.code(llm_prompt, language="markdown")

        st.subheader("Codex Refactor Prompt")
        st.code(codex_prompt, language="markdown")

        st.subheader("Image-generation Prompt for Architecture Visualization")
        image_prompt = f"""Create a high-quality architectural concept visualization for a {building_type.lower()} in {city.name}, India.
Design language: {style.lower()}.
Primary material cues: {material.lower()}.
Climate response should visibly include shading, ventilation logic, and realistic Indian urban/contextual conditions.
Show plausible Indian streetscape, landscape, and occupancy patterns. Avoid generic Western urban imagery."""
        st.code(image_prompt, language="markdown")

    with tabs[3]:
        st.subheader("Recommended Hosting Paths")
        st.markdown("""
**Best path for this project:** **Streamlit Community Cloud**  
This is usually the fastest and cleanest option for a Streamlit teaching app. Streamlit's official docs describe Community Cloud as its free platform for deploying and sharing Streamlit apps, with GitHub-connected deployment and a `streamlit.app` URL.

**Alternative path:** **Render**  
Render supports free web services, but its free tier is not recommended for production. Render's docs also note you can pin Python with `.python-version` or the `PYTHON_VERSION` environment variable.
        """)

        st.subheader("What is already prepared in this package")
        st.markdown("""
- `requirements.txt`
- `.python-version`
- `.streamlit/config.toml`
- `render.yaml`
- `README.md` with deployment instructions
        """)

    with tabs[4]:
        st.subheader("How to Teach with This")
        st.markdown("""
**Suggested 2-hour flow**
1. Explain what generative AI can and cannot do in architecture  
2. Run one baseline case live  
3. Change only one variable at a time: city, material, style, or budget  
4. Save 3–4 scenarios and compare them  
5. Move to Claude/Codex prompt iteration  
6. End with critique: originality, code realism, cultural fit, and liability

**Faculty angle**
- Use it to discuss pedagogy, assessment, and studio integration

**Student angle**
- Use it to demonstrate why AI outputs must be interrogated, not accepted blindly

**Critical disclaimer**
This app is not NBC approval software, not an energy model, and not a substitute for consultants.
        """)
