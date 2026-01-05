# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

from flask import Flask, request, jsonify
import os

from Copilot.rw_copilot import rwCopilot
from temp import my_json

app = Flask(__name__)

@app.route("/ai-services/copilot_svc", methods=['POST', 'GET'])
def copilot_svc():
    if request.method== 'POST':
        json_data = request.get_json()
        return jsonify(_rwCopilot.processJson( request.get_json()))


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    _rwCopilot = rwCopilot()
    _rwCopilot.load()
    _rwCopilot.processJson(my_json)


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
