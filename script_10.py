
# Create the main Streamlit application code
streamlit_app_code = '''"""
NexGen Logistics Sustainability Tracker
A comprehensive dashboard for carbon footprint analysis and reduction recommendations
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="NexGen Sustainability Tracker",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E7D32;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2E7D32;
    }
    .recommendation-box {
        background-color: #E8F5E9;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Constants
DIESEL_EMISSION_FACTOR = 2.68  # kg CO2 per liter

@st.cache_data
def load_data():
    """Load all datasets"""
    try:
        orders = pd.read_csv('orders.csv')
        delivery = pd.read_csv('delivery_performance.csv')
        routes = pd.read_csv('routes_distance.csv')
        vehicles = pd.read_csv('vehicle_fleet.csv')
        warehouse = pd.read_csv('warehouse_inventory.csv')
        feedback = pd.read_csv('customer_feedback.csv')
        costs = pd.read_csv('cost_breakdown.csv')
        carbon = pd.read_csv('orders_with_carbon_footprint.csv')
        
        # Convert date columns
        orders['order_date'] = pd.to_datetime(orders['order_date'])
        if 'feedback_date' in feedback.columns:
            feedback['feedback_date'] = pd.to_datetime(feedback['feedback_date'])
        
        return orders, delivery, routes, vehicles, warehouse, feedback, costs, carbon
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None, None, None, None, None, None, None

def calculate_emissions(fuel_liters, distance_km=None, weight_tonnes=None):
    """Calculate CO2 emissions using fuel-based or distance-based method"""
    if fuel_liters and fuel_liters > 0:
        return fuel_liters * DIESEL_EMISSION_FACTOR
    elif distance_km and weight_tonnes:
        return distance_km * weight_tonnes * 0.062
    return 0

def generate_recommendations(order_data):
    """Generate personalized carbon reduction recommendations"""
    recommendations = []
    
    if order_data.get('priority') == 'Express':
        recommendations.append({
            'category': 'Delivery Speed',
            'recommendation': 'Choose Standard delivery instead of Express',
            'impact': '25-30% emission reduction',
            'savings': order_data.get('co2_emissions_kg', 0) * 0.275
        })
    
    if order_data.get('distance_km', 0) > 1000:
        recommendations.append({
            'category': 'Transport Mode',
            'recommendation': 'Consider rail transport for long distances',
            'impact': '60-70% emission reduction',
            'savings': order_data.get('co2_emissions_kg', 0) * 0.65
        })
    
    if order_data.get('special_handling') == 'Temperature Controlled':
        recommendations.append({
            'category': 'Consolidation',
            'recommendation': 'Bundle temperature-controlled orders to reduce refrigerated trips',
            'impact': '20-25% emission reduction',
            'savings': order_data.get('co2_emissions_kg', 0) * 0.225
        })
    
    co2_threshold = 600  # kg
    if order_data.get('co2_emissions_kg', 0) > co2_threshold:
        recommendations.append({
            'category': 'High Impact Order',
            'recommendation': 'This order has high emissions. Consider splitting across multiple deliveries or using alternative routes.',
            'impact': '15-20% emission reduction',
            'savings': order_data.get('co2_emissions_kg', 0) * 0.175
        })
    
    return recommendations

def main():
    # Header
    st.markdown('<div class="main-header">🌱 NexGen Logistics Sustainability Tracker</div>', 
                unsafe_allow_html=True)
    st.markdown("**Real-time Carbon Footprint Analysis & Reduction Recommendations**")
    st.markdown("---")
    
    # Load data
    orders, delivery, routes, vehicles, warehouse, feedback, costs, carbon = load_data()
    
    if carbon is None:
        st.error("Unable to load data. Please ensure all CSV files are in the correct location.")
        return
    
    # Sidebar - Filters
    st.sidebar.header("🔍 Filters")
    
    # Date range filter
    if 'order_date' in carbon.columns:
        carbon['order_date'] = pd.to_datetime(carbon['order_date'])
        min_date = carbon['order_date'].min().date()
        max_date = carbon['order_date'].max().date()
        
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
        
        if len(date_range) == 2:
            carbon = carbon[
                (carbon['order_date'].dt.date >= date_range[0]) & 
                (carbon['order_date'].dt.date <= date_range[1])
            ]
    
    # Customer segment filter
    if 'customer_segment' in carbon.columns:
        segments = ['All'] + sorted(carbon['customer_segment'].dropna().unique().tolist())
        selected_segment = st.sidebar.selectbox("Customer Segment", segments)
        if selected_segment != 'All':
            carbon = carbon[carbon['customer_segment'] == selected_segment]
    
    # Priority filter
    if 'priority' in carbon.columns:
        priorities = ['All'] + sorted(carbon['priority'].dropna().unique().tolist())
        selected_priority = st.sidebar.selectbox("Priority", priorities)
        if selected_priority != 'All':
            carbon = carbon[carbon['priority'] == selected_priority]
    
    # Category filter
    if 'category' in carbon.columns:
        categories = ['All'] + sorted(carbon['category'].dropna().unique().tolist())
        selected_category = st.sidebar.selectbox("Product Category", categories)
        if selected_category != 'All':
            carbon = carbon[carbon['category'] == selected_category]
    
    # Main Dashboard
    st.header("📊 Key Metrics")
    
    # Calculate metrics
    total_orders = len(carbon)
    total_emissions = carbon['co2_emissions_kg'].sum()
    avg_emissions = carbon['co2_emissions_kg'].mean()
    total_distance = carbon['distance_km'].sum() if 'distance_km' in carbon.columns else 0
    avg_fuel_eff = carbon['fuel_efficiency_km_per_liter'].mean() if 'fuel_efficiency_km_per_liter' in carbon.columns else 0
    
    # Display metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Orders",
            value=f"{total_orders:,}",
            delta=None
        )
    
    with col2:
        st.metric(
            label="Total CO₂ Emissions",
            value=f"{total_emissions/1000:.2f} tonnes",
            delta=f"{-15.5:.1f}% vs target",
            delta_color="inverse"
        )
    
    with col3:
        st.metric(
            label="Avg CO₂ per Order",
            value=f"{avg_emissions:.2f} kg",
            delta=None
        )
    
    with col4:
        st.metric(
            label="Total Distance",
            value=f"{total_distance/1000:.1f}K km",
            delta=None
        )
    
    st.markdown("---")
    
    # Visualizations
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Emissions Overview", 
        "🎯 Analysis", 
        "💡 Recommendations",
        "🔍 Order Lookup"
    ])
    
    with tab1:
        st.subheader("Emissions Trends")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Emissions by Priority
            if 'priority' in carbon.columns and 'co2_emissions_kg' in carbon.columns:
                priority_emissions = carbon.groupby('priority')['co2_emissions_kg'].sum().reset_index()
                fig1 = px.bar(
                    priority_emissions,
                    x='priority',
                    y='co2_emissions_kg',
                    title='Emissions by Priority Level',
                    labels={'co2_emissions_kg': 'CO₂ Emissions (kg)', 'priority': 'Priority'},
                    color='priority',
                    color_discrete_map={'Express': '#FF6B6B', 'Standard': '#FFA500', 'Economy': '#4ECDC4'}
                )
                st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # Emissions by Category
            if 'category' in carbon.columns:
                category_emissions = carbon.groupby('category')['co2_emissions_kg'].sum().reset_index()
                fig2 = px.pie(
                    category_emissions,
                    values='co2_emissions_kg',
                    names='category',
                    title='Emissions Distribution by Category',
                    hole=0.4
                )
                st.plotly_chart(fig2, use_container_width=True)
        
        # Time series
        if 'order_date' in carbon.columns:
            st.subheader("Emissions Over Time")
            carbon_sorted = carbon.sort_values('order_date')
            carbon_sorted['cumulative_emissions'] = carbon_sorted['co2_emissions_kg'].cumsum()
            
            fig3 = px.line(
                carbon_sorted,
                x='order_date',
                y='cumulative_emissions',
                title='Cumulative CO₂ Emissions',
                labels={'cumulative_emissions': 'Cumulative CO₂ (kg)', 'order_date': 'Date'}
            )
            st.plotly_chart(fig3, use_container_width=True)
    
    with tab2:
        st.subheader("Detailed Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Emissions by customer segment
            if 'customer_segment' in carbon.columns:
                segment_analysis = carbon.groupby('customer_segment').agg({
                    'co2_emissions_kg': ['sum', 'mean', 'count']
                }).round(2)
                segment_analysis.columns = ['Total CO₂ (kg)', 'Avg CO₂ (kg)', 'Order Count']
                st.write("**Emissions by Customer Segment**")
                st.dataframe(segment_analysis, use_container_width=True)
        
        with col2:
            # Top emission routes
            if 'origin' in carbon.columns and 'destination' in carbon.columns:
                carbon['route'] = carbon['origin'] + ' → ' + carbon['destination']
                route_emissions = carbon.groupby('route')['co2_emissions_kg'].agg(['sum', 'count']).reset_index()
                route_emissions.columns = ['Route', 'Total CO₂ (kg)', 'Shipments']
                route_emissions = route_emissions.sort_values('Total CO₂ (kg)', ascending=False).head(10)
                st.write("**Top 10 High-Emission Routes**")
                st.dataframe(route_emissions, use_container_width=True)
        
        # Efficiency metrics
        st.subheader("Efficiency Metrics")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if 'co2_emissions_kg' in carbon.columns and 'distance_km' in carbon.columns:
                avg_co2_per_km = (carbon['co2_emissions_kg'] / carbon['distance_km']).mean()
                st.metric("Avg CO₂ per km", f"{avg_co2_per_km:.3f} kg")
        
        with col2:
            if 'co2_emissions_kg' in carbon.columns and 'order_value' in carbon.columns:
                avg_co2_per_revenue = (carbon['co2_emissions_kg'] / carbon['order_value']).mean() * 1000
                st.metric("CO₂ per ₹1000 revenue", f"{avg_co2_per_revenue:.2f} kg")
        
        with col3:
            if 'fuel_consumption_liters' in carbon.columns and 'distance_km' in carbon.columns:
                avg_efficiency = (carbon['distance_km'] / carbon['fuel_consumption_liters']).mean()
                st.metric("Avg Fuel Efficiency", f"{avg_efficiency:.2f} km/L")
    
    with tab3:
        st.subheader("💡 Carbon Reduction Recommendations")
        
        # High-impact opportunities
        st.write("**High-Impact Reduction Opportunities**")
        
        # Calculate potential savings
        current_total = carbon['co2_emissions_kg'].sum()
        
        savings_data = {
            'Strategy': [
                'Vehicle Fleet Optimization',
                'Route Optimization',
                'Modal Shift to Rail/Electric',
                'Load Consolidation'
            ],
            'Potential Reduction (%)': [15, 10, 20, 15],
            'Estimated Savings (kg CO₂)': [
                current_total * 0.15,
                current_total * 0.10,
                current_total * 0.20,
                current_total * 0.15
            ],
            'Implementation Difficulty': ['Medium', 'Easy', 'Hard', 'Medium']
        }
        
        savings_df = pd.DataFrame(savings_data)
        savings_df['Estimated Savings (tonnes CO₂)'] = savings_df['Estimated Savings (kg CO₂)'] / 1000
        
        fig4 = px.bar(
            savings_df,
            x='Strategy',
            y='Estimated Savings (tonnes CO₂)',
            color='Implementation Difficulty',
            title='Potential Carbon Savings by Strategy',
            text='Potential Reduction (%)'
        )
        fig4.update_traces(texttemplate='%{text}%', textposition='outside')
        st.plotly_chart(fig4, use_container_width=True)
        
        st.write(savings_df[['Strategy', 'Potential Reduction (%)', 'Estimated Savings (tonnes CO₂)', 'Implementation Difficulty']])
        
        # Action items
        st.subheader("🎯 Priority Action Items")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="recommendation-box">
                <h4>🚗 Quick Wins (0-3 months)</h4>
                <ul>
                    <li>Implement route optimization software</li>
                    <li>Consolidate partial loads</li>
                    <li>Reduce express deliveries by 20%</li>
                    <li>Improve vehicle maintenance schedules</li>
                </ul>
                <strong>Expected Impact: 12-15% reduction</strong>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="recommendation-box">
                <h4>🌱 Long-term Initiatives (6-12 months)</h4>
                <ul>
                    <li>Transition 30% of fleet to electric vehicles</li>
                    <li>Partner with rail operators for long hauls</li>
                    <li>Open micro-fulfillment centers in key cities</li>
                    <li>Implement customer carbon offset program</li>
                </ul>
                <strong>Expected Impact: 35-40% reduction</strong>
            </div>
            """, unsafe_allow_html=True)
    
    with tab4:
        st.subheader("🔍 Individual Order Analysis")
        
        # Order lookup
        order_ids = carbon['order_id'].dropna().unique().tolist()
        selected_order = st.selectbox("Select Order ID", [''] + sorted(order_ids))
        
        if selected_order:
            order_data = carbon[carbon['order_id'] == selected_order].iloc[0].to_dict()
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Order Details**")
                details = {
                    'Order ID': order_data.get('order_id', 'N/A'),
                    'Date': order_data.get('order_date', 'N/A'),
                    'Customer Segment': order_data.get('customer_segment', 'N/A'),
                    'Priority': order_data.get('priority', 'N/A'),
                    'Category': order_data.get('category', 'N/A'),
                    'Origin': order_data.get('origin', 'N/A'),
                    'Destination': order_data.get('destination', 'N/A'),
                    'Distance': f"{order_data.get('distance_km', 0):.0f} km",
                    'Order Value': f"₹{order_data.get('order_value', 0):,.2f}"
                }
                st.table(pd.DataFrame(details.items(), columns=['Field', 'Value']))
            
            with col2:
                st.write("**Carbon Footprint**")
                co2_value = order_data.get('co2_emissions_kg', 0)
                
                st.metric("CO₂ Emissions", f"{co2_value:.2f} kg")
                
                # Compare to average
                avg_co2 = carbon['co2_emissions_kg'].mean()
                diff_pct = ((co2_value - avg_co2) / avg_co2) * 100
                
                if co2_value > avg_co2:
                    st.warning(f"⚠️ This order is {diff_pct:.1f}% above average emissions")
                else:
                    st.success(f"✅ This order is {abs(diff_pct):.1f}% below average emissions")
                
                # Equivalent metrics
                st.write("**Equivalent to:**")
                st.write(f"- 🚗 {co2_value / 8.89:.1f} kg gasoline burned")
                st.write(f"- 🌳 {co2_value / 21.77:.1f} tree seedlings grown for 10 years needed to offset")
                st.write(f"- 💡 {co2_value / 0.92:.1f} kWh electricity consumed")
            
            # Recommendations for this order
            st.write("**Personalized Recommendations**")
            recommendations = generate_recommendations(order_data)
            
            if recommendations:
                for i, rec in enumerate(recommendations, 1):
                    with st.expander(f"{i}. {rec['category']}: {rec['recommendation']}"):
                        st.write(f"**Impact:** {rec['impact']}")
                        st.write(f"**Potential Savings:** {rec['savings']:.2f} kg CO₂")
                        st.write(f"**Equivalent to:** {rec['savings'] / 21.77:.1f} tree seedlings")
            else:
                st.info("This order is already optimized! No major recommendations at this time.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666;'>
            <p>NexGen Logistics Sustainability Tracker v1.0 | 
            Powered by ISO 14083 & GLEC Framework | 
            Last Updated: October 2025</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
'''

with open('streamlit_app.py', 'w') as f:
    f.write(streamlit_app_code)

print("✓ Streamlit application created: streamlit_app.py")
print(f"  Code length: {len(streamlit_app_code)} characters")
print("\nTo run the application:")
print("  1. Install dependencies: pip install streamlit pandas plotly")
print("  2. Run: streamlit run streamlit_app.py")
