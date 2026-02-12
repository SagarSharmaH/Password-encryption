import streamlit as st
st.title("password validator")
password=st.text_input("enter the password",type="password")
if st.button("validate and encrypt"):
    if password=="":
        st.warning("please enter the password")
    elif len(password)<8:
        st.warning("password must be at least 8 characters long")
    elif password[4] not in "12345":
        st.error("passwrod must have a number at the 5th position")
    elif not password.isalnum():
        st.warning("password must be alphanumeric")
    else:
        has_upper=any(i.isupper() for i in password)
        has_lower=any(i.islower() for i in password)
        
    if not(has_upper and has_lower):
        st.error("password must contain at least one uppercase and one lowercase letter")
    else:
         encrypted_password=password.replace("A","*")
         encrypted_password=encrypted_password.replace("b","1")
         encrypted_password=encrypted_password.replace("C","!")

    st.success("thnak you entering the valid password\n")
    st.write("the encrypted password:")
    st.code(encrypted_password)