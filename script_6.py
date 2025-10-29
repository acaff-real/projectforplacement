
# Generate cost_breakdown.csv (150 records)
print("Generating cost_breakdown.csv...")

# Use same order IDs as delivery performance
cost_order_ids = delivery_order_ids.copy()

cost_breakdown = []

for oid in cost_order_ids:
    # Get route info
    route_info = routes_df[routes_df['order_id'] == oid]
    delivery_info = delivery_df[delivery_df['order_id'] == oid]
    
    if len(route_info) > 0 and len(delivery_info) > 0:
        distance = route_info['distance_km'].values[0]
        fuel_consumption = route_info['fuel_consumption_liters'].values[0]
        toll_charges = route_info['toll_charges_inr'].values[0]
        
        # Cost calculations (in INR)
        fuel_cost = round(fuel_consumption * np.random.uniform(90, 110), 2)  # Fuel price per liter
        labor_cost = round(distance * np.random.uniform(5, 15), 2)  # Per km labor
        maintenance_cost = round(distance * np.random.uniform(2, 8), 2)  # Per km maintenance
        insurance_cost = round(np.random.uniform(200, 800), 2)  # Fixed per shipment
        packaging_cost = round(np.random.uniform(50, 500), 2)  # Varies by item
        technology_cost = round(np.random.uniform(30, 150), 2)  # Tracking systems
        platform_fees = round(np.random.uniform(100, 400), 2)  # If using marketplace
        other_overhead = round(np.random.uniform(50, 300), 2)  # Miscellaneous
        
        cost_breakdown.append({
            'order_id': oid,
            'fuel_cost_inr': fuel_cost,
            'labor_cost_inr': labor_cost,
            'maintenance_cost_inr': maintenance_cost,
            'insurance_cost_inr': insurance_cost,
            'packaging_cost_inr': packaging_cost,
            'technology_cost_inr': technology_cost,
            'platform_fees_inr': platform_fees,
            'toll_charges_inr': toll_charges,
            'other_overhead_inr': other_overhead
        })

cost_df = pd.DataFrame(cost_breakdown)
cost_df['total_cost_inr'] = cost_df.iloc[:, 1:].sum(axis=1).round(2)

cost_df.to_csv('cost_breakdown.csv', index=False)
print(f"✓ cost_breakdown.csv created with {len(cost_df)} records")
print(cost_df.head())
print(f"\nTotal cost range: ₹{cost_df['total_cost_inr'].min():.2f} - ₹{cost_df['total_cost_inr'].max():.2f}")
