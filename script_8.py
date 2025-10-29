
# Generate carbon reduction recommendations based on analysis
print("\n3. CARBON REDUCTION ANALYSIS & RECOMMENDATIONS")
print("-" * 80)

# Analyze by different dimensions
print("\nA. Emissions by Priority Level:")
priority_analysis = merged_data[merged_data['co2_emissions_kg'].notna()].groupby('priority').agg({
    'co2_emissions_kg': ['sum', 'mean', 'count'],
    'distance_km': 'mean'
}).round(2)
print(priority_analysis)

print("\nB. Emissions by Customer Segment:")
segment_analysis = merged_data[merged_data['co2_emissions_kg'].notna()].groupby('customer_segment').agg({
    'co2_emissions_kg': ['sum', 'mean', 'count'],
    'order_value': 'mean'
}).round(2)
print(segment_analysis)

print("\nC. Emissions by Category:")
category_analysis = merged_data[merged_data['co2_emissions_kg'].notna()].groupby('category').agg({
    'co2_emissions_kg': ['sum', 'mean', 'count'],
    'estimated_weight_tonnes': 'mean'
}).round(2)
print(category_analysis)

print("\nD. Route Efficiency Analysis:")
route_efficiency = merged_data[merged_data['co2_emissions_kg'].notna()].copy()
route_efficiency['co2_per_km'] = route_efficiency['co2_emissions_kg'] / route_efficiency['distance_km']
route_efficiency['fuel_efficiency_km_per_liter'] = route_efficiency['distance_km'] / route_efficiency['fuel_consumption_liters']

print(f"Average CO2 per km: {route_efficiency['co2_per_km'].mean():.3f} kg")
print(f"Average fuel efficiency: {route_efficiency['fuel_efficiency_km_per_liter'].mean():.2f} km/liter")
print(f"Best fuel efficiency: {route_efficiency['fuel_efficiency_km_per_liter'].max():.2f} km/liter")
print(f"Worst fuel efficiency: {route_efficiency['fuel_efficiency_km_per_liter'].min():.2f} km/liter")

# Identify high-emission orders
print("\nE. High-Emission Orders (Top 10%):")
high_emission_threshold = route_efficiency['co2_emissions_kg'].quantile(0.9)
high_emission_orders = route_efficiency[route_efficiency['co2_emissions_kg'] >= high_emission_threshold]
print(f"Threshold: {high_emission_threshold:.2f} kg CO2")
print(f"Number of orders: {len(high_emission_orders)}")
print(f"Total emissions: {high_emission_orders['co2_emissions_kg'].sum():.2f} kg ({high_emission_orders['co2_emissions_kg'].sum() / route_efficiency['co2_emissions_kg'].sum() * 100:.1f}% of total)")

# Calculate potential savings
print("\n4. CARBON REDUCTION POTENTIAL")
print("-" * 80)

# Scenario 1: Improve fuel efficiency by 15%
current_total = merged_data['co2_emissions_kg'].sum()
improved_efficiency_savings = current_total * 0.15
print(f"Scenario 1 - 15% fuel efficiency improvement:")
print(f"  Current emissions: {current_total:.2f} kg CO2")
print(f"  Potential savings: {improved_efficiency_savings:.2f} kg CO2 ({improved_efficiency_savings/1000:.2f} tonnes)")
print(f"  New emissions: {current_total - improved_efficiency_savings:.2f} kg CO2")

# Scenario 2: Route optimization (reduce distance by 10%)
distance_optimization_savings = current_total * 0.10
print(f"\nScenario 2 - 10% distance reduction through route optimization:")
print(f"  Potential savings: {distance_optimization_savings:.2f} kg CO2 ({distance_optimization_savings/1000:.2f} tonnes)")

# Scenario 3: Modal shift (switch 20% to rail/electric)
modal_shift_savings = current_total * 0.20 * 0.60  # 60% emission reduction for shifted orders
print(f"\nScenario 3 - Switch 20% of shipments to low-carbon modes:")
print(f"  Potential savings: {modal_shift_savings:.2f} kg CO2 ({modal_shift_savings/1000:.2f} tonnes)")

# Scenario 4: Load consolidation (improve load factor by 25%)
consolidation_savings = current_total * 0.15
print(f"\nScenario 4 - 25% improvement in load consolidation:")
print(f"  Potential savings: {consolidation_savings:.2f} kg CO2 ({consolidation_savings/1000:.2f} tonnes)")

total_potential = improved_efficiency_savings + distance_optimization_savings + modal_shift_savings + consolidation_savings
print(f"\nCOMBINED POTENTIAL (if all scenarios implemented):")
print(f"  Total savings: {total_potential:.2f} kg CO2 ({total_potential/1000:.2f} tonnes)")
print(f"  Reduction: {total_potential/current_total*100:.1f}%")
print(f"  Equivalent to: {total_potential/1000/0.04:.0f} trees planted and grown for 10 years")
