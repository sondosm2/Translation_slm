from flask import Flask, request, jsonify
import sys
import os
sys.path.append('./app') 
sys.path.append('./app/api') 
sys.path.append('./app/stack')
# sys.path.append('./app/stack/translation') 
sys.path.append('./app/api/endpoints') 

from endpoints.trans_endpoint import translate
from server_logger import get_custom_logger
LOGGER = get_custom_logger(__name__)
port = os.environ.get("PORT", 5001)

app = Flask(__name__)

translate_endpoint = translate()

@app.route('/translation', methods=['POST'])
def translation():
    LOGGER.info('start translation')
    response = translate_endpoint(request)
    LOGGER.info('End translation')
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=port)
