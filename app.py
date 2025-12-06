# app.py (updated)
import dash
from dash import html, dcc, Input, Output, State
import json
import random
import dash_bootstrap_components as dbc

# Load JSON data
with open("data/facts.json") as f:
    facts = json.load(f)

with open("data/planets.json") as f:
    planets_data = json.load(f)

with open("data/quiz_data.json") as f:
    quiz_data = json.load(f)

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])

app.layout = html.Div([
    html.H1("🌌 Planetary Discoveries Dashboard", style={"textAlign": "center", "marginTop": "30px"}),

    dcc.Tabs(id="tabs", value="search", children=[
        dcc.Tab(label="🔍 Search Facts", value="search"),
        dcc.Tab(label="🪐 Planet Explorer", value="explorer"),
        dcc.Tab(label="🧠 Space Quiz", value="quiz")
    ]),

    html.Div(id="tab-content", style={"padding": "30px"})
])

@app.callback(Output("tab-content", "children"), [Input("tabs", "value")])
def render_content(tab):
    if tab == "search":
        return html.Div([
            html.Div([
                dcc.Input(id="planet-input", type="text", placeholder="Enter a celestial object...", 
                          style={"width": "60%", "padding": "10px", "fontSize": "18px"}),
                html.Button("Search", id="search-button", n_clicks=0, 
                            style={"padding": "10px", "marginLeft": "10px", "fontSize": "16px"})
            ], style={"textAlign": "center", "marginBottom": "30px"}),

            html.Div(id="search-result")
        ])

    elif tab == "explorer":
        return html.Div([
            html.Div([
                html.Div([
                    html.Img(src=planet["image"], style={"width": "200px", "height": "200px", "objectFit": "cover", "borderRadius": "10px"}),
                    html.H3(planet["name"]),
                    html.P(planet["description"]),
                    html.A("🔗 More Info", href=f"https://en.wikipedia.org/wiki/{planet['name']}", target="_blank")
                ], style={"width": "250px", "padding": "15px", "margin": "10px", "border": "1px solid #555", "borderRadius": "15px", "textAlign": "center"})
                for planet in planets_data
            ], style={"display": "flex", "flexWrap": "wrap", "justifyContent": "center"})
        ])

    elif tab == "quiz":
        question = random.choice(quiz_data)
        return html.Div([
            html.H3(id="quiz-question", children=question["question"], style={"textAlign": "center"}),
            html.Div([
                dcc.Input(id="quiz-answer", type="text", placeholder="Your answer...", style={"padding": "10px", "fontSize": "16px"}),
                html.Button("Submit", id="submit-answer", n_clicks=0, style={"padding": "10px", "marginLeft": "10px"})
            ], style={"textAlign": "center", "marginBottom": "20px"}),
            html.Div(id="quiz-feedback", style={"textAlign": "center", "fontSize": "20px", "color": "yellow"}),
            html.Div(id="correct-answer", style={"textAlign": "center", "marginTop": "10px"}),
            dcc.Store(id="current-question", data=question)
        ])

@app.callback(
    Output("search-result", "children"),
    [Input("search-button", "n_clicks")],
    [State("planet-input", "value")]
)
def update_search(n_clicks, value):
    if n_clicks > 0 and value:
        name = value.strip().capitalize()
        if name in facts:
            return html.Div([
                html.Img(src=facts[name]["image"], style={"width": "300px", "borderRadius": "10px", "marginBottom": "15px"}),
                html.P(facts[name]["info"], style={"fontSize": "18px"})
            ], style={"textAlign": "center"})
        else:
            return html.Div("No information found.", style={"color": "red", "textAlign": "center"})

@app.callback(
    [Output("quiz-feedback", "children"), Output("correct-answer", "children"), Output("current-question", "data"), Output("quiz-question", "children"), Output("quiz-answer", "value")],
    [Input("submit-answer", "n_clicks")],
    [State("quiz-answer", "value"), State("current-question", "data")]
)
def check_answer(n_clicks, user_answer, question):
    if n_clicks > 0:
        if user_answer and user_answer.strip().lower() == question["answer"].strip().lower():
            feedback = "✅ Correct!"
        else:
            feedback = "❌ Wrong!"
        next_q = random.choice([q for q in quiz_data if q != question])
        return feedback, f"Correct Answer: {question['answer']}", next_q, next_q["question"], ""
    return "", "", question, question["question"], ""

if __name__ == "__main__":
    app.run(debug=True)
