import plotly.graph_objects as go
import plotly.express as px

# Create figure
fig = go.Figure()

# Define positions for flowchart elements
# Data Sources (top row) - 7 boxes
data_sources = [
    {"name": "Orders Data", "x": 0.5, "y": 0.9},
    {"name": "Delivery Perf", "x": 1.5, "y": 0.9},
    {"name": "Routes & Dist", "x": 2.5, "y": 0.9},
    {"name": "Vehicle Fleet", "x": 3.5, "y": 0.9},
    {"name": "Warehouse Inv", "x": 4.5, "y": 0.9},
    {"name": "Customer Feed", "x": 5.5, "y": 0.9},
    {"name": "Cost Breakdown", "x": 6.5, "y": 0.9}
]

# Data Integration Layer
integration = {"name": "Data Integration", "x": 3.5, "y": 0.7}

# Carbon Calculation Engine
carbon_calc = {"name": "Carbon Calc Engine<br>• Fuel: 2.68kg/L<br>• Dist: 0.062kg/t-km", "x": 3.5, "y": 0.55}

# Analytics & ML Models
analytics = {"name": "Analytics & ML<br>• Emission analysis<br>• Pattern recog<br>• Predict model", "x": 3.5, "y": 0.4}

# Recommendation Engine
recommend = {"name": "Recommend Engine<br>• Customer recs<br>• Ops optimize<br>• Strategic plan", "x": 3.5, "y": 0.25}

# Output Layer (bottom row) - 3 boxes
outputs = [
    {"name": "Streamlit Dash", "x": 2.5, "y": 0.1},
    {"name": "Reports & Analytics", "x": 3.5, "y": 0.1},
    {"name": "API Integration", "x": 4.5, "y": 0.1}
]

# Box dimensions
box_width = 0.8
box_height = 0.08

# Colors - using green tones for sustainability theme
colors = {
    "data_sources": "#2E8B57",  # Sea green
    "integration": "#5D878F",   # Cyan
    "carbon": "#1FB8CD",        # Strong cyan
    "analytics": "#2E8B57",     # Sea green
    "recommend": "#5D878F",     # Cyan
    "outputs": "#D2BA4C"        # Moderate yellow
}

# Add data source boxes
for i, source in enumerate(data_sources):
    fig.add_shape(
        type="rect",
        x0=source["x"] - box_width/2, y0=source["y"] - box_height/2,
        x1=source["x"] + box_width/2, y1=source["y"] + box_height/2,
        line=dict(color="white", width=2),
        fillcolor=colors["data_sources"]
    )
    fig.add_annotation(
        x=source["x"], y=source["y"],
        text=f"<b>{source['name']}</b>",
        showarrow=False,
        font=dict(color="white", size=10),
        align="center"
    )

# Add integration layer box
fig.add_shape(
    type="rect",
    x0=integration["x"] - box_width/2, y0=integration["y"] - box_height/2,
    x1=integration["x"] + box_width/2, y1=integration["y"] + box_height/2,
    line=dict(color="white", width=2),
    fillcolor=colors["integration"]
)
fig.add_annotation(
    x=integration["x"], y=integration["y"],
    text=f"<b>{integration['name']}</b>",
    showarrow=False,
    font=dict(color="white", size=11),
    align="center"
)

# Add carbon calculation box
fig.add_shape(
    type="rect",
    x0=carbon_calc["x"] - box_width/2, y0=carbon_calc["y"] - box_height/2,
    x1=carbon_calc["x"] + box_width/2, y1=carbon_calc["y"] + box_height/2,
    line=dict(color="white", width=2),
    fillcolor=colors["carbon"]
)
fig.add_annotation(
    x=carbon_calc["x"], y=carbon_calc["y"],
    text=f"<b>{carbon_calc['name']}</b>",
    showarrow=False,
    font=dict(color="white", size=9),
    align="center"
)

# Add analytics box
fig.add_shape(
    type="rect",
    x0=analytics["x"] - box_width/2, y0=analytics["y"] - box_height/2,
    x1=analytics["x"] + box_width/2, y1=analytics["y"] + box_height/2,
    line=dict(color="white", width=2),
    fillcolor=colors["analytics"]
)
fig.add_annotation(
    x=analytics["x"], y=analytics["y"],
    text=f"<b>{analytics['name']}</b>",
    showarrow=False,
    font=dict(color="white", size=9),
    align="center"
)

# Add recommendation box
fig.add_shape(
    type="rect",
    x0=recommend["x"] - box_width/2, y0=recommend["y"] - box_height/2,
    x1=recommend["x"] + box_width/2, y1=recommend["y"] + box_height/2,
    line=dict(color="white", width=2),
    fillcolor=colors["recommend"]
)
fig.add_annotation(
    x=recommend["x"], y=recommend["y"],
    text=f"<b>{recommend['name']}</b>",
    showarrow=False,
    font=dict(color="white", size=9),
    align="center"
)

# Add output boxes
for i, output in enumerate(outputs):
    fig.add_shape(
        type="rect",
        x0=output["x"] - box_width/2, y0=output["y"] - box_height/2,
        x1=output["x"] + box_width/2, y1=output["y"] + box_height/2,
        line=dict(color="white", width=2),
        fillcolor=colors["outputs"]
    )
    fig.add_annotation(
        x=output["x"], y=output["y"],
        text=f"<b>{output['name']}</b>",
        showarrow=False,
        font=dict(color="white", size=10),
        align="center"
    )

# Add arrows for data flow
# From data sources to integration
for source in data_sources:
    fig.add_annotation(
        x=integration["x"], y=integration["y"] + box_height/2,
        ax=source["x"], ay=source["y"] - box_height/2,
        arrowcolor="#333333",
        arrowsize=1,
        arrowwidth=2,
        arrowhead=2,
        showarrow=True,
        text=""
    )

# From integration to carbon calc
fig.add_annotation(
    x=carbon_calc["x"], y=carbon_calc["y"] + box_height/2,
    ax=integration["x"], ay=integration["y"] - box_height/2,
    arrowcolor="#333333",
    arrowsize=1.5,
    arrowwidth=3,
    arrowhead=2,
    showarrow=True,
    text=""
)

# From carbon calc to analytics
fig.add_annotation(
    x=analytics["x"], y=analytics["y"] + box_height/2,
    ax=carbon_calc["x"], ay=carbon_calc["y"] - box_height/2,
    arrowcolor="#333333",
    arrowsize=1.5,
    arrowwidth=3,
    arrowhead=2,
    showarrow=True,
    text=""
)

# From analytics to recommendation
fig.add_annotation(
    x=recommend["x"], y=recommend["y"] + box_height/2,
    ax=analytics["x"], ay=analytics["y"] - box_height/2,
    arrowcolor="#333333",
    arrowsize=1.5,
    arrowwidth=3,
    arrowhead=2,
    showarrow=True,
    text=""
)

# From recommendation to outputs
for output in outputs:
    fig.add_annotation(
        x=output["x"], y=output["y"] + box_height/2,
        ax=recommend["x"], ay=recommend["y"] - box_height/2,
        arrowcolor="#333333",
        arrowsize=1.5,
        arrowwidth=3,
        arrowhead=2,
        showarrow=True,
        text=""
    )

# Update layout
fig.update_layout(
    title="NexGen Logistics Sustain Tracker",
    showlegend=False,
    xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-0.2, 7.2]),
    yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)'
)

# Save both PNG and SVG
fig.write_image("sustainability_tracker_flowchart.png")
fig.write_image("sustainability_tracker_flowchart.svg", format="svg")

print("Flowchart created successfully!")