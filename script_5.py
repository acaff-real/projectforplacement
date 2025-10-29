
# Generate customer_feedback.csv (83 records)
print("Generating customer_feedback.csv...")

# Select 83 random orders from those that have been delivered
feedback_order_ids = np.random.choice(delivery_order_ids, 83, replace=False)

ratings = []
feedback_texts = []
recommendation_scores = []
issue_categories = []

feedback_templates = {
    'positive': [
        "Great service! Package arrived on time and in perfect condition.",
        "Very satisfied with the delivery. Professional and quick.",
        "Excellent packaging and timely delivery. Highly recommended!",
        "Impressed with the tracking system and delivery speed.",
        "Product arrived safely. Good communication throughout."
    ],
    'neutral': [
        "Delivery was okay. Nothing special but got the job done.",
        "Package arrived but took longer than expected.",
        "Service was average. Room for improvement.",
        "Delivery was acceptable. Had minor issues but resolved.",
        "Met expectations. Could be better."
    ],
    'negative': [
        "Package was delayed significantly. Very disappointed.",
        "Product arrived damaged. Poor packaging.",
        "Terrible delivery experience. No updates provided.",
        "Delayed delivery and poor customer service.",
        "Package was mishandled. Not satisfied at all."
    ]
}

for oid in feedback_order_ids:
    # Get delivery info
    delivery_info = delivery_df[delivery_df['order_id'] == oid]
    if len(delivery_info) > 0:
        rating = delivery_info['customer_rating'].values[0]
        quality = delivery_info['quality_issue'].values[0]
        status = delivery_info['delivery_status'].values[0]
        
        ratings.append(rating)
        
        # Generate feedback based on rating
        if rating >= 4:
            feedback_texts.append(np.random.choice(feedback_templates['positive']))
            recommendation_scores.append(np.random.randint(8, 11))
            issue_categories.append('None' if quality == 'None' else 'Product Quality')
        elif rating >= 3:
            feedback_texts.append(np.random.choice(feedback_templates['neutral']))
            recommendation_scores.append(np.random.randint(5, 8))
            if quality != 'None':
                issue_categories.append('Product Quality')
            elif status == 'Delayed':
                issue_categories.append('Delivery Time')
            else:
                issue_categories.append('None')
        else:
            feedback_texts.append(np.random.choice(feedback_templates['negative']))
            recommendation_scores.append(np.random.randint(1, 5))
            if quality != 'None':
                issue_categories.append('Product Quality')
            elif status == 'Delayed':
                issue_categories.append('Delivery Time')
            else:
                issue_categories.append('Service Quality')

# Feedback dates (after order dates)
feedback_dates = []
for oid in feedback_order_ids:
    order_date = orders_df[orders_df['order_id'] == oid]['order_date'].values[0]
    order_date_dt = pd.to_datetime(order_date)
    feedback_date = order_date_dt + timedelta(days=np.random.randint(5, 30))
    feedback_dates.append(feedback_date)

feedback_df = pd.DataFrame({
    'order_id': feedback_order_ids,
    'customer_rating': ratings,
    'feedback_text': feedback_texts,
    'recommendation_score_1_10': recommendation_scores,
    'issue_category': issue_categories,
    'feedback_date': feedback_dates
})

feedback_df.to_csv('customer_feedback.csv', index=False)
print(f"✓ customer_feedback.csv created with {len(feedback_df)} records")
print(feedback_df.head())
