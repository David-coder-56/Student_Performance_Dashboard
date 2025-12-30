import dash
import os
from dash import html, dcc, Input, Output
import pandas as pd
import plotly.express as px


df = pd.read_csv("StudentsPerformance.csv")


app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.title = "Student Performance Dashboard"


app.layout = html.Div(

    style={
        "fontFamily": "Inter, sans-serif",
        "backgroundColor": "#f5f7fb",
        "minHeight": "100vh",
        "padding": "30px"
    },

    children=[

       
        html.Div(
            style={
                "backgroundColor": "#ffffff",
                "borderRadius": "16px",
                "padding": "40px",
                "boxShadow": "0 15px 40px rgba(0,0,0,0.08)",
                "marginBottom": "40px",
                "display": "flex",
                "alignItems": "center",
                "gap": "30px"
            },
            children=[

          
                html.Div(
                    style={"flex": "2"},
                    children=[
                        html.H1(
    "Cyber Hybrid",
    style={
        "margin": "0",
        "fontWeight": "700",
        "letterSpacing": "0.5px"
    }
)
,
                        html.Img(
                            src="/assets/Cyber Hybrid Logo.png", 
                            style={"height": "60px", "marginBottom": "20px", "borderRadius": "50px"}
                        ),

                        html.H1(
                            "Student Performance Dashboard",
                            style={"marginBottom": "10px"}
                        ),

                        html.P(
                            """
                            This interactive dashboard analyzes student academic
                            performance using Mathematics, Reading, and Writing scores.
                            It enables comparison across gender and subjects while
                            highlighting trends through visual analytics.
                            """,
                            style={"fontSize": "16px", "lineHeight": "1.7"}
                        ),

                        html.P(
                            """
                            This project demonstrates data cleaning, visualization,
                            and dashboard design skills using Python, Pandas, Plotly,
                            and Dash. It is suitable for educational research, NGOs,
                            and policy-driven analysis.
                            """,
                            style={"fontSize": "15px", "color": "#555"}
                        ),
                    ]
                ),

             
                html.Div(
                    style={"flex": "1", "textAlign": "center"},
                    children=[
                        html.Img(
                            src="assets/student_img.jpg",
                            style={
                                "width": "100%",
                                "maxWidth": "280px",
                                "borderRadius": "16px"
                            }
                        )
                    ]
                )
            ]
        ),

      
       
      
        html.Div(
            style={
                "backgroundColor": "#ffffff",
                "borderRadius": "16px",
                "padding": "30px",
                "boxShadow": "0 10px 30px rgba(0,0,0,0.08)"
            },
            children=[

                dcc.Tabs(
                    id="tabs",
                    value="tab-overview",
                    children=[
                        dcc.Tab(label="Overview", value="tab-overview"),
                        dcc.Tab(label="Gender Comparison", value="tab-gender"),
                        dcc.Tab(label="Subject Comparison", value="tab-subject"),
                        dcc.Tab(label="Score Distribution", value="tab-distribution")
                    ]
                ),

                html.Div(id="tabs-content", style={"paddingTop": "30px"})
            ]
        )
    ]
)


@app.callback(
    Output("tabs-content", "children"),
    Input("tabs", "value")
)
def render_tabs(tab):

 
    if tab == "tab-overview":
        fig = px.pie(
            df,
            names="gender",
            hole=0.4,
            title="Student Distribution by Gender"
        )

        return html.Div([
            html.P(
                "This chart shows the proportion of male and female students "
                "in the dataset. Gender distribution provides context for "
                "performance comparisons.",
                style={"marginBottom": "15px"}
            ),
            dcc.Graph(figure=fig)
        ])


    elif tab == "tab-gender":
        return html.Div([

            html.Label("Select Gender:"),
            dcc.Dropdown(
                id="gender-dropdown",
                options=[
                    {"label": g.title(), "value": g}
                    for g in df["gender"].unique()
                ],
                value=["female", "male"],
                multi=True,
                style={"width": "50%", "marginBottom": "20px"}
            ),

            dcc.Graph(id="gender-bar-chart")
        ])

  
    elif tab == "tab-subject":
        fig = px.box(
            df,
            y=["math score", "reading score", "writing score"],
            points="all",
            title="Score Comparison Across Subjects"
        )

        return dcc.Graph(figure=fig)

 
    elif tab == "tab-distribution":
        return html.Div([

            html.Label("Select Subject:"),
            dcc.Dropdown(
                id="score-dropdown",
                options=[
                    {"label": "Math", "value": "math score"},
                    {"label": "Reading", "value": "reading score"},
                    {"label": "Writing", "value": "writing score"}
                ],
                value="math score",
                style={"width": "50%", "marginBottom": "20px"}
            ),

            dcc.Graph(id="score-histogram")
        ])



@app.callback(
    Output("gender-bar-chart", "figure"),
    Input("gender-dropdown", "value")
)
def update_gender_chart(selected_genders):

    filtered = df[df["gender"].isin(selected_genders)]

    grouped = (
        filtered
        .groupby("gender")[["math score", "reading score", "writing score"]]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        grouped,
        x="gender",
        y=["math score", "reading score", "writing score"],
        barmode="group",
        title="Average Scores by Gender"
    )

    return fig



@app.callback(
    Output("score-histogram", "figure"),
    Input("score-dropdown", "value")
)
def update_histogram(score):

    fig = px.histogram(
        df,
        x=score,
        nbins=15,
        title=f"{score.title()} Distribution"
    )

    return fig



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8050))  
    app.run_server(host="0.0.0.0", port=port, debug=True)