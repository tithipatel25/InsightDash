import plotly.graph_objects as go #main plotting library
import streamlit as st #web app framework

class ChartGenerator:
    def create_crypto_chart(self, crypto_data):
        if crypto_data.empty:
            return go.Figure() #return empty chart if no data
        
        fig = go.Figure() #create a new figure (empty chart container)

        #the following code represents actual data points
        fig.add_trace(go.Bar( #add bars to our chart
            x=crypto_data['name'], #x-axis is cryptocurrency names
            y=crypto_data['price'], #y-axis is prices
            text = [f"${price:,.2f}" for price in crypto_data['price']], #text on the bars
            textposition='auto', #automatically position text
            marker_color=[
                'green' if change >= 0 else 'red'
                for change in crypto_data['change']
            ],
            name = 'Cryptocurrency Prices'
        ))

        fig.update_layout( #customizing chart appearance
            title = 'Cryptocurrency Prices', #chart title
            xaxis_title = 'Cryptocurrency', #x-axis title
            yaxis_title = 'Price (CAD)', #y-axis title
            height=400,
            template='plotly_dark'
        )

        return fig
    
    def display_weather_info(self, weather_data):
        
        col1, col2, col3, = st.columns(3) #create three columns for layout

        with col1:
            st.metric(
                label="Temperature", #what we're showing
                value=f"{weather_data['temperature']} °C", #value to display
                delta=None #no change indicator for now
            )
        
        with col2:
            st.metric(
                label="Humidity", 
                value=f"{weather_data['humidity']} %", 
                delta=None 
            )

        with col3:
            st.write (f"**City:** {weather_data['city']}")
            st.write (f"**Weather:** {weather_data['description']}")

    def create_summary_metrics(self, crypto_data): #create summary info about our data
        if not crypto_data.empty:
            avg_change = crypto_data['change'].mean() #calculate average change
            
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    label="Cryptocurrencies Tracked", 
                    value=len(crypto_data), 
                    delta=None 
                )

            with col2:
                st.metric(
                    label="Average 24h Change", 
                    value=f"{avg_change:.2f} %", 
                    delta=None 
                )

            with col3:
                current_time = crypto_data('time').iloc[0]
                st.metric(
                    label="Last Updated", 
                    value=current_time.strftime("%H:%M:%S"), 
                    delta=None 
                )

