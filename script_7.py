
# Now let's create a comprehensive analysis document for the sustainability tracker methodology
print("\n" + "="*80)
print("SUSTAINABILITY TRACKER - DATA ANALYSIS & METHODOLOGY")
print("="*80)

# Merge all data for comprehensive carbon footprint calculation
print("\n1. DATA INTEGRATION")
print("-" * 80)

# Merge orders with routes
merged_data = orders_df.merge(routes_df, on='order_id', how='left')
merged_data = merged_data.merge(delivery_df[['order_id', 'carrier_type']], on='order_id', how='left')
merged_data = merged_data.merge(cost_df[['order_id', 'fuel_cost_inr']], on='order_id', how='left')

print(f"Total orders: {len(orders_df)}")
print(f"Orders with route data: {len(merged_data[merged_data['distance_km'].notna()])}")
print(f"Orders with delivery data: {len(merged_data[merged_data['carrier_type'].notna()])}")

# Calculate carbon emissions for orders with route data
print("\n2. CARBON FOOTPRINT CALCULATION")
print("-" * 80)

# Method 1: Fuel-based calculation (most accurate)
# Formula: CO2 = Fuel consumed (liters) × Emission Factor (kg CO2/liter)
# Diesel emission factor: 2.68 kg CO2/liter (international standard)

DIESEL_EMISSION_FACTOR = 2.68  # kg CO2 per liter

merged_data['co2_emissions_kg_fuel_based'] = merged_data['fuel_consumption_liters'] * DIESEL_EMISSION_FACTOR

# Method 2: Distance-based calculation
# Formula: CO2 = Distance (km) × Weight (tonnes) × Emission Factor (kg CO2/tonne-km)
# Average truck emission factor: 0.062 kg CO2 per tonne-km

# Estimate weight from order value and category
weight_map = {
    'Electronics': 0.05,  # tonnes per ₹1000
    'Fashion': 0.02,
    'Food & Beverage': 0.08,
    'Healthcare': 0.03,
    'Industrial goods': 0.15,
    'Books': 0.04,
    'Home Goods': 0.10
}

merged_data['estimated_weight_tonnes'] = merged_data.apply(
    lambda row: (row['order_value'] / 1000) * weight_map.get(row['category'], 0.05) 
    if pd.notna(row['order_value']) else 0, axis=1
)

# Average emission factor: 0.062 kg CO2/tonne-km
DISTANCE_EMISSION_FACTOR = 0.062

merged_data['co2_emissions_kg_distance_based'] = (
    merged_data['distance_km'] * 
    merged_data['estimated_weight_tonnes'] * 
    DISTANCE_EMISSION_FACTOR
)

print(f"Emission Factor (Diesel): {DIESEL_EMISSION_FACTOR} kg CO2/liter")
print(f"Emission Factor (Distance): {DISTANCE_EMISSION_FACTOR} kg CO2/tonne-km")

# Calculate statistics
valid_fuel_data = merged_data[merged_data['co2_emissions_kg_fuel_based'].notna()]
valid_distance_data = merged_data[merged_data['co2_emissions_kg_distance_based'].notna()]

print(f"\nFuel-based CO2 emissions:")
print(f"  - Total: {valid_fuel_data['co2_emissions_kg_fuel_based'].sum():.2f} kg")
print(f"  - Average per order: {valid_fuel_data['co2_emissions_kg_fuel_based'].mean():.2f} kg")
print(f"  - Min: {valid_fuel_data['co2_emissions_kg_fuel_based'].min():.2f} kg")
print(f"  - Max: {valid_fuel_data['co2_emissions_kg_fuel_based'].max():.2f} kg")

print(f"\nDistance-based CO2 emissions:")
print(f"  - Total: {valid_distance_data['co2_emissions_kg_distance_based'].sum():.2f} kg")
print(f"  - Average per order: {valid_distance_data['co2_emissions_kg_distance_based'].mean():.2f} kg")

# Use fuel-based as primary method
merged_data['co2_emissions_kg'] = merged_data['co2_emissions_kg_fuel_based'].fillna(
    merged_data['co2_emissions_kg_distance_based']
)

print(f"\nCombined (Primary=Fuel, Fallback=Distance):")
print(f"  - Total CO2 emissions: {merged_data['co2_emissions_kg'].sum():.2f} kg")
print(f"  - Average per order: {merged_data['co2_emissions_kg'].mean():.2f} kg")

# Save enhanced dataset
merged_data.to_csv('orders_with_carbon_footprint.csv', index=False)
print(f"\n✓ Enhanced dataset saved: orders_with_carbon_footprint.csv")
