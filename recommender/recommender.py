import pandas as pd
import numpy as np
import time
from scipy.stats import norm
from flask import Flask, request, jsonify

app = Flask(__name__)

ratings = pd.read_csv('ratings.csv')
latest_time = ratings['timestamp'].max()
recent_threshold = latest_time - 90 * 24 * 60 * 60
recent_ratings = ratings[ratings['timestamp'] >= recent_threshold]

stats = recent_ratings.groupby('item_id')['rating'].agg(['mean', 'std', 'count'])
stats['std'] = stats['std'].fillna(0)
z = norm.ppf(1 - 0.05 / 2)
stats['ci_lower'] = stats['mean'] - z * stats['std'] / np.sqrt(stats['count'])

topN = 10
stats = stats.sort_values('ci_lower', ascending=False)
top_items = stats.head(topN).index.tolist()
item_mean_ratings = ratings.groupby('item_id')['rating'].mean().to_dict()
global_mean = ratings['rating'].mean()
top_items_set = set(top_items)


request_count = 0

@app.route('/recommend', methods=['GET'])
def recommend():
    global request_count
    request_count += 1
    item_id = int(request.values.get('itemid'))
    if item_id in top_items_set:
        pred_rating = item_mean_ratings.get(item_id, global_mean)
    else:
        pred_rating = global_mean
    return jsonify({'estimated_rating': round(pred_rating, 3)})

@app.route('/topn', methods=['GET'])
def get_topn():

    return jsonify([
        {'item_id': int(i), 'pred_rating': round(item_mean_ratings.get(i, global_mean), 3)}
        for i in top_items
    ])

@app.route('/metrics')
def metrics():

    return (
        f"recommendation_request_count {request_count}\n"
        f"top_items_count {len(top_items)}\n"
    ), 200, {'Content-Type': 'text/plain; charset=utf-8'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
