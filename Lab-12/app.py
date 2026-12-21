from flask import Flask,request,render_template_string
import pickle
model=pickle.load(open("model.pkl","rb"))
app=Flask(__name__)
html="""
<h2>Titanic Survival Prediction</h2>
<form method="post">
Pclass <input name="pclass"><br>
Sex <select name="sex"><option value="0">Male</option><option value="1">Female</option></select><br>
Age <input name="age"><br>
SibSp <input name="sibsp"><br>
Parch <input name="parch"><br>
Fare <input name="fare"><br>
Embarked <select name="embarked"><option>C</option><option>Q</option><option>S</option></select><br>
<button>Predict</button>
</form>
{% if result %}<h3>{{result}}</h3>{% endif %}
{% if error %}<p style="color:red">{{error}}</p>{% endif %}
"""
@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        try:
            pclass=int(request.form["pclass"]);sex=int(request.form["sex"]);age=float(request.form["age"]);sibsp=int(request.form["sibsp"]);parch=int(request.form["parch"]);fare=float(request.form["fare"]);emb=request.form["embarked"]
            if pclass not in [1,2,3] or age<0 or sibsp<0 or parch<0 or fare<0:
                return render_template_string(html,error="Invalid input")
            q=1 if emb=="Q" else 0;s=1 if emb=="S" else 0
            pred=model.predict([[pclass,sex,age,sibsp,parch,fare,q,s]])[0]
            return render_template_string(html,result="Survived" if pred==1 else "Not Survived")
        except:
            return render_template_string(html,error="Invalid input")
    return render_template_string(html)
if __name__=="__main__":
    app.run()
