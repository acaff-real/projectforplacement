import plotly.graph_objects as go
import pandas as pd

# Create the data
data = [
    {"Month": "Jan 2024", "Enterprise": 1500, "SMB": 2500, "Individual": 2000},
    {"Month": "Feb 2024", "Enterprise": 1600, "SMB": 2600, "Individual": 2100},
    {"Month": "Mar 2024", "Enterprise": 1550, "SMB": 2700, "Individual": 2200},
    {"Month": "Apr 2024", "Enterprise": 1700, "SMB": 2800, "Individual": 2300},
    {"Month": "May 2024", "Enterprise": 1650, "SMB": 2750, "Individual": 2250},
    {"Month": "Jun 2024", "Enterprise": 1800, "SMB": 2900, "Individual": 2400},
    {"Month": "Jul 2024", "Enterprise": 1750, "SMB": 2850, "Individual": 2350},
    {"Month": "Aug 2024", "Enterprise": 1900, "SMB": 3000, "Individual": 2500},
    {"Month": "Sep 2024", "Enterprise": 1850, "SMB": 2950, "Individual": 2450},
    {"Month": "Oct 2024", "Enterprise": 2000, "SMB": 3100, "Individual": 2600}
]

df = pd.DataFrame(data)

# Brand colors in order
colors = ['#1FB8CD', '#DB4545', '#2E8B57']

# Create the stacked area chart
fig = go.Figure()

# Add traces for each segment
fig.add_trace(go.Scatter(
    x=df['Month'],
    y=df['Enterprise'],
    fill='tozeroy',
    mode='lines',
    name='Enterprise',
    line=dict(shape='spline', smoothing=0.3, color=colors[0]),
    fillcolor=colors[0]
))

fig.add_trace(go.Scatter(
    x=df['Month'],
    y=df['Enterprise'] + df['SMB'],
    fill='tonexty',
    mode='lines',
    name='SMB',
    line=dict(shape='spline', smoothing=0.3, color=colors[1]),
    fillcolor=colors[1]
))

fig.add_trace(go.Scatter(
    x=df['Month'],
    y=df['Enterprise'] + df['SMB'] + df['Individual'],
    fill='tonexty',
    mode='lines',
    name='Individual',
    line=dict(shape='spline', smoothing=0.3, color=colors[2]),
    fillcolor=colors[2]
))

# Update layout
fig.update_layout(
    title="Carbon Emissions Trend by Customer Segment",
    xaxis_title="Months",
    yaxis_title="CO₂ (kg)",
    legend=dict(
        orientation='h', 
        yanchor='bottom', 
        y=1.05, 
        xanchor='center', 
        x=0.5
    )
)

# Update x-axis to show abbreviated month names
fig.update_xaxes(tickangle=45)

# Save as both PNG and SVG
fig.write_image("carbon_emissions_chart.png")
fig.write_image("carbon_emissions_chart.svg", format="svg")