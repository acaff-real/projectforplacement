
# Generate warehouse_inventory.csv (35 records)
print("Generating warehouse_inventory.csv...")

warehouse_names = ['Mumbai Warehouse', 'Delhi Warehouse', 'Bangalore Warehouse', 
                   'Chennai Warehouse', 'Kolkata Warehouse']

# Create inventory records for each warehouse and category combination (35 records)
warehouse_inventory = []
categories_list = ['Electronics', 'Fashion', 'Food & Beverage', 'Healthcare', 
                   'Industrial goods', 'Books', 'Home Goods']

for warehouse in warehouse_names:
    for category in categories_list:
        warehouse_inventory.append({
            'warehouse_name': warehouse,
            'product_category': category,
            'stock_level_units': np.random.randint(100, 5000),
            'reorder_level_units': np.random.randint(50, 500),
            'storage_cost_per_unit_inr': round(np.random.uniform(5, 100), 2),
            'last_restocked_date': (start_date + timedelta(days=np.random.randint(0, 300))).strftime('%Y-%m-%d')
        })

warehouse_df = pd.DataFrame(warehouse_inventory)
warehouse_df.to_csv('warehouse_inventory.csv', index=False)
print(f"✓ warehouse_inventory.csv created with {len(warehouse_df)} records")
print(warehouse_df.head(10))
