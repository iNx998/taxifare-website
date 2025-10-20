import streamlit as st
import datetime
import requests

'''
# 🚖 TaxiFareModel Frontend

This app queries the Le Wagon [Taxi Fare Model API](https://taxifare-hcsxfoqb4q-ew.a.run.app)
and returns the predicted fare for your trip.
'''

# --- Streamlit form for inputs ---
with st.form(key='params_for_api'):
    # Date and time inputs
    pickup_date = st.date_input('Pickup date', value=datetime.date(2012, 10, 6))
    pickup_time = st.time_input('Pickup time', value=datetime.time(12, 10, 20))
    pickup_datetime = f'{pickup_date} {pickup_time}'

    # Location inputs
    pickup_longitude = st.number_input('Pickup longitude', value=40.7614327)
    pickup_latitude = st.number_input('Pickup latitude', value=-73.9798156)
    dropoff_longitude = st.number_input('Dropoff longitude', value=40.6413111)
    dropoff_latitude = st.number_input('Dropoff latitude', value=-73.7803331)
    passenger_count = st.number_input('Passenger count', min_value=1, max_value=8, step=1, value=1)

    submitted = st.form_submit_button('Make prediction 🚕')

# --- Only send request when user submits the form ---
if submitted:
    params = dict(
        pickup_datetime=pickup_datetime,
        pickup_longitude=pickup_longitude,
        pickup_latitude=pickup_latitude,
        dropoff_longitude=dropoff_longitude,
        dropoff_latitude=dropoff_latitude,
        passenger_count=passenger_count
    )

    # Replace this URL with your own if you deployed your API
    API_URL = 'https://taxifare.lewagon.ai/predict'

    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()  # raises error if bad request
        prediction = response.json()
        fare = round(prediction['fare'], 2)
        st.success(f'💵 Estimated fare: **${fare}**')
    except requests.exceptions.RequestException as e:
        st.error(f'❌ API request failed: {e}')
    except KeyError:
        st.error('⚠️ Could not parse response — check your API output.')
