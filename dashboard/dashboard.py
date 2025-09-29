import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Set style seaborn
sns.set(style='dark')

# Menyiapkan data hour_df
hour_df = pd.read_csv("data\hour.csv")
drop_col2 = ['weathersit', 'temp', 'atemp', 'hum', 'windspeed', 'registered', 'casual']

# menghapus kolom yang tidak digunakan
for i in hour_df.columns:
    if i in drop_col2:
        hour_df.drop(labels=i, axis=1, inplace=True)

# mengubah nama kolom
hour_df.rename(columns={
    'instant' : 'no',
    'dteday' : 'dateday',
    'yr': 'year',
    'mnth': 'month',
    'hr': 'hour',
    'cnt': 'total_count'
}, inplace=True)

# Mengubah bulan, musim, tahun, dan hari menjadi data category
hour_df['month'] = hour_df['month'].map({
    1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
    7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
})

hour_df['season'] = hour_df['season'].map({
    1: 'Spring', 2: 'Summer', 3: 'Fall', 4: 'Winter'
})

hour_df['year'] = hour_df['year'].map({
    0: '2021', 1: '2022'})

hour_df['weekday'] = hour_df['weekday'].map({
    0: 'Sun', 1: 'Mon', 2: 'Tue', 3: 'Wed', 4: 'Thu', 5: 'Fri', 6: 'Sat'
})

#Menyiapkan data day_df
day_df = pd.read_csv("data\day.csv")
drop_col1 = ['weathersit', 'casual', 'atemp', 'hum', 'registered', 'workingday','holiday'] 


for i in day_df.columns:
    if i in drop_col1:
        day_df.drop(labels=i, axis=1, inplace=True)

day_df.head()

# mengubah nama kolom day_df
day_df.rename(columns={
    'instant' : 'no',
    'yr': 'year',
    'mnth': 'month',
    'hr': 'hour',
    'cnt': 'total_count'
}, inplace=True)

day_df.head()


# menyiapkan function helper
def create_byhour_df(df):
    hourly = df.groupby(by=["hour"]).agg({
    "total_count": "sum"
    }).reset_index()
    
    return hourly


def create_byseason_df(df):
    season = df.groupby(by=["season"]).agg({
    "total_count": "sum"
    }).reset_index()
    
    return season

def create_bymonth_df(df):
    month = df.groupby(by=["month"]).agg({
    "total_count": "sum"
    }).reset_index()
    return month

def create_bywind_df(df):
    wind = df.groupby(by=["windspeed"]).agg({
    "total_count": "sum"
    }).reset_index()
    return wind

hourly_df = create_byhour_df(hour_df)
season_df = create_byseason_df(hour_df)
month_df = create_bymonth_df(hour_df)
wind_df = create_bywind_df(day_df)


# Streamlit app
st.header(':green[Data penyewaan sepeda] :bike:', divider='rainbow')
st.image('https://images.adsttc.com/media/images/5189/8106/b3fc/4b6e/2900/0020/large_jpg/taestall_st_paul_mn.jpg?1367965955', caption='Penyewaan Sepeda')


st.subheader('Visualisasi penyewaan Sepeda dalam setiap jam, musim dan Bulan')

# Total Penyewa
total_rentals = hour_df['total_count'].sum()
st.write(f"Total Penyewa: {total_rentals}")

#1
st.subheader('1. Jam berapa terjadi puncak dan penurunan jumlah penyewaan sepeda dalam satu hari?')
col1, col2 = st.columns(2)
with col1:
    st.subheader("Visualisasi Line Chart")
    fig_hourly, ax_hourly = plt.subplots(figsize=(10, 6))
    sns.lineplot(data=hourly_df, x='hour', y='total_count', marker='o',  linewidth=2,color="#808000")
    plt.title("Penyewaan sepeda Per jam dalam 1 hari", loc="center", fontsize=20)
    plt.xticks(fontsize=10)
    plt.yticks(fontsize=10)
    plt.xlabel('Jam')
    plt.ylabel('Jumlah Penyewaan sepeda')
    plt.grid(True)
    st.pyplot(fig_hourly)
with col2:
    st.subheader('Visualisasi Bar Chart')
    fig_hourly, ax_hourly = plt.subplots(figsize=(10, 6))
    sns.barplot(data=hourly_df, x='hour', y='total_count', color="#808000")
    plt.title('Penyewaan Sepeda per Jam')
    plt.xlabel('Jam')
    plt.ylabel('Jumlah Penyewaan')
    plt.grid(True)
    st.pyplot(fig_hourly)

# Insight per Jam
st.write("Pada visualisasi per jam, Puncak penyewaan sepeda terbanyak di jam 17.00 dan penyewaan terendah di jam 4.00 dalam satu hari. Hal ini dapat terjadi karena beberapa faktor seperti aktivitas harian masyarakat atau cuaca di setiap harinya.")
         
#2
st.subheader('2. Pada Musim apa yang memiliki jumlah penyewaan sepeda tertinggi dan terendah?')
st.subheader('Visualisasi Bar Chart')

fig_season, ax_season = plt.subplots(figsize=(10, 6))
sns.barplot(data=season_df, x='season', y='total_count', palette=["#568203", "#808000", "#87a96b", "#4f7942"])
plt.title('Penyewaan Sepeda per Musim')
plt.xlabel('Musim')
plt.ylabel('Jumlah Penyewaan')
plt.grid(True)
st.pyplot(fig_season)

# Insight per Musim
st.write("Pada Visualisasi bar chart di atas musim yangg memiliki penyewaan sepeda tertinggi adalah musim Fall/gugur dan penyewaan terendah terdapat di musin spring/semi")

#3
#Line Chart
st.subheader('3. Bulan apa yang memiliki jumlah penyewaan sepeda terendah dalam satu tahun?')
hour_df['month'] = pd.Categorical(hour_df['month'],
      categories= ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    ordered=True)

col1, col2 = st.columns(2)
with col1:
    user_by_month = hour_df.groupby('month')['total_count'].sum().reset_index()
    st.subheader('Visualisasi Line Chart')
    fig_month, ax_month = plt.subplots(figsize=(10, 6))
    sns.lineplot(x='month', y='total_count', data=user_by_month, marker='o', color='#808000')
    plt.title('Penyewaan Sepeda per bulan')
    plt.xlabel('Bulan')
    plt.ylabel('Jumlah Penyewaan')
    plt.grid(True)
    st.pyplot(fig_month)

with col2:
    user_by_month = hour_df.groupby('month')['total_count'].sum().reset_index()
    st.subheader('Visualisasi per Bulan')
    fig_month, ax_month = plt.subplots(figsize=(10, 6))
    sns.barplot(x='month', y='total_count', data=user_by_month, palette='viridis')
    plt.title('Penyewaan Sepeda per bulan')
    plt.xlabel('Bulan')
    plt.ylabel('Jumlah Penyewaan')
    plt.grid(True)
    st.pyplot(fig_month)

#Insight per bulan (Penurunan)
st.write("Pada Visualisasi di atas jumlah penyewaan sepeda paling sedikit terdapat pada bulan januari kisaran 140000 penyewaan.")
    

#Scatter Plot Wind speed dan Jumlah Penyewaan 
st.subheader('4. Apakah terdapat hubungan antara kecepatan angin (WindSpeed) dengan jumlah penyewaan sepeda?')
st.subheader('Visualisasi Hubungan Windspeed dan Jumlah Penyewaan')

fig_wind = plt.figure(figsize=(10, 6))
sns.regplot(x = 'windspeed', y = 'total_count', data = day_df, scatter_kws = {'alpha':0.1}, line_kws = {'color': 'red'})
plt.title('Hubungan Antara Wind Speed and Jumlah Penyewaan Sepeda')
plt.xlabel('Wind Speed (kph)')
plt.ylabel('Jumlah Penyewaan')
plt.grid(True)
st.pyplot(fig_wind)

correlation = day_df['windspeed'].corr(day_df['total_count'])
print("Koefisien Korelasi Pearson antara Suhu dan Jumlah Penyewaan Sepeda:", correlation)

st.write("Pada visualisasi scatter plot diatas menunjukan sebuah garis merah yang cenderung datar menurun bisa diartikan bahwa tidak ada hubungan antara penyewaan dengan kecepatan angin. Hasil dari perhitungan uji korelasi pun sebesar -0.23454499742166993 yang menunjukan ada hubungan negatif yang lemah")
