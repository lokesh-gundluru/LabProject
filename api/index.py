from flask import Flask, Response
import os

app = Flask(__name__)

# === FOLDER PATH ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROG_DIR = os.path.join(BASE_DIR, "..", "progms")

# === HELPER FUNCTION ===
def load_program(num):
    filename_map = {
        "1": "one.txt",
        "2": "two.txt",
        "3": "three.txt",
        "4": "four.txt",
        "5": "five.txt",
        "6": "six.txt",
        "7": "seven.txt",
        "8": "eight.txt",
        "9": "nine.txt",
        "10": "ten.txt",
        "11": "eleven.txt",
        "12": "twelve.txt",
        "13": "thirteen.txt",
        "14": "fourteen.txt",
        "15": "fifteen.txt",
        "16": "sixteen.txt",
        "17": "seventeen.txt",
        "18": "eighteen.txt",
        "19": "nineteen.txt",
        "20": "twenty.txt",
        "21": "twentyone.txt",
        "22": "twentytwo.txt",
        "23": "twentythree.txt",
        "24": "twentyfour.txt",
        "25": "twentyfive.txt",
        "26": "twentysix.txt",
        "27": "twentyseven.txt",
        "28": "twentyeight.txt",
        "29": "twentynine.txt",
        "30": "thirty.txt"
    }

    file = filename_map.get(num)
    if not file:
        return None

    file_path = os.path.join(PROG_DIR, file)

    if not os.path.exists(file_path):
        return None

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

# === ROUTE ===
@app.route('/programs/<num>')
def get_program(num):
    code = load_program(num)

    if not code:
        return Response("Program not found", mimetype='text/plain')

    return Response(code, mimetype='text/plain')


# === OPTIONAL ROOT ===
@app.route('/')
def home():
    return "API working. Use /programs/<num>"