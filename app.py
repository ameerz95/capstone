import pandas as pd
import joblib
import streamlit as st

# Load the model
loaded_model = joblib.load('./random_forest_model.pkl')

# Manually define the expected feature names (from training)
expected_features = [
    'Delivery_person_Age', 'Delivery_person_Ratings', 'Distance_km', 'order_prepare_time',
    'weather_condition_Fog', 'weather_condition_Sandstorms', 'weather_condition_Stormy',
    'weather_condition_Sunny', 'weather_condition_Windy',
    'Road_traffic_density_Jam ', 'Road_traffic_density_Low ', 'Road_traffic_density_Medium ',
    'Type_of_order_Drinks ', 'Type_of_order_Meal ', 'Type_of_order_Snack ',
    'Type_of_vehicle_motorcycle ', 'Type_of_vehicle_scooter ',
    'multiple_deliveries_1', 'multiple_deliveries_2', 'multiple_deliveries_3',
    'Festival_Yes ', 'City_Semi-Urban', 'City_Urban'
]

# App title
st.title(":motor_scooter: Food Delivery Time Predictor")
st.write("Fill in the details below to estimate the delivery time (in minutes).")

# --- Numeric Inputs ---
age = st.number_input("Delivery Person Age", min_value=18, max_value=80, value=30, step=1)
rating = st.number_input("Delivery Person Rating", min_value=0.0, max_value=5.0, value=4.5, step=0.1)
distance = st.number_input("Distance (km)", min_value=0.0, max_value=100.0, value=5.0, step=0.1)
prep_time = st.number_input("Order Preparation Time (min)", min_value=0, max_value=120, value=15, step=1)

# --- Dropdowns for One-Hot Features ---
weather = st.selectbox("Weather Condition", ['Clear', 'Fog', 'Sandstorms', 'Stormy', 'Sunny', 'Windy'])
traffic = st.selectbox("Traffic Density", ['High', 'Jam', 'Low', 'Medium'])
order_type = st.selectbox("Type of Order", ['Buffet', 'Drinks', 'Meal', 'Snack'])
vehicle_type = st.selectbox("Type of Vehicle", ['Electric scooter', 'Motorcycle', 'Scooter'])
multi_deliv = st.selectbox("Multiple Deliveries", [0, 1, 2, 3])
festival = st.selectbox("Festival Ongoing?", ['No', 'Yes'])
city = st.selectbox("City Type", ['Rural', 'Semi-Urban', 'Urban'])

# --- One-Hot Encoding Setup ---
input_features = {
    'Delivery_person_Age': age,
    'Delivery_person_Ratings': rating,
    'Distance_km': distance,
    'order_prepare_time': prep_time,

    # Weather Conditions
    'weather_condition_Fog': int(weather == 'Fog'),
    'weather_condition_Sandstorms': int(weather == 'Sandstorms'),
    'weather_condition_Stormy': int(weather == 'Stormy'),
    'weather_condition_Sunny': int(weather == 'Sunny'),
    'weather_condition_Windy': int(weather == 'Windy'),

    # Traffic (High = baseline)
    'Road_traffic_density_Jam ': int(traffic == 'Jam'),
    'Road_traffic_density_Low ': int(traffic == 'Low'),
    'Road_traffic_density_Medium ': int(traffic == 'Medium'),

    # Order Type (Buffet = baseline)
    'Type_of_order_Drinks ': int(order_type == 'Drinks'),
    'Type_of_order_Meal ': int(order_type == 'Meal'),
    'Type_of_order_Snack ': int(order_type == 'Snack'),

    # Vehicle Type (electric scooter = baseline)
    'Type_of_vehicle_motorcycle ': int(vehicle_type == 'motorcycle'),
    'Type_of_vehicle_scooter ': int(vehicle_type == 'scooter'),

    # Multiple Deliveries (0 = baseline)
    'multiple_deliveries_1': int(multi_deliv == 1),
    'multiple_deliveries_2': int(multi_deliv == 2),
    'multiple_deliveries_3': int(multi_deliv == 3),

    # Festival
    'Festival_Yes ': int(festival == 'Yes'),

    # City (Rural = baseline)
    'City_Semi-Urban': int(city == 'Semi-Urban'),
    'City_Urban': int(city == 'Urban')
}

# Create DataFrame
input_df = pd.DataFrame([input_features])[expected_features]  # Ensures correct column order

# Prediction button
if st.button("Predict Delivery Time"):
    prediction = loaded_model.predict(input_df)[0]
    st.subheader(":stopwatch: Predicted Delivery Time")
    st.success(f"{prediction:.2f} minutes")