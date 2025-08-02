import streamlit as st
import joblib
import pandas as pd
import numpy as np

#configure main page
st.set_page_config(
    page_title="Carbon Footprint Calculator",
    page_icon="🌱",
    layout="wide"
)

#custom CSS for dark green theme
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #064e3b 0%, #065f46 100%);
        color: #d1fae5;
    }
    
    .main-header {
        background: linear-gradient(90deg, #059669, #10b981);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.3);
    }
    
    .section-header {
        background: linear-gradient(90deg, #047857, #059669);
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #10b981;
        color: white;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #047857, #059669);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.2);
        border: 1px solid #10b981;
        text-align: center;
        color: white;
    }
    
    .recommendation-box {
        background: linear-gradient(135deg, #92400e, #b45309);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 3px solid #f59e0b;
        color: #fef3c7;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #10b981, #059669) !important;
        color: white !important;
        border-radius: 25px;
        border: none;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #059669, #047857) !important;
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(16, 185, 129, 0.4);
    }
    
    /* Fix input styling */
    .stSelectbox > div > div {
        background-color: #1f2937 !important;
        border: 2px solid #10b981 !important;
        border-radius: 8px;
        color: #d1fae5 !important;
    }
    
    .stSelectbox > div > div > div {
        color: #d1fae5 !important;
    }
    
    .stNumberInput > div > div > input {
        background-color: #1f2937 !important;
        border: 2px solid #10b981 !important;
        border-radius: 8px;
        color: #d1fae5 !important;
    }
    
    /* Fix slider styling */
    .stSlider > div > div > div > div {
        background-color: #10b981 !important;
    }
    
    .stSlider > div > div > div {
        background-color: #374151 !important;
    }
    
    /* Text colour fixes */
    h1, h2, h3 {
        color: #d1fae5 !important;
    }
    
    h4, h5, h6 {
        color: #a7f3d0 !important;
    }
    
    .stMarkdown p, .stText, label {
        color: #d1fae5 !important;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        background-color: transparent !important;
        justify-content: center;
        gap: 1rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #d1fae5 !important;
        background-color: #374151 !important;
        border-radius: 25px !important;
        padding: 0.5rem 1.5rem !important;
        border: 2px solid #10b981 !important;
        margin: 0 0.5rem !important;
        width: auto !important;
        min-width: auto !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #10b981 !important;
        color: white !important;
        border: 2px solid #10b981 !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #047857 !important;
        color: white !important;
    }
    
    /* Success/Info/Warning boxes */
    .stSuccess, .stInfo, .stWarning, .stError {
        background-color: rgba(16, 185, 129, 0.1) !important;
        border: 1px solid #10b981 !important;
        color: #d1fae5 !important;
    }
    
    /* Environmental message */
    .eco-message {
        background: linear-gradient(90deg, #064e3b, #047857);
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #22c55e;
        color: #a7f3d0;
        text-align: center;
    }
    
    /* Remove copy link icons */
    .element-container .stMarkdown .stCopyButton,
    .stMarkdown h1 .stCopyButton,
    .stMarkdown h2 .stCopyButton,
    .stMarkdown h3 .stCopyButton,
    .stMarkdown h4 .stCopyButton,
    .stMarkdown h5 .stCopyButton,
    .stMarkdown h6 .stCopyButton {
        display: none !important;
    }
    
    /* High impact metric card styling */
    .metric-card-high {
        background: linear-gradient(135deg, #dc2626, #b91c1c) !important;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(220, 38, 38, 0.3);
        border: 1px solid #ef4444;
        text-align: center;
        color: white;
    }
    
    .metric-card-very-high {
        background: linear-gradient(135deg, #991b1b, #7f1d1d) !important;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(153, 27, 27, 0.4);
        border: 1px solid #dc2626;
        text-align: center;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    model = joblib.load('final_model.pkl')
    return model

model = load_model()

#header with message
st.markdown("""
<div class="eco-message">
    💚 This dark theme uses less energy and is more environmentally friendly!
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1 style="color: white; margin: 0;">🌱 Carbon Footprint Calculator</h1>
    <p style="color: #d1fae5; font-size: 1.2em; margin: 0.5rem 0 0 0;">
        Discover your environmental impact and get personalised tips to live more sustainably
    </p>
</div>
""", unsafe_allow_html=True)

#navigation tabs
tab1, tab2 = st.tabs(["🌱 Calculate Footprint", "📚 Learn More"])

with tab1:
    st.markdown('<div class="section-header"><h2 style="margin: 0; color: white;">🌱 Your Lifestyle Assessment</h2></div>', unsafe_allow_html=True)
    
    #transport section
    with st.container():
        st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">🚗 Transport & Travel</h3></div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            transport = st.selectbox('How do you usually get around?', 
                                   ['private', 'public', 'walk/bicycle'])
            vehicle_type = st.selectbox('What type of vehicle do you own?', 
                                       ['None', 'petrol', 'diesel', 'hybrid', 'lpg', 'electric'])
        with col2:
            monthly_distance = st.number_input('Monthly driving distance (km)', 
                                             value=0, min_value=0, max_value=10000)
            air_travel = st.selectbox('How often do you fly?', 
                                    ['never', 'rarely', 'frequently', 'very frequently'])

    #home and energy section
    with st.container():
        st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">🏠 Home & Energy</h3></div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            heating_source = st.selectbox('How do you heat your home?', 
                                        ['natural gas', 'electricity', 'wood', 'coal'])
            energy_efficiency = st.selectbox('Is your home energy efficient?', 
                                           ['No', 'Sometimes', 'Yes'])
        with col2:
            tv_hours = st.number_input('Daily screen time (hours)', value=4.0, min_value=0.0, max_value=24.0)
            internet_hours = st.number_input('Daily internet use (hours)', value=2.0, min_value=0.0, max_value=24.0)

    #lifestyle section
    with st.container():
        st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">🌿 Lifestyle Choices</h3></div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            diet = st.selectbox('Diet type', ['omnivore', 'vegetarian', 'pescatarian', 'vegan'])
            shower_freq = st.selectbox('Shower frequency', 
                                     ['daily', 'twice a day', 'more frequently', 'less frequently'])
        with col2:
            social_activity = st.selectbox('How often do you go out socially?', 
                                         ['never', 'sometimes', 'often'])
            grocery_bill = st.number_input('Monthly grocery bill ($)', value=200, min_value=0, max_value=2000)
        with col3:
            new_clothes = st.number_input('New clothes per month', value=1, min_value=0, max_value=50)
            body_type = st.selectbox('Body type', ['normal', 'overweight', 'obese', 'underweight'])

    #environmental habits section
    with st.container():
        st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">♻️ Environmental Habits</h3></div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            recycling_count = st.slider('Types of materials you recycle', 
                                       min_value=0, max_value=5, value=2)
            cooking_methods = st.slider('Different cooking methods you use', 
                                      min_value=0, max_value=5, value=2)
        with col2:
            waste_bag_size = st.selectbox('Weekly bin bag size', 
                                        ['small', 'medium', 'large', 'extra large'])
            waste_count = st.number_input('Bin bags per week', value=3, min_value=0, max_value=20)

    #gender selection
    sex = st.selectbox('Gender', ['female', 'male'])

    st.markdown("<br>", unsafe_allow_html=True)
    
    #calculate button
    if st.button('Calculate My Carbon Footprint!', type='primary'):
        input_data = {
            'Monthly Grocery Bill': [grocery_bill],
            'Vehicle Monthly Distance Km': [monthly_distance],
            'Waste Bag Weekly Count': [waste_count],
            'How Long TV PC Daily Hour': [tv_hours],
            'How Many New Clothes Monthly': [new_clothes],
            'How Long Internet Daily Hour': [internet_hours],
            'Recycling_Count': [recycling_count],
            'Cooking_Methods_Count': [cooking_methods]
        }
        
        #one-hot encoding for all categorical features
        for bt in ['normal', 'obese', 'overweight', 'underweight']:
            input_data[f'Body Type_{bt}'] = [1 if body_type == bt else 0]
        
        for s in ['female', 'male']:
            input_data[f'Sex_{s}'] = [1 if sex == s else 0]
        
        for d in ['omnivore', 'pescatarian', 'vegan', 'vegetarian']:
            input_data[f'Diet_{d}'] = [1 if diet == d else 0]
        
        for sf in ['daily', 'less frequently', 'more frequently', 'twice a day']:
            input_data[f'How Often Shower_{sf}'] = [1 if shower_freq == sf else 0]
        
        for hs in ['coal', 'electricity', 'natural gas', 'wood']:
            input_data[f'Heating Energy Source_{hs}'] = [1 if heating_source == hs else 0]
        
        for t in ['private', 'public', 'walk/bicycle']:
            input_data[f'Transport_{t}'] = [1 if transport == t else 0]
        
        for vt in ['None', 'diesel', 'electric', 'hybrid', 'lpg', 'petrol']:
            input_data[f'Vehicle Type_{vt}'] = [1 if vehicle_type == vt else 0]
        
        for sa in ['never', 'often', 'sometimes']:
            input_data[f'Social Activity_{sa}'] = [1 if social_activity == sa else 0]
        
        for af in ['frequently', 'never', 'rarely', 'very frequently']:
            input_data[f'Frequency of Traveling by Air_{af}'] = [1 if air_travel == af else 0]
        
        for ws in ['extra large', 'large', 'medium', 'small']:
            input_data[f'Waste Bag Size_{ws}'] = [1 if waste_bag_size == ws else 0]
        
        for ee in ['No', 'Sometimes', 'Yes']:
            input_data[f'Energy efficiency_{ee}'] = [1 if energy_efficiency == ee else 0]
        
        input_df = pd.DataFrame(input_data)
        
        try:
            prediction = model.predict(input_df)
            predicted_emissions = prediction[0]
            
            #results section
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-header"><h2 style="margin: 0; color: white;">🌱 Your Results</h2></div>', unsafe_allow_html=True)
            
            #category determination
            if predicted_emissions < 1500:
                st.success(f'🌟 Excellent! Your annual carbon footprint is {predicted_emissions:.0f} kg CO₂')
                emoji, category, colour, card_class = '🌟', 'Low', '#22c55e', 'metric-card'
            elif predicted_emissions < 2500:
                st.info(f'🌿 Good job! Your annual carbon footprint is {predicted_emissions:.0f} kg CO₂')
                emoji, category, colour, card_class = '🌿', 'Medium', '#3b82f6', 'metric-card'
            elif predicted_emissions < 3500:
                st.warning(f'⚠️ Room for improvement! Your annual carbon footprint is {predicted_emissions:.0f} kg CO₂')
                emoji, category, colour, card_class = '⚠️', 'High', '#dc2626', 'metric-card-high'
            else:
                st.error(f'🚨 This is quite concerning! Your annual carbon footprint is {predicted_emissions:.0f} kg CO₂')
                emoji, category, colour, card_class = '🚨', 'Very High', '#991b1b', 'metric-card-very-high'
            
            #metrics display
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                <div class="{card_class}">
                    <h3 style="color: {colour}; margin: 0;">{emoji}</h3>
                    <h4 style="color: white; margin: 0;">{category} Impact</h4>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="{card_class}">
                    <h3 style="color: white; margin: 0;">{predicted_emissions:.0f}</h3>
                    <h4 style="color: #d1fae5; margin: 0;">kg CO₂/year</h4>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="{card_class}">
                    <h3 style="color: white; margin: 0;">{predicted_emissions/365:.1f}</h3>
                    <h4 style="color: #d1fae5; margin: 0;">kg CO₂/day</h4>
                </div>
                """, unsafe_allow_html=True)
            
            #personalised recommendations
            st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">💚 Personalised Tips for You</h3></div>', unsafe_allow_html=True)
            
            recommendations = []
            
            if monthly_distance > 500:
                recommendations.append('🚲 **Transport**: Try cycling, walking, or public transport for shorter journeys')
            
            if air_travel in ['frequently', 'very frequently']:
                recommendations.append('✈️ Flying: Consider combining trips or exploring local destinations')
            
            if diet == 'omnivore':
                recommendations.append('🌱 Diet: Try "Meatless Monday" or plant-based meals a few times a week')
            
            if energy_efficiency == 'No':
                recommendations.append('🏠 Home: Small changes like LED bulbs and turning off lights when not in use helps a lot!')
            
            if recycling_count < 3:
                recommendations.append('♻️ Recycling: Every material you recycle makes a difference!')
            
            if not recommendations:
                recommendations.append('🌟 Well done! You\'re already making great choices for the planet')
            
            for rec in recommendations:
                st.markdown(f'<div class="recommendation-box">{rec}</div>', unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f'Oops! Something went wrong: {str(e)}')

with tab2:
    st.markdown('<div class="section-header"><h2 style="margin: 0; color: white;">🌱 Understanding Carbon Footprints</h2></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### What is a Carbon Footprint? 🌍
        Your carbon footprint measures the total greenhouse gases your lifestyle produces each year. 
        It's like your environmental "shadow" - showing how your daily choices impact our planet.
        
        ### Why Does It Matter? 💚
        Understanding your footprint helps you make informed choices that benefit both you and the environment. 
        Small changes can make a big difference when we all work together!
        """)
    
    with col2:
        st.markdown("""
        ### Emission Categories 📊
        - **🌟 Low**: Under 1,500 kg CO₂/year - You're doing a good job being environmentally friendly!
        - **🌿 Medium**: 1,500-2,500 kg CO₂/year - Great foundation to build on!
        - **🌼 High**: 2,500-3,500 kg CO₂/year - Room for positive changes
        - **🌺 Very High**: Over 3,500 kg CO₂/year - Lots of opportunity to help the planet
        """)
    
    st.markdown('<div class="section-header"><h3 style="margin: 0; color: white;">🌿 Biggest Impact Areas</h3></div>', unsafe_allow_html=True)
    
    impact_cols = st.columns(4)
    
    with impact_cols[0]:
        st.markdown("""
        **🚗 Transport**
        - Use public transport
        - Walk or cycle more
        - Consider electric vehicles
        - Work from home when possible
        """)
    
    with impact_cols[1]:
        st.markdown("""
        **✈️ Travel**
        - Fly less frequently
        - Choose direct flights
        - Explore local destinations
        - Consider train travel (when possible)
        """)
    
    with impact_cols[2]:
        st.markdown("""
        **🏠 Home Energy**
        - Switch to renewables
        - Use energy-efficient appliances
        - Unplug devices when not in use
        """)
    
    with impact_cols[3]:
        st.markdown("""
        **🥗 Food Choices**
        - Eat less meat
        - Choose local produce
        - Reduce food waste
        - Grow your own herbs
        """)