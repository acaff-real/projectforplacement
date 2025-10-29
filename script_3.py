
# Generate routes_distance.csv (150 records)
print("Generating routes_distance.csv...")

# Use same order IDs as delivery performance
routes_order_ids = delivery_order_ids.copy()

# Distance in km - based on origin-destination pairs
distances = []
for oid in routes_order_ids:
    order_info = orders_df[orders_df['order_id'] == oid]
    # Random distance between cities (100-2500 km)
    distances.append(np.random.randint(100, 2500))

# Fuel consumption in liters - depends on distance and vehicle efficiency
fuel_consumption = []
for dist in distances:
    # Average efficiency 7 km/liter
    fuel_consumption.append(round(dist / np.random.uniform(5, 10), 2))

# Toll charges in INR
toll_charges = []
for dist in distances:
    # Roughly 2-5 INR per km for highways
    toll_charges.append(round(dist * np.random.uniform(1, 4), 2))

# Traffic delays in hours
traffic_delays = np.random.uniform(0, 5, 150).round(2)

# Weather impact (Good/Moderate/Severe)
weather_impacts = np.random.choice(['Good', 'Moderate', 'Severe'], 150, p=[0.7, 0.25, 0.05])

routes_df = pd.DataFrame({
    'order_id': routes_order_ids,
    'distance_km': distances,
    'fuel_consumption_liters': fuel_consumption,
    'toll_charges_inr': toll_charges,
    'traffic_delay_hours': traffic_delays,
    'weather_impact': weather_impacts
})

routes_df.to_csv('routes_distance.csv', index=False)
print(f"✓ routes_distance.csv created with {len(routes_df)} records")
print(routes_df.head())
