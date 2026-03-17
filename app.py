import os
from flask import Flask, request,jsonify
from config import OPENAI_API_KEY,API_TYPE,API_BASE,API_VERSION
import pandas as pd
import openai
import os.path
import json
from Pulse_Pipeline import Table_QA
from flask_cors import CORS





# initialize openai API credentials and details
openai.api_key = OPENAI_API_KEY
openai.api_type = API_TYPE
openai.api_base = API_BASE
openai.api_version = API_VERSION



# Initialize CORS object and flaskapp
app = Flask(__name__)
CORS(app)

tableqa = Table_QA()


@app.route('/ask', methods=['POST'])
def query_processing():
    data = request.get_json()
    query = data.get('query')
    # query = request.form.get('query')
    answer = tableqa.tableqa_driver(query)
    return jsonify(answer)



if __name__ == '__main__':
    # run the flask app
    app.run()