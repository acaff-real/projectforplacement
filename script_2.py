
# Generate delivery_performance.csv (150 records - subset of orders)
print("Generating delivery_performance.csv...")

# Select 150 orders (these have been delivered or in transit)
delivery_order_ids = np.random.choice(order_ids, 150, replace=False)

# Carrier types
carrier_types = np.random.choice(['Own Fleet', 'Partner Carrier A', 'Partner Carrier B', 
                                  'Partner Carrier C', 'Partner Carrier D'], 150, 
                                 p=[0.4, 0.15, 0.15, 0.15, 0.15])

# Get priority for each order
priorities_delivery = [orders_df[orders_df['order_id'] == oid]['priority'].values[0] 
                       for oid in delivery_order_ids]

# Promised delivery time in hours based on priority
promised_times = []
for priority in priorities_delivery:
    if priority == 'Express':
        promised_times.append(np.random.randint(12, 24))
    elif priority == 'Standard':
        promised_times.append(np.random.randint(48, 96))
    else:  # Economy
        promised_times.append(np.random.randint(120, 240))

# Actual delivery time (sometimes delayed)
actual_times = []
for promised in promised_times:
    if np.random.random() < 0.75:  # 75% on time or early
        actual_times.append(int(promised * np.random.uniform(0.8, 1.0)))
    else:  # 25% delayed
        actual_times.append(int(promised * np.random.uniform(1.05, 1.5)))

# Delivery status
delivery_statuses = []
for promised, actual in zip(promised_times, actual_times):
    if actual <= promised:
        delivery_statuses.append('On Time')
    elif actual <= promised * 1.1:
        delivery_statuses.append('Slightly Delayed')
    else:
        delivery_statuses.append('Delayed')

# Quality issues
quality_issues = np.random.choice(['None', 'Damaged', 'Wrong Item', 'Incomplete'], 150, 
                                  p=[0.85, 0.08, 0.04, 0.03])

# Customer ratings (1-5 stars) - lower for delayed/damaged
customer_ratings = []
for status, issue in zip(delivery_statuses, quality_issues):
    if issue != 'None':
        customer_ratings.append(np.random.randint(1, 3))
    elif status == 'Delayed':
        customer_ratings.append(np.random.randint(2, 4))
    else:
        customer_ratings.append(np.random.randint(4, 6))

# Delivery costs in INR
delivery_costs = np.random.uniform(200, 5000, 150).round(2)

delivery_df = pd.DataFrame({
    'order_id': delivery_order_ids,
    'carrier_type': carrier_types,
    'promised_delivery_hours': promised_times,
    'actual_delivery_hours': actual_times,
    'delivery_status': delivery_statuses,
    'quality_issue': quality_issues,
    'customer_rating': customer_ratings,
    'delivery_cost_inr': delivery_costs
})

delivery_df.to_csv('delivery_performance.csv', index=False)
print(f"✓ delivery_performance.csv created with {len(delivery_df)} records")
print(delivery_df.head())
