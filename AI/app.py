from flask import Flask, request, jsonify
from flask_cors import CORS
import g4f

app = Flask(__name__)
CORS(app)

@app.route('/ask', methods=['POST'])
def ask():
    user_query = request.json.get('question', '')
    
    try:
        # Folosim modelul default (care e mereu cel mai stabil)
        # și lăsăm providerul pe automat
        response = g4f.ChatCompletion.create(
            model="", # Gol înseamnă că alege el varianta optimă (de obicei GPT-3.5 sau GPT-4)
            messages=[{"role": "user", "content": user_query}],
            stream=False,
        )
        
        if response:
            answer = response
        else:
            answer = "Serverul este ocupat, încearcă din nou în câteva secunde."
            
    except Exception as e:
        # Dacă modelul gol dă eroare, încercăm o variantă de rezervă
        try:
            response = g4f.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": user_query}],
            )
            answer = response
        except:
            answer = "Eroare la procesare: " + str(e)
    
    return jsonify({"answer": answer})

@app.route('/train', methods=['POST'])
def train():
    return jsonify({"status": "Modul ChatGPT activat."})

if __name__ == '__main__':
    print("Serverul AI v3 (Stabil) a pornit!")
    app.run(port=5000)