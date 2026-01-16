import streamlit as st #web app framework
import time #for creating delays
from datetime import datetime
from data_source import DataSource #our data-fetching class
from charts import ChartGenerator #charts creation class

st.set_page_config(
    page_title="My First Real-time Dashboard",
    page_icon="📊", #browser tab icon
    layout="wide", #use full width of the page
    initial_sidebar_state="expanded" #showing sidebar by default
)

def main():

    st.title("📊 My First Real-time Dashboard") 
    st.markdown("Welcome to live-data visualization!")
    st.markdown("---") #horizontal line

    st.sidebar.header("Settings")
    st.sidebar.write("Use these controls to customize the dashboard.")

    auto_refresh = st.sidebar.checkbox(
        "Enable Auto Resfresh", 
        value=True,
        help="Automatically refresh data every minute"
    )

    refresh_interval = st.sidebar.slider(
        "Update Every (seconds)",
        min_value=5,
        max_value=30,
        value=10,
        help="How often to refresh data"
    )

    st.sidebar.markdown("### What This Dashboard Shows:")
    st.sidebar.write("Live cryptocurrency prices")
    st.sidebar.write("Weather information")
    st.sidebar.write("Data updates automatically")

    data_source = DataSource() #data-fetching object
    chart_creator = ChartGenerator() #chart-creating object

    status_container = st.empty() #show status messages
    metrics_container = st.empty() #show summary metrics
    crypto_container = st.empty() #show crypto chart
    weather_container = st.empty() #show weather info

    update_count = 0

    while auto_refresh:
        update_count += 1

        #show status message
        with status_container.container():
            st.info(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} (Update #{update_count})")

        with metrics_container.container():
            crypto_data = data_source.get_crypto_prices()
            chart_creator.create_summary_metrics(crypto_data)

        with crypto_container.container():
            st.subheader("💰 Cryptocurrency Prices")
            crypto_data = data_source.get_crypto_prices()
            crypto_chart = chart_creator.create_crypto_price_chart(crypto_data)
            st.plotly_chart(crypto_chart, use_container_width=True)

        if not crypto_data.empty:
            crypto_chart = chart_creator.create_crypto_price_chart(crypto_data)
            st.plotly_chart(crypto_chart, use_container_width=True)

            with st.expander("📊 View raw data"):
                st.dataframe(crypto_data['name', 'price', 'change'])

        else:
            st.warning("⚠ No cryptocurrency data available at the moment. Please try again.")

        st.subheader("🌤️ Weather Information")
        chart_creator.create_weather_display(weather_data)

        col1, col2 = st.columns(2)
      
            
            
        with weather_container.container():
            st.subheader("🌤️ Weather Information")
            weather_data = data_source.get_weather_data()
            chart_creator.create_weather_display(weather_data)
        
        st.markdown(f"**Total Updates:** {update_count}")
        st.markdown(f"**Next update in:** {refresh_interval} seconds")

        if auto_refresh:
            time.sleep(refresh_interval)
        else:
            break

        if not auto_refresh:
            st.info("Auto-refresh disabled. Click button below to update data manually.")
            if st.button("Refresh Data Now"):
                st.experimental_rerun() #restart the app to refresh data

if __name__ == "__main__":
    main()



