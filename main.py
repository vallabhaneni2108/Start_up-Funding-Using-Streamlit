import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout='wide')

df=pd.read_csv('startup cleaned.csv')
#  st.dataframe(df) if you want you can display it
df['date']=pd.to_datetime(df['date'],format='mixed',dayfirst=True) # investor analysis
df['year']=df['date'].dt.year # overall analysis
df['month']=df['date'].dt.month # overall analysis

def load_overall_analysis():
    st.title('Overall Analysis')

    # total invested amount
    total = round(df['amount'].sum())
    # max amount infused in a startup
    max_funding = df.groupby('startup')['amount'].max().sort_values(ascending=False).head(1).values[0]
    # avg ticket size
    avg_funding = df.groupby('startup')['amount'].sum().mean()
    # total funded startups
    num_startups = df['startup'].nunique()

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.metric('Total',str(total) + ' Cr')
    with col2:
        st.metric('Max', str(max_funding) + ' Cr')

    with col3:
        st.metric('Avg',str(round(avg_funding)) + ' Cr')

    with col4:
        st.metric('Funded Startups',num_startups)

    st.header('MoM graph')
    selected_option = st.selectbox('Select Type',['Total','Count'])
    if selected_option == 'Total':
        temp_df = df.groupby(['year', 'month'])['amount'].sum().reset_index()
    else:
        temp_df = df.groupby(['year', 'month'])['amount'].count().reset_index()

    temp_df['x_axis'] = temp_df['month'].astype('str') + '-' + temp_df['year'].astype('str')

    fig6, ax6 = plt.subplots()
    ax6.plot(temp_df['x_axis'], temp_df['amount'])

    st.pyplot(fig6)




# startup point of view
def load_startup_details(company):

    startup_df = df[df['startup'] == company]

    # Basic Information
    st.header(company) # startup name

    st.write("Industry :", startup_df.iloc[0]['vertical'])
    st.write("Sub Industry :", startup_df.iloc[0]['subvertical'])
    st.write("City :", startup_df.iloc[0]['city'])

    # Funding History
    st.subheader("Funding History")

    st.dataframe(
        startup_df[['date','investors','round','amount']]
    )

    # Total Funding
    st.subheader("Total Funding")

    st.write(startup_df['amount'].sum(),"Cr")

    # Funding Rounds
    st.subheader("Funding Rounds")

    st.write(startup_df['round'].shape[0])

    # Year on Year Investment
    st.subheader("Year on Year Funding")

    fig12, ax12 = plt.subplots(figsize=(8,5))

    startup_df.groupby('year')['amount'].sum().plot(ax=ax12)

    st.pyplot(fig12)

    # Top Investors
    st.subheader("Top Investors")

    investor_list = []

    for investors in startup_df['investors']:
        investor_list.extend(investors.split(','))

    investor_list = [i.strip() for i in investor_list]

    investor_series = pd.Series(investor_list).value_counts()

    st.dataframe(investor_series.reset_index())

    # Similar startups
    st.subheader("Similar Startups")

    industry = startup_df.iloc[0]['vertical']

    similar_companies = df[
        (df['vertical'] == industry) &
        (df['startup'] != company)
    ][['startup','city','amount']]

    st.dataframe(similar_companies)




# to get investor details
def load_investor_details(investor):
    # for investor name
    st.title(investor) 

    #load the last 5 recent investments
    last_five_df = df[df['investors'].str.contains(investor)].head()[['date','startup','vertical','city','round','amount']]
    st.subheader('Most Recent Investments')
    st.dataframe(last_five_df,column_config={
        'amount':st.column_config.NumberColumn(
            'amount',format='%.2f Cr'
        )
    })
    
    col1,col2=st.columns(2)
    # biggest investments
    with col1:
        big_series = df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
        st.subheader('Biggest Investments')
        #big_series['amount'] = big_series['amount'].astype(str) + 'Cr' # this is another way to do it
        #st.dataframe(big_series)
        fig, ax =plt.subplots()
        ax.bar(big_series.index,big_series.values)
        st.pyplot(fig)

    #sectors invested
    with col2:
        st.subheader('Sectors Invested in')
        vertical_series=df[df['investors'].str.contains(investor)].groupby('vertical')['amount'].sum()
        fig1, ax1 =plt.subplots(figsize=(10,10))
        ax1.pie(vertical_series,labels=vertical_series.index,autopct='%0.1f%%')
        st.pyplot(fig1)
    
    #nested columns
    # stages included
    col3,col4=st.columns(2)
    with col3:
        st.subheader('Stages Includes in')
        stage_series=df[df['investors'].str.contains(investor)].groupby('round')['amount'].sum()
        fig3, ax3 =plt.subplots(figsize=(8,8))
        ax3.pie(stage_series,labels=stage_series.index,autopct='%0.01f%%')
        st.pyplot(fig3)

    # city invested in
    with col4:
        st.subheader('City Invested in')
        city_series=df[df['investors'].str.contains(investor)].groupby('city')['amount'].sum()
        fig4, ax4 =plt.subplots()
        ax4.pie(city_series,labels=city_series.index,autopct='%0.01f%%')
        st.pyplot(fig4)

    
    # year on year investment
    df['year']= df['date'].dt.year
    year_series=df[df['investors'].str.contains(investor)].groupby('year')['amount'].sum()
    st.subheader('YoY investment')
    fig5, ax5 =plt.subplots()
    ax5.plot(year_series.index,year_series.values)
    st.pyplot(fig5)
    

    # similar investments
    st.subheader("Similar Investors")

    temp_df = df[df['investors'].str.contains(investor, na=False)] # filtering is done here

    all_investors = [] # create an empty list to store all investors

    for investors in temp_df['investors']: # it will loop through each row and add it to the all investors
        all_investors.extend(investors.split(','))

    all_investors = [i.strip() for i in all_investors]
    all_investors = [i for i in all_investors if i != investor] # it will remove selected investor if you select hp it will remove hp

    similar_investors = pd.Series(all_investors).value_counts()

    similar_df = similar_investors.reset_index() # converted from series to dataframe
    similar_df.columns = ['Investor', 'Count'] # it will create columns..you can also use set_axis to create columns along axis = 1

    st.dataframe(similar_df)





#title
st.sidebar.title('Startup Funding Analysis')

option=st.sidebar.selectbox('Select one',['overall analysis','Startup','Investor'])

if option == 'overall analysis':
    st.title('Overall Analysis')
    load_overall_analysis()

elif option == "Startup":
    st.title("Startup Analysis")

    selected_startup = st.sidebar.selectbox(
        "Select Startup",
        sorted(df['startup'].unique())
    )

    btn1 = st.sidebar.button("Find Startup Details")

    if btn1:
        load_startup_details(selected_startup)


else:
    st.title('Investor Analysis')
    selected_investor=st.sidebar.selectbox('Select Investor',sorted(set(df['investors'].str.split(',').sum())))
    btn2=st.sidebar.button('Find Investor Details')
    if btn2:
        load_investor_details(selected_investor)
    