from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)


def prediction(lst):
    filename = 'model/predictor.pickle'
    with open(filename, 'rb') as file:
        model = pickle.load(file)
    pred_value = model.predict([lst])
    return pred_value

@app.route('/', methods=['POST', 'GET'])
def index():
    pred_value = 0
    if request.method == 'POST':
        try:
           
            ram = request.form['ram']
            weight = request.form['weight']
            company = request.form['company']
            typename = request.form['typename']
            opsys = request.form['opsys']
            cpu = request.form['cpuname']
            gpu = request.form['gpuname']
            touchscreen = request.form.getlist('touchscreen')
            ips = request.form.getlist('ips')
            
            feature_list = []
            feature_list.append(int(ram))
            feature_list.append(float(weight))
            feature_list.append(len(touchscreen))
            feature_list.append(len(ips))

          
            # 1. Company List (9)
            company_list = ['acer','apple','asus','dell','hp','lenovo','msi','other','toshiba']
            # 2. TypeName List (6)
            typename_list = ['2in1convertible','gaming','netbook','notebook','ultrabook','workstation']
            # 3. OpSys List (2) 
            opsys_list = ['linux','other'] 
            # 4. CPU List (5)
            cpu_list = ['amd','intelcorei3','intelcorei5','intelcorei7','other']
            # 5. GPU List (3)
            gpu_list = ['amd','intel','nvidia']

            def traverse_list(lst, value):
                for item in lst:
                    if item == value:
                        feature_list.append(1)
                    else:
                        feature_list.append(0)
            
            traverse_list(company_list, company)
            traverse_list(typename_list, typename)
            traverse_list(opsys_list, opsys)
            traverse_list(cpu_list, cpu)
            traverse_list(gpu_list, gpu)

            
            res = prediction(feature_list)
            
            
            final_price = np.round(res[0], 2) * 221
            pred_value = "{:,.2f}".format(final_price) 

        except Exception as e:
            print(f"Error: {e}")
            pred_value = "Calculation Error"

    return render_template('index.html', pred_value=pred_value)

if __name__ == '__main__':
    app.run(debug=True)