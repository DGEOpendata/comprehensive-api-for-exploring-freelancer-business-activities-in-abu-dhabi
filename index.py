python
from flask import Flask, jsonify, request
import pandas as pd

app = Flask(__name__)

# Load the dataset as a DataFrame
data = pd.read_excel('DL06-Freelance-Activities-ADRA-OD-010-AFR.xlsx')

@app.route('/api/freelancer_activities', methods=['GET'])
def get_activities():
    category = request.args.get('category', None)
    lang = request.args.get('lang', 'en')

    filtered_data = data

    if category:
        filtered_data = filtered_data[filtered_data['Category'].str.contains(category, case=False, na=False)]

    if lang == 'ar':
        result = filtered_data[['Activity ID', 'Arabic Name']].to_dict(orient='records')
    else:
        result = filtered_data[['Activity ID', 'English Name']].to_dict(orient='records')

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
