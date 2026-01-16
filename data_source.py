import requests #make HTTP requests
import pandas as pd #data manipulation - library for working with data tables
from datetime import datetime #date and time manipulation


class DataSource:
    def __init__(self):
        #URLs - addresses where get our data from
        self.crypto_api_url = "https://api.coingecko.com/api/v3/simple/price"

    def get_crypto_prices(self):

        try:
            params = {
                'ids': 'bitcoin,ethereum,cardano', #which cryptocurrencies we want prices for
                'vs_currencies': 'cad', #we want prices in CAD
                'include_24hr_change': 'true' #include 24 hour price changes
            }

            response = requests.get(self.crypto_api_url, params=params, timeout=10) #sending request to get the data

            if response.status_code == 200: #successfully received data if status code is 200   
                data = response.json()

                crypto_list = [] #list to store the crypto data

                for coin_name, coin_info in data.items():
                    crypto_list.append({
                        'name': coin_name.title(), #cryptocurrency name
                        'price': coin_info['cad'], #current price in CAD
                        'change': coin_info.get('cad_24h_change', 0), #get 24 hour change, default to 0 if not available
                        'time': datetime.now() #when we got this data
                    })

                return pd.DataFrame(crypto_list) #convert list to DataFrame (like an Excel table)
            
        except Exception as error:
            print(f"Error getting crypto data: {error}")
            return pd.DataFrame()
        

    def get_sample_weather(self):
        #using sample data for weather instead of real API
        return {
            'temperature': 22.5, #degrees Celsius
            'humidity': 60, #percentage
            'city': 'Toronto', #city name
            'time': datetime.now() #current time
        }


                    

