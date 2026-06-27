# How to set virtual environment

# python -m venv env_name
#env_name/Script/Activate
#requirements.txt >>>>> mention library name
# pip install -r requirements.txt


from flask import Flask, render_template, url_for, request
import joblib
model=joblib.load(r"Model\bike_price_model.lb")

app = Flask(__name__)

@app.route("/")
def intro():
    return render_template('index.html')

@app.route("/contact")
def contact():
    return render_template('contact.html')

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/history")
def history():
    return render_template('history.html')

@app.route("/project")
def project():
    return render_template('project.html')

# @app.route("/project")
# def predict():
#     return render_template('project.html')

@app.route('/project', methods = ['GET', 'POST'])
def predict():
    if request.method=="POST":
        brand_name=request.form['brand_name']
        owner=int(request.form['owner'])
        age=int(request.form['age'])
        power=int(request.form['power'])
        kms_driven=int(request.form['kms_driven'])

        brand_dict = {  'TVS':1,   'Royal Enfield':2,         'Triumph':3,          'Yamaha':4,
                      'Honda':5,            'Hero':6,           'Bajaj':7,          'Suzuki':8,
                    'Benelli':9,             'KTM':10,        'Mahindra':11,        'Kawasaki':12,
                     'Ducati':13,         'Hyosung':14, 'Harley-Davidson':15,            'Jawa':16,
                        'BMW':17,          'Indian':18,         'Rajdoot':19,             'LML':20,
                      'Yezdi':21,              'MV':22,           'Ideal':23}
        
        brand_name=brand_dict.get(brand_name)
        # print([[brand_name,age,kms_driven,power,owner]])

        data = [[brand_name,age,kms_driven,power,owner]]
        pred = model.predict(data)
        print("Prediction😎😎", pred)


        print("Types of data:= ",type(brand_name),type(brand_name),type(brand_name),type(brand_name),type(brand_name))

    return render_template('project.html',prediction=pred)
    


if __name__ == "__main__":

    app.run(debug=True)

    # # Random forest  >>>>>>> ye ensemble learning ke bagging texchniqe ka part h
    #                          supervised learning ka part h
    #                          group of decision tree hoti h

#  OOb score>>>Out of bag score >>>>>validation ke liye use hota h
#  OOb  error >>>>>>> 1-oob
    # validation ek parameter hota h , 

    # hyper parameter>>> n estimeter, minimum_sample,


