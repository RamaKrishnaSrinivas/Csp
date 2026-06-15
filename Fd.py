import streamlit as st
import re

st.set_page_config(
    page_title="Digital Literacy Assistant Portal",
    page_icon="🛡️",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align:center;
    color:#003366;
    font-size:40px;
    font-weight:bold;
}
.subtitle{
    text-align:center;
    color:#555;
}
.card{
    background:white;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
    margin-bottom:15px;
}
.safe{
    color:green;
    font-weight:bold;
}
.warning{
    color:red;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("🛡️ Digital Literacy")
menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Website Verification",
        "Cyber Safety Tips",
        "Learning Materials",
        "Scam Awareness",
        "Contact"
    ]
)

# -------------------------
# Home
# -------------------------
if menu == "Home":

    st.markdown('<div class="title">Digital Literacy Assistant Portal</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="subtitle">Helping users identify genuine and fake websites</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🔍 Verify Websites")

    with col2:
        st.success("🛡️ Learn Cyber Safety")

    with col2:
        pass

    with col3:
        st.warning("⚠️ Avoid Online Scams")

    st.markdown("---")

    st.header("📌 Problem Statement")

    st.write("""
In today's digital world, people receive website links through SMS,
WhatsApp, email, and social media for banking, healthcare, education,
shopping, and government services.

Many users cannot identify whether these websites are genuine or fake.
Cyber criminals create fraudulent websites and links that look similar
to original ones to steal personal information, passwords, OTPs, and
bank details.
""")

    st.header("🎯 Objectives")

    st.markdown("""
- Help users identify real and fake websites.
- Create awareness about cyber frauds.
- Educate users about safe internet usage.
- Provide digital literacy guidance.
""")

# -------------------------
# Website Verification
# -------------------------
elif menu == "Website Verification":

    st.title("🔍 Website Verification Tool")

    url = st.text_input("Enter Website URL")

    def verify_url(link):

        suspicious_keywords = [
            "login-free",
            "gift",
            "winner",
            "verify-account",
            "secure-payment",
            "bonus",
            "otp-update"
        ]

        trusted_domains = [
            "google.com",
            "amazon.in",
            "amazon.com",
            "microsoft.com",
            "apple.com",
            "gov.in",
            "onlinesbi.sbi",
            "icicibank.com",
            "hdfcbank.com"
        ]

        if not link:
            return None

        if not re.match(r"^https://", link):
            return "warning", "Website is not using HTTPS."

        for domain in trusted_domains:
            if domain in link:
                return "safe", "Trusted Website Detected."

        for word in suspicious_keywords:
            if word in link.lower():
                return "warning", "Suspicious URL Detected."

        return "safe", "No major warning signs found."

    if st.button("Verify Website"):

        result = verify_url(url)

        if result:

            status, message = result

            if status == "safe":
                st.success(message)
            else:
                st.error(message)

# -------------------------
# Cyber Safety Tips
# -------------------------
elif menu == "Cyber Safety Tips":

    st.title("🛡️ Cyber Safety Tips")

    tips = [
        "Never share OTPs with anyone.",
        "Use strong passwords.",
        "Enable Two-Factor Authentication.",
        "Avoid clicking unknown links.",
        "Check HTTPS before entering personal details.",
        "Keep software updated.",
        "Do not download files from unknown sources.",
        "Verify website URLs carefully."
    ]

    for tip in tips:
        st.markdown(f"""
        <div class="card">
        ✅ {tip}
        </div>
        """, unsafe_allow_html=True)

# -------------------------
# Learning Materials
# -------------------------
elif menu == "Learning Materials":

    st.title("📚 Digital Literacy Learning Materials")

    st.subheader("1. What is Phishing?")

    st.write("""
Phishing is a cyber attack where attackers create fake emails,
messages, or websites to steal personal information.
""")

    st.subheader("2. Strong Passwords")

    st.write("""
A strong password should:
- Be at least 12 characters.
- Include uppercase and lowercase letters.
- Include numbers and symbols.
- Avoid personal information.
""")

    st.subheader("3. Safe Browsing")

    st.write("""
- Visit trusted websites only.
- Check website certificates.
- Avoid suspicious popups.
- Never save passwords on public devices.
""")

    st.subheader("4. Online Banking Safety")

    st.write("""
- Use official banking apps.
- Never share OTPs.
- Log out after transactions.
- Monitor account activity regularly.
""")

# -------------------------
# Scam Awareness
# -------------------------
elif menu == "Scam Awareness":

    st.title("⚠️ Common Online Scams")

    scams = {
        "Lottery Scam":
        "You won a prize! Click here to claim money.",

        "Bank OTP Scam":
        "Fraudsters ask for OTP pretending to be bank staff.",

        "Fake Shopping Websites":
        "Offer huge discounts to steal money and information.",

        "Job Scam":
        "Fake companies ask for registration fees.",

        "UPI Scam":
        "Fraudsters send payment requests instead of payments."
    }

    for title, desc in scams.items():

        st.markdown(f"""
        <div class="card">
        <h4>{title}</h4>
        <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# -------------------------
# Contact
# -------------------------
elif menu == "Contact":

    st.title("📞 Contact Us")

    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")

    if st.button("Submit"):

        if name and email and message:
            st.success("Thank you! Your message has been submitted.")
        else:
            st.error("Please fill all fields.")

    st.markdown("---")

    st.write("📧 Email: support@digitalliteracy.com")
    st.write("📱 Phone: +91 9876543210")
    st.write("🌐 Website: www.digitalliteracy.com")
