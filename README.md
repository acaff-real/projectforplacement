# NexGen Logistics Sustainability Tracker

A comprehensive carbon footprint analysis and reduction recommendation system for logistics operations.

## 🌟 Features

- **Real-time Carbon Footprint Tracking**: Monitor CO₂ emissions across all shipments
- **Multi-dimensional Analysis**: Analyze by customer segment, priority, category, and routes
- **Personalized Recommendations**: Get actionable suggestions for emission reduction
- **ISO 14083 & GLEC Compliant**: Uses internationally recognized methodologies
- **Interactive Dashboard**: Built with Streamlit for easy visualization
- **Scenario Modeling**: Evaluate potential impact of different reduction strategies

## 📊 Methodology

### Carbon Calculation Methods

**Primary Method - Fuel-Based (Most Accurate):**
```
CO₂ Emissions = Fuel Consumed (liters) × 2.68 kg CO₂/liter
```

**Secondary Method - Distance-Based:**
```
CO₂ Emissions = Distance (km) × Weight (tonnes) × 0.062 kg CO₂/tonne-km
```

### Standards Compliance
- GHG Protocol Corporate Standard
- ISO 14083:2023 (Transport Chain Operations)
- GLEC Framework v3.1
- IPCC Emission Factors

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd nexgen-sustainability-tracker

# Install dependencies
pip install -r requirements.txt
```

### 2. Data Setup

Ensure the following CSV files are in the project directory:
- `orders.csv` (200 records)
- `delivery_performance.csv` (150 records)
- `routes_distance.csv` (150 records)
- `vehicle_fleet.csv` (50 records)
- `warehouse_inventory.csv` (35 records)
- `customer_feedback.csv` (83 records)
- `cost_breakdown.csv` (150 records)

Sample datasets are included for testing.

### 3. Run the Application

```bash
streamlit run streamlit_app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
nexgen-sustainability-tracker/
│
├── streamlit_app.py                      # Main dashboard application
├── requirements.txt                      # Python dependencies
├── sustainability_tracker_methodology.txt # Detailed methodology
│
├── Data Files (CSV):
│   ├── orders.csv
│   ├── delivery_performance.csv
│   ├── routes_distance.csv
│   ├── vehicle_fleet.csv
│   ├── warehouse_inventory.csv
│   ├── customer_feedback.csv
│   ├── cost_breakdown.csv
│   └── orders_with_carbon_footprint.csv  # Generated
│
└── README.md                             # This file
```

## 💡 Dashboard Features

### 1. Key Metrics Dashboard
- Total orders and emissions
- Average CO₂ per order
- Total distance covered
- Real-time KPI tracking

### 2. Emissions Overview
- Emissions by priority level (Express/Standard/Economy)
- Emissions distribution by product category
- Time series analysis
- Cumulative emissions tracking

### 3. Detailed Analysis
- Customer segment analysis
- High-emission route identification
- Efficiency metrics (CO₂/km, CO₂/revenue, fuel efficiency)
- Comparative benchmarking

### 4. Recommendations Engine
- 4 strategic reduction approaches
- Potential savings calculator
- Quick wins vs. long-term initiatives
- Implementation difficulty assessment

### 5. Order-Level Analysis
- Individual order carbon footprint
- Comparison to average
- Personalized recommendations
- Equivalent metrics (trees, electricity, gasoline)

## 🎯 Carbon Reduction Strategies

### Strategy 1: Vehicle Fleet Optimization (15-25% reduction)
- Replace older vehicles
- Transition to electric/hybrid
- Regular maintenance

### Strategy 2: Route Optimization (10-15% reduction)
- AI-powered routing
- Minimize empty running
- Consolidate shipments

### Strategy 3: Modal Shift (20-40% reduction)
- Road to rail for long distances
- Electric vehicles for last-mile
- Intermodal transport

### Strategy 4: Load Consolidation (15-20% reduction)
- Improve load factors
- Optimize packaging
- Smart warehousing

## 📈 Expected Impact

**Combined Potential: 52% emission reduction**

- 40+ tonnes CO₂ savings annually
- Equivalent to 1,000+ trees
- ₹8-12 lakh cost savings from fuel efficiency
- Improved customer satisfaction

## 🔧 Customization

### Adding New Data Sources

Modify the `load_data()` function in `streamlit_app.py`:

```python
@st.cache_data
def load_data():
    # Add your custom data sources here
    new_data = pd.read_csv('your_data.csv')
    return existing_data, new_data
```

### Custom Emission Factors

Update emission factors in the constants section:

```python
DIESEL_EMISSION_FACTOR = 2.68  # kg CO2/liter
PETROL_EMISSION_FACTOR = 2.31  # kg CO2/liter
DISTANCE_EMISSION_FACTOR = 0.062  # kg CO2/tonne-km
```

### Adding New Recommendation Rules

Extend the `generate_recommendations()` function:

```python
def generate_recommendations(order_data):
    recommendations = []

    # Add your custom rules here
    if order_data.get('your_condition'):
        recommendations.append({
            'category': 'Your Category',
            'recommendation': 'Your recommendation',
            'impact': 'X% reduction',
            'savings': calculated_savings
        })

    return recommendations
```

## 📊 Sample Data Overview

The included sample datasets represent:
- **200 orders** across India
- **5 warehouses** (Mumbai, Delhi, Bangalore, Chennai, Kolkata)
- **50 vehicles** (vans, trucks, refrigerated units, bikes)
- **7 product categories** (Electronics, Fashion, Food & Beverage, etc.)
- **3 customer segments** (Enterprise, SMB, Individual)
- **International connections** to Singapore, Dubai, Hong Kong, Bangkok

### Key Statistics from Sample Data:
- Total CO₂ emissions: 77 tonnes
- Average per order: 513 kg
- Distance range: 100-2,500 km
- Fuel efficiency: 5-10 km/liter

## 🛠 Tech Stack

- **Backend**: Python 3.9+
- **Framework**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Altair
- **Standards**: ISO 14083, GLEC Framework, GHG Protocol

## 📝 Reporting

The system generates reports compliant with:
- ISO 14083:2023 standard
- CDP (Carbon Disclosure Project)
- ESG reporting frameworks
- Custom date ranges and filters

## 🔒 Data Privacy

- All data is processed locally
- No external data transmission
- Suitable for confidential business data
- Can be deployed on-premises

## 🚀 Future Enhancements

Potential additions:
- [ ] Machine learning for demand forecasting
- [ ] Real-time vehicle tracking integration
- [ ] Warehouse emissions (Scope 2)
- [ ] Supplier emissions (Scope 3 upstream)
- [ ] API for third-party integrations
- [ ] Mobile app
- [ ] Carbon offset marketplace integration
- [ ] Blockchain for transparency

## 📞 Support

For questions or issues:
1. Review the methodology document: `sustainability_tracker_methodology.txt`
2. Check sample data formats in CSV files
3. Refer to inline code documentation

## 📄 License

This project is developed for NexGen Logistics Pvt Ltd.

## 🙏 Acknowledgments

Built using:
- GLEC Framework (Smart Freight Centre)
- ISO 14083:2023 standard
- GHG Protocol guidelines
- IPCC emission factors

---

**Version**: 1.0  
**Last Updated**: October 2025  
**Status**: Production Ready
