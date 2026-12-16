fig = px.scatter_map(
    df,
    lat="latitude",
    lon="longitude",
    hover_name="city",
    hover_data=["temperature", "wind"],
    zoom=2
)

st.plotly_chart(fig)