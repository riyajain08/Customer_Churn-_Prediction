import pandas as pd
import streamlit as st
import pickle


def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css("static/css/style.css")


try:
    features=pickle.load(open('features.pkl','rb'))
    model=pickle.load(open('model.pkl','rb'))
except FileNotFoundError:
    st.error("Model and features file (features.pkl ,model.pkl) does not found.Please ensure there are in the same direcotry")
    st.stop()
except Exception as e:
    st.error(f"An error occured during the model loading:{e}")
    st.stop()
    
    
    
st.set_page_config(
    page_title="Telecom Churn Analysis",
    layout="wide"
)

st.markdown('<div class="main-header">📞 Telecom Churn Prediction</div>', unsafe_allow_html=True)
st.info("Input the customers details below:")

with st.form(key='Churn_prediction_form'):
    st.markdown('<h3 class="subheader"> Customer profile & financials</h3>',unsafe_allow_html=True)
    
    
    col1,col2,col3=st.columns(3)
    
    
    with col1:
        st.subheader("Demographics")
        gender=st.selectbox("Gender",["Male","Feamle"],help="Customer's gender.")
        Partner=st.selectbox("Partner Status",["Yes","No"],help="Does the sustomer have a partner?")
        Dependents=st.selectbox("Dependents Status",["Yes","No"],help="Does the customer have dependents?")
        SeniorCitizen=st.selectbox("Senior Citizen",["Yes","No"],help='Is the customer a senior citizen?')
        
    with col2:
        st.subheader("Tenure & Contract")
        Contract=st.selectbox("Contract Type",["Month-to-month","One year","Two year"],help="The type of contract did you have?")
        tenure_group=st.selectbox("Tenure Group(Months)",[
            "0-12","13-24","25-36","37-48","49-60","61-72"
        ],help="Cateegorized group of how long the customer has stayed with the company.")
        PaperlessBilling=st.selectbox("Paperless Billing",["Yes","No"],help="Is the customer using the paperless billing?")


    with col3:
        st.subheader("Charges")
        MonthlyCharges=st.number_input(
            "Monthly Charges",help="The amount charged to the customer monthly?" 
        )
        TotalCharges=st.number_input(
            "Total Charges ",
            help="The total amount charged to the customer so far."
        )
        PaymentMethod=st.selectbox("Payment Method",[
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
            ],help="Customer's current payment method")
        
        
    st.markdown('<h3 class="subheader">Service Subscription </h3>',unsafe_allow_html=True)
    
    col4,col5,col6=st.columns(3)
    
    
    with col4:
        st.subheader("Core Services")
        PhoneService=st.selectbox("Phone Service ",["Yes","No"],help="Does the customer have the phone service?")
        MultipleLines=st.selectbox("Multiple Lines",["No","yes","No phone service"],help="Does the Customer have multilines?")
        InternetService=st.selectbox("Internet Service Type",["DSL","Fiber optic","No"],help="Type of  internet service did the customer have?")
        
    with col5:
        st.subheader("Security and storage")
        OnlineSecurity=st.selectbox("Online Security",["Yes","No","No internet service"],help="Has an online security service?")
        OnlineBackup=st.selectbox("Online Backup",["Yes","No","No internet service"],help="Has an online backup package?")
        DeviceProtection=st.selectbox("Device Protection",["Yes","No","No internet service"],help="Has device protection?")
        
    with col6:
        st.subheader("Support & Entertainment")
        TechSupport=st.selectbox("Tech Support",["Yes","No","No internet service"],help="Has an online security?")
        StreamingTV=st.selectbox("Streaming TV",["Yes","No","No internet service"],help="Subscribed to streaming TV subscription?")
        StreamingMovies=st.selectbox("Streaming Movies",["Yes","No","No internet service"],help="Subscribed to streaming movies?")
        
        
    submit_button=st.form_submit_button(label='Predict customer churn')
    
    if submit_button:
    
        input_data={
        'SeniorCitizen':SeniorCitizen,
        'MonthlyCharges':MonthlyCharges,
        'TotalCharges':TotalCharges,
        'gender':gender,
        'Partner':Partner,
        'Dependents':Dependents,
        'PhoneService': PhoneService,
         'MultipleLines':MultipleLines,
         'InternetService':InternetService,
         'OnlineSecurity':OnlineSecurity,
         'OnlineBackup':OnlineBackup,
         'DeviceProtection':DeviceProtection,
         'TechSupport':TechSupport,
         'StreamingTV':StreamingTV,
         'StreamingMovies': StreamingMovies,
         'Contract':Contract,
         'PaperlessBilling':PaperlessBilling,
         'PaymentMethod':PaymentMethod,
         'tenure_group': tenure_group,
        }   
     
        df=pd.DataFrame([input_data])

        df_encoded=pd.get_dummies(df,drop_first=False)

        for col in features:
            if col not in df_encoded.columns:
             df_encoded[col]=0
        
        
        df_encoded=df_encoded[features]


        try:
            with st.spinner("Calculating prediction..."):
                prediction = model.predict(df_encoded)[0]
                probability = model.predict_proba(df_encoded)[0][1]
            

            st.markdown("## Prediction Result")
            if prediction == 1:
              st.error(f"**High Churn Risk!**\n\nThe model predicts this customer is likely to **CHURN**.\n\n**Churn Probability:** `{probability:.2f}`")
            else:
              st.success(f"**Low Churn Risk!**\n\nThe model predicts this customer will **STAY**.\n\n**Churn Probability:** `{probability:.2f}`")

            st.balloons()
        
        except Exception as e:
           st.error(f"An error occurred during prediction: {e}")
