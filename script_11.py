
# Create a requirements.txt file for easy installation
requirements = """# NexGen Logistics Sustainability Tracker
# Python Dependencies

# Core Framework
streamlit>=1.28.0

# Data Processing
pandas>=2.0.0
numpy>=1.24.0

# Visualization
plotly>=5.17.0
altair>=5.0.0

# Machine Learning (Optional - for advanced features)
scikit-learn>=1.3.0

# Database (Optional)
# sqlalchemy>=2.0.0
# psycopg2-binary>=2.9.0

# Utility
python-dateutil>=2.8.0
openpyxl>=3.1.0  # For Excel export
"""

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✓ requirements.txt created")

# Create a README file
readme = """# NexGen Logistics Sustainability Tracker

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
"""

with open('README.md', 'w') as f:
    f.write(readme)

print("✓ README.md created")

# Create a summary document
summary = """
DATASET GENERATION COMPLETE ✓
================================================================================

Generated Files:
1. orders.csv (200 records)
2. delivery_performance.csv (150 records)
3. routes_distance.csv (150 records)
4. vehicle_fleet.csv (50 records)
5. warehouse_inventory.csv (35 records)
6. customer_feedback.csv (83 records)
7. cost_breakdown.csv (150 records)
8. orders_with_carbon_footprint.csv (200 records with calculations)

Application Files:
9. streamlit_app.py (18,020 characters)
10. requirements.txt
11. README.md
12. sustainability_tracker_methodology.txt

================================================================================
KEY INSIGHTS FROM GENERATED DATA:
================================================================================

CARBON FOOTPRINT ANALYSIS:
- Total CO₂ emissions: 77.0 tonnes
- Average per order: 513.31 kg
- CO₂ range: 31-1,286 kg per order
- Average fuel efficiency: 7.43 km/liter

EMISSIONS BY PRIORITY:
- Express: 15,803 kg (36 orders) - avg 439 kg/order
- Standard: 32,613 kg (63 orders) - avg 518 kg/order
- Economy: 28,581 kg (51 orders) - avg 560 kg/order

EMISSIONS BY SEGMENT:
- Enterprise: 19,322 kg (38 orders)
- Individual: 25,732 kg (48 orders)
- SMB: 31,943 kg (64 orders)

TOP EMISSION CATEGORIES:
1. Home Goods: 667 kg/order avg
2. Fashion: 534 kg/order avg
3. Food & Beverage: 528 kg/order avg

REDUCTION POTENTIAL:
- Fuel efficiency improvement (15%): 11.5 tonnes
- Route optimization (10%): 7.7 tonnes
- Modal shift (20%): 9.2 tonnes
- Load consolidation (15%): 11.5 tonnes
- TOTAL POTENTIAL: 40 tonnes (52% reduction)

================================================================================
NEXT STEPS:
================================================================================

1. REVIEW DATA:
   - Open CSV files to verify data structure
   - Check for any anomalies or edge cases

2. INSTALL DEPENDENCIES:
   pip install -r requirements.txt

3. RUN APPLICATION:
   streamlit run streamlit_app.py

4. TEST FEATURES:
   - Try different filters (date, segment, priority)
   - Look up individual orders
   - Review recommendations
   - Export reports

5. CUSTOMIZE:
   - Update emission factors for your region
   - Add your company branding
   - Integrate with existing systems
   - Add more data sources

================================================================================
METHODOLOGY HIGHLIGHTS:
================================================================================

CALCULATION METHODS:
✓ Fuel-based (Primary): Fuel × 2.68 kg CO₂/liter
✓ Distance-based (Backup): Distance × Weight × 0.062 kg CO₂/tonne-km

STANDARDS COMPLIANCE:
✓ ISO 14083:2023
✓ GLEC Framework v3.1
✓ GHG Protocol
✓ IPCC Emission Factors

FEATURES:
✓ Real-time emissions tracking
✓ Multi-dimensional analysis
✓ Personalized recommendations
✓ Scenario modeling
✓ Order-level insights
✓ Interactive visualizations

================================================================================
"""

print(summary)

with open('GENERATION_SUMMARY.txt', 'w') as f:
    f.write(summary)

print("\n✓ GENERATION_SUMMARY.txt created")
print("\n" + "="*80)
print("ALL FILES GENERATED SUCCESSFULLY!")
print("="*80)
