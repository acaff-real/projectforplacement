
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Define constants
NUM_ORDERS = 200

# Generate orders.csv
print("Generating orders.csv...")
order_ids = [f"ORD{str(i+1).zfill(4)}" for i in range(NUM_ORDERS)]
start_date = datetime(2024, 1, 1)
order_dates = [start_date + timedelta(days=np.random.randint(0, 300)) for _ in range(NUM_ORDERS)]

customer_segments = np.random.choice(['Enterprise', 'SMB', 'Individual'], NUM_ORDERS, p=[0.3, 0.4, 0.3])
priorities = np.random.choice(['Express', 'Standard', 'Economy'], NUM_ORDERS, p=[0.25, 0.50, 0.25])
categories = np.random.choice(['Electronics', 'Fashion', 'Food & Beverage', 'Healthcare', 
                               'Industrial goods', 'Books', 'Home Goods'], NUM_ORDERS)
order_values = np.random.uniform(500, 50000, NUM_ORDERS).round(2)

# Indian cities
cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 
          'Ahmedabad', 'Jaipur', 'Lucknow', 'Surat', 'Nagpur']
origins = np.random.choice(cities, NUM_ORDERS)
destinations = np.random.choice(cities, NUM_ORDERS)

# Ensure origin != destination
for i in range(NUM_ORDERS):
    while origins[i] == destinations[i]:
        destinations[i] = np.random.choice(cities)

special_handling = np.random.choice(['None', 'Fragile', 'Temperature Controlled', 'Hazardous', 'Express Handling'], 
                                    NUM_ORDERS, p=[0.6, 0.15, 0.15, 0.05, 0.05])

orders_df = pd.DataFrame({
    'order_id': order_ids,
    'order_date': order_dates,
    'customer_segment': customer_segments,
    'priority': priorities,
    'category': categories,
    'order_value': order_values,
    'origin': origins,
    'destination': destinations,
    'special_handling': special_handling
})

orders_df.to_csv('orders.csv', index=False)
print(f"✓ orders.csv created with {len(orders_df)} records")
print(orders_df.head())
