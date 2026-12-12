from dash import Dash, dcc, html, Output, Input
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd

app = Dash(__name__, external_stylesheets=[dbc.themes.SOLAR])
server = app.server

df = pd.DataFrame({
    "Subject": ["Python", "Data Science", "Machine Learning", "Web Dev", "SQL"],
    "Marks": [95, 88, 92, 85, 90],
    "Hours_Studied": [40, 35, 30, 20, 25]
})

app.layout = dbc.Container([
    html.H1("Sanghmitra's Interactive Dashboard", className="text-center my-4 text-warning"),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Live Text Preview", className="card-title"),
                    my_text := dbc.Input(value="Hello Sanghmitra!", placeholder="Type something...", className="mb-3"),
                    my_output := dcc.Markdown(children="")
                ])
            ], className="shadow")
        ], width=12, md=5, className="mb-4"),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Performance Chart", className="card-title"),
                    metric_dropdown := dcc.Dropdown(
                        options=[
                            {"label": "Marks Scored", "value": "Marks"},
                            {"label": "Hours Studied", "value": "Hours_Studied"}
                        ],
                        value="Marks",
                        clearable=False,
                        className="mb-3 text-dark"
                    ),
                    my_graph := dcc.Graph()
                ])
            ], className="shadow")
        ], width=12, md=7)
    ])
], fluid=True)

@app.callback(
    Output(my_output, 'children'),
    Input(my_text, 'value')
)
def update_text(el_texto):
    return f"**You typed:** {el_texto}"

@app.callback(
    Output(my_graph, 'figure'),
    Input(metric_dropdown, 'value')
)
def update_graph(selected_metric):
    fig = px.bar(
        df, 
        x="Subject", 
        y=selected_metric, 
        color="Subject",
        title=f"Subject-wise {selected_metric}",
        template="plotly_dark"
    )
    return fig

if __name__ == '__main__':
    app.run(debug=True)
