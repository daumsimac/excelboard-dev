from flask import Flask
from waitress import serve

app = Flask(__name__)

@app.get('/')
def home():
   return 'ExcelBoard OK'

@app.get('/data')
def data():
   return 'This is a page for data'

if __name__ == '__main__':
   serve(app, host='127.0.0.1', port=8080)
