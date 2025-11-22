import streamlit as st
import pandas as pd
import plotly.graph_objects as go

df = pd.read_csv('youtube_video.csv')

st.title("Channel Comparison Tool")


selected_channels = st.multiselect(
    "Select Channels to Compare",
    options=df['channel_name'].unique(),
    default=df['channel_name'].unique()[:3]
)

if len(selected_channels) > 1:
    comparison_data = []
    for channel in selected_channels:
        channel_data = df[df['channel_name'] == channel]
        comparison_data.append({
            'Channel': channel,
            'Avg Views': channel_data['view_count'].mean(),
            'Avg Likes': channel_data['like_count'].mean(),
            'Avg Comments': channel_data['comment_count'].mean(),
            'Video Count': len(channel_data)
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    fig = go.Figure()
    
    for idx, row in comparison_df.iterrows():
        fig.add_trace(go.Scatterpolar(
            r=[row['Avg Views']/1000, row['Avg Likes'], 
               row['Avg Comments'], row['Video Count']],
            theta=['Views (000s)', 'Likes', 'Comments', 'Video Count'],
            fill='toself',
            name=row['Channel']
        ))
    
    st.plotly_chart(fig)
