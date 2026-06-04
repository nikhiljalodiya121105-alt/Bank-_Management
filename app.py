import streamlit as st

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}

.card {
    padding:20px;
    border-radius:15px;
    background:#1e293b;
    color:white;
    box-shadow:0px 4px 10px rgba(0,0,0,0.3);
    margin-bottom:15px;
}

.big-font{
    font-size:28px;
    font-weight:bold;
    color:#4ade80;
}

.small-font{
    color:#94a3b8;
}
</style>
""", unsafe_allow_html=True)

# ------------- Header ----------------
st.title("🏦 Bank Management System")
st.caption("Modern Banking Dashboard")

# -------- Sidebar --------------------
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    ]
)

# ---------- Dashboard ----------------
if menu == "Dashboard":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='card'>
            <div class='small-font'>Total Users</div>
            <div class='big-font'>125</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='card'>
            <div class='small-font'>Total Balance</div>
            <div class='big-font'>₹5,40,000</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='card'>
            <div class='small-font'>Active Accounts</div>
            <div class='big-font'>118</div>
        </div>
        """, unsafe_allow_html=True)

# ---------- Create Account ----------
elif menu == "Create Account":

    st.subheader("🆕 Create New Account")

    with st.form("create_form"):

        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1)
        email = st.text_input("Email")
        pin = st.text_input("4 Digit PIN", type="password")

        submit = st.form_submit_button("Create Account")

        if submit:

            if age < 12:
                st.error("Age must be 12 or above")

            elif len(pin) != 4:
                st.error("PIN must be 4 digits")

            else:
                st.success("Account Created Successfully 🎉")

# ---------- Deposit ----------
elif menu == "Deposit Money":

    st.subheader("💰 Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    amount = st.number_input(
        "Amount",
        min_value=0
    )

    if st.button("Deposit"):
        st.success(f"₹{amount} deposited successfully")

# ---------- Withdraw ----------
elif menu == "Withdraw Money":

    st.subheader("💸 Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    amount = st.number_input(
        "Amount",
        min_value=0
    )

    if st.button("Withdraw"):
        st.success(f"₹{amount} withdrawn successfully")

# ---------- Show Details ----------
elif menu == "Show Details":

    st.subheader("👤 Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Search"):

        st.info("User Found")

        st.markdown("""
        <div class='card'>
        <h3>John Doe</h3>
        <p>Email : john@gmail.com</p>
        <p>Balance : ₹50,000</p>
        </div>
        """, unsafe_allow_html=True)

# ---------- Update ----------
elif menu == "Update Details":

    st.subheader("✏️ Update Details")

    name = st.text_input("New Name")
    email = st.text_input("New Email")

    if st.button("Update"):
        st.success("Details Updated Successfully")

# ---------- Delete ----------
elif menu == "Delete Account":

    st.subheader("🗑️ Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):

        st.warning("Account Deleted Successfully")