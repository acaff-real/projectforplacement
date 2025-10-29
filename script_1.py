
# Generate vehicle_fleet.csv (50 records)
print("Generating vehicle_fleet.csv...")

vehicle_ids = [f"VEH{str(i+1).zfill(3)}" for i in range(50)]
vehicle_types = np.random.choice(['Van', 'Truck', 'Refrigerated Unit', 'Express Bike'], 50, 
                                 p=[0.35, 0.35, 0.20, 0.10])

# Capacity in kg
capacity_map = {'Van': (500, 1500), 'Truck': (3000, 8000), 
                'Refrigerated Unit': (2000, 5000), 'Express Bike': (20, 50)}
capacities = []
for vtype in vehicle_types:
    capacities.append(np.random.randint(capacity_map[vtype][0], capacity_map[vtype][1]))

# Fuel efficiency in km/liter (higher is better)
fuel_eff_map = {'Van': (8, 12), 'Truck': (4, 7), 
                'Refrigerated Unit': (5, 8), 'Express Bike': (30, 45)}
fuel_efficiency = []
for vtype in vehicle_types:
    fuel_efficiency.append(round(np.random.uniform(fuel_eff_map[vtype][0], fuel_eff_map[vtype][1]), 2))

# Current location (warehouse cities)
warehouse_cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata']
current_locations = np.random.choice(warehouse_cities, 50)

statuses = np.random.choice(['Available', 'In Transit', 'Maintenance'], 50, p=[0.6, 0.3, 0.1])

# Vehicle age in years
vehicle_ages = np.random.randint(1, 12, 50)

# CO2 emissions per km in kg (diesel vehicles emit more)
co2_map = {'Van': (0.15, 0.25), 'Truck': (0.25, 0.40), 
           'Refrigerated Unit': (0.30, 0.45), 'Express Bike': (0.05, 0.10)}
co2_emissions = []
for vtype in vehicle_types:
    co2_emissions.append(round(np.random.uniform(co2_map[vtype][0], co2_map[vtype][1]), 3))

vehicles_df = pd.DataFrame({
    'vehicle_id': vehicle_ids,
    'vehicle_type': vehicle_types,
    'capacity_kg': capacities,
    'fuel_efficiency_km_per_liter': fuel_efficiency,
    'current_location': current_locations,
    'status': statuses,
    'vehicle_age_years': vehicle_ages,
    'co2_emissions_kg_per_km': co2_emissions
})

vehicles_df.to_csv('vehicle_fleet.csv', index=False)
print(f"✓ vehicle_fleet.csv created with {len(vehicles_df)} records")
print(vehicles_df.head())
