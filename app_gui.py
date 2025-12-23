import streamlit as st
import requests

st.set_page_config(
    page_title='Medical Insurance Charges Prediction',
    layout='centered'
)

st.title('Medical Insurance Charges Prediction App')
st.write('Enter the details below to predict medical insurance charges')

def reset_form():
    st.session_state.age = 30
    st.session_state.bmi = 25.0
    st.session_state.children = 0
    st.session_state.smoker = 'no'


if 'age' not in st.session_state:
    reset_form()


with st.form(key='Medical_Insurance_form'):

    age = st.number_input('Enter Age',min_value=18,max_value=100,step=1,key='age')
    bmi = st.number_input('Enter BMI',min_value=10.0,max_value=55.0,step=0.1,key='bmi' )
    children = st.number_input('Enter Number of Children',min_value=0,step=1,key='children' )
    smoker = st.selectbox('Enter Smoking Status',['no', 'yes'],key='smoker')

    col1, col2 = st.columns(2)

    submit_button = col1.form_submit_button(label='Predict',use_container_width=True)

    reset_button = col2.form_submit_button(label='Reset',use_container_width=True,on_click=reset_form)


if submit_button:

    input_data = {
        "features": {
            "age": st.session_state.age,
            "bmi": st.session_state.bmi,
            "children": st.session_state.children,
            "smoker": st.session_state.smoker
        }
    }

    try:
        response = requests.post('http://127.0.0.1:5000/predict',json=input_data)

        if response.status_code == 200:
            result = response.json()
            prediction = result.get('prediction_1', None)

            if prediction is not None:
                st.success(f"The predicted medical insurance charges are: "f"{prediction}")
            else:
                st.error("Prediction not returned from API")

        else:
            st.error("Error in API request")

    except Exception as e:
        st.error(f"An error occurred: {e}")
