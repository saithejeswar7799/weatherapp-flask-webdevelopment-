from flask import Flask, render_template,request

import requests
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
   weather=None
   temp=None
   city=None
   country=None
   error = None
 
   if request.method == "POST":
      api_key = "8a2785d0abe27fd8c5b31f72729947b7"
      city = request.form.get('city')
      country = request.form.get('country')
      if city and country:
         url = f"https://api.openweathermap.org/data/2.5/weather?q={city},{country}&appid={api_key}&units=metric"
         response = requests.get(url)

    
  
    #weather_data=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city},{country}&appid={api_key}&units=metric")        #used to fetch this url and give..
    
 #print(weather_data.status_code)
 #print(weather_data.json())
      if response.status_code == 200:
         data = response.json()
         weather = data['weather'][0]['main']
         temp = data['main']['temp']
      else:
       error="invalid city or country, please try again"
   
   return render_template('index.html', weather=weather, temp=temp ,city=city,country=country,error=error)
       
if __name__ == '__main__':
    app.run(debug=True)