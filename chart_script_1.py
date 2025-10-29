import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Create the data
data = [
    {"Strategy": "Vehicle Fleet Optimization", "Savings_tonnes": 11.5, "Reduction_pct": 15, "Difficulty": "Medium"},
    {"Strategy": "Route Optimization", "Savings_tonnes": 7.7, "Reduction_pct": 10, "Difficulty": "Easy"},
    {"Strategy": "Modal Shift to Rail/Electric", "Savings_tonnes": 9.2, "Reduction_pct": 20, "Difficulty": "Hard"},
    {"Strategy": "Load Consolidation", "Savings_tonnes": 11.5, "Reduction_pct": 15, "Difficulty": "Medium"}
]

df = pd.DataFrame(data)

# Better abbreviation of strategy names within 15 character limit while maintaining clarity
df['Strategy_short'] = df['Strategy'].map({
    'Vehicle Fleet Optimization': 'Fleet Upgrade',
    'Route Optimization': 'Route Planning', 
    'Modal Shift to Rail/Electric': 'Rail/Electric',
    'Load Consolidation': 'Load Grouping'
})

# Sort by savings amount for better visualization
df = df.sort_values('Savings_tonnes')

# Define color mapping for difficulty levels
color_map = {
    'Easy': '#2E8B57',    # Sea green
    'Medium': '#D2BA4C',  # Moderate yellow
    'Hard': '#DB4545'     # Bright red
}

# Create horizontal bar chart using plotly express for proper legend handling
fig = px.bar(
    df, 
    x='Savings_tonnes', 
    y='Strategy_short',
    color='Difficulty',
    color_discrete_map=color_map,
    orientation='h',
    category_orders={'Difficulty': ['Easy', 'Medium', 'Hard']}
)

# Add percentage labels inside bars
for i, row in df.iterrows():
    fig.add_annotation(
        x=row['Savings_tonnes'] / 2,
        y=row['Strategy_short'],
        text=f"{row['Reduction_pct']}%",
        showarrow=False,
        font=dict(color='white', size=12, family='Arial Black'),
        xanchor='center',
        yanchor='middle'
    )

# Update layout
fig.update_layout(
    title='Carbon Reduction Potential by Strategy',
    xaxis_title='CO₂ Savings (t)',
    yaxis_title='Strategy',
    legend=dict(
        orientation='v', 
        yanchor='top', 
        y=1, 
        xanchor='left', 
        x=1.02,
        title='Difficulty'
    ),
    xaxis=dict(range=[0, max(df['Savings_tonnes']) * 1.15])
)

# Update traces for better appearance
fig.update_traces(cliponaxis=False)

# Save as both PNG and SVG
fig.write_image('carbon_reduction_chart.png')
fig.write_image('carbon_reduction_chart.svg', format='svg')

print("Final updated chart saved successfully!")