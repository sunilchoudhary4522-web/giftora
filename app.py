
import streamlit as st
import random

# ================= PAGE CONFIGURATION =================

st.set_page_config(
    page_title="Giftora | Smart Gifting",
    page_icon="🎁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= SESSION STATE =================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "results" not in st.session_state:
    st.session_state.results = []

if "profile" not in st.session_state:
    st.session_state.profile = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# ================= CUSTOM CSS =================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #faf7fc;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f4e8f5, #fcecf2);
}

[data-testid="stSidebar"] p {
    color: #68465f;
}

.hero {
    background: linear-gradient(120deg, #ead7f3, #f8dce9);
    padding: 48px 38px;
    border-radius: 24px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #633b65;
    font-size: 43px;
    font-weight: 800;
}

.hero p {
    color: #74566f;
    font-size: 17px;
}

.section-title {
    color: #68416f;
    font-size: 25px;
    font-weight: 700;
}

border-radius: 18px;

.info-card h3 {
    color: #a45183;
}

.gift-card {
    background: white;
    border: 1px solid #eee0ed;
    border-radius: 18px;
    padding: 12px;
    margin-bottom: 15px;
}

.gift-name {
    color: #713f70;
    font-size: 19px;
    font-weight: 700;
}

.price {
    color: #bd598c;
    font-size: 19px;
    font-weight: 700;
}

.tag {
    background: #f6e8f3;
    color: #91568b;
    padding: 5px 10px;
    border-radius: 15px;
    font-size: 12px;
}

.stButton button {
    background: linear-gradient(90deg, #b45e92, #8f68a8);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stButton button:hover {
    background: #854d80;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #f0e3ef;
    padding: 17px;
    border-radius: 15px;
}

hr {
    border-color: #eaddea;
}

</style>
""", unsafe_allow_html=True)

# ================= GIFT DATABASE =================

gifts = [
    {
        "name": "Personalized Notebook",
        "price": 350,
        "interests": ["Books", "Writing", "Art", "Stationery"],
        "occasions": ["Birthday", "Graduation", "Thank You"],
        "recipients": ["Friend", "Sibling", "Teacher"],
        "image": "https://images.unsplash.com/photo-1531346878377-a5be20888e57?w=600",
        "description": "A beautiful notebook for personal thoughts and memories.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Bluetooth Speaker",
        "price": 850,
        "interests": ["Music", "Technology"],
        "occasions": ["Birthday", "Christmas", "Graduation"],
        "recipients": ["Friend", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600",
        "description": "A portable speaker for music lovers.",
        "age": ["13-17", "18-25", "26-40"]
    },
    {
        "name": "Art Sketch Kit",
        "price": 650,
        "interests": ["Art", "Drawing", "Painting", "Crafts"],
        "occasions": ["Birthday", "Graduation"],
        "recipients": ["Friend", "Sibling", "Child"],
        "image": "https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=600",
        "description": "A creative sketching kit for artistic minds.",
        "age": ["Below 13", "13-17", "18-25", "26-40"]
    },
    {
        "name": "Fiction Book",
        "price": 400,
        "interests": ["Books", "Reading", "Writing"],
        "occasions": ["Birthday", "Christmas", "Thank You"],
        "recipients": ["Friend", "Parent", "Sibling", "Teacher"],
        "image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=600",
        "description": "A thoughtful book for someone who loves reading.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Customized Photo Frame",
        "price": 500,
        "interests": ["Photography", "Memories", "Art"],
        "occasions": ["Birthday", "Anniversary", "Valentine's Day"],
        "recipients": ["Friend", "Parent", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1513519245088-0e12902e5a38?w=600",
        "description": "A special frame to preserve beautiful memories.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Mini Indoor Plant",
        "price": 300,
        "interests": ["Nature", "Gardening"],
        "occasions": ["Birthday", "Housewarming", "Thank You"],
        "recipients": ["Friend", "Parent", "Teacher"],
        "image": "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=600",
        "description": "A little green companion for a beautiful space.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Skincare Gift Set",
        "price": 900,
        "interests": ["Beauty", "Skincare", "Self-care"],
        "occasions": ["Birthday", "Christmas", "Anniversary"],
        "recipients": ["Friend", "Parent", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=600",
        "description": "A self-care collection for a relaxing experience.",
        "age": ["18-25", "26-40", "Above 40"]
    },
    {
        "name": "Coffee Mug",
        "price": 250,
        "interests": ["Coffee", "Tea", "Food"],
        "occasions": ["Birthday", "Thank You", "Christmas"],
        "recipients": ["Friend", "Parent", "Teacher", "Colleague"],
        "image": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=600",
        "description": "A cute mug for everyday coffee or tea.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Wireless Earbuds",
        "price": 1000,
        "interests": ["Music", "Technology", "Gaming"],
        "occasions": ["Birthday", "Graduation", "Christmas"],
        "recipients": ["Friend", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=600",
        "description": "Wireless audio accessories for everyday entertainment.",
        "age": ["13-17", "18-25", "26-40"]
    },
    {
        "name": "Chocolate Gift Box",
        "price": 550,
        "interests": ["Chocolate", "Food", "Sweets"],
        "occasions": ["Birthday", "Anniversary", "Christmas", "Valentine's Day"],
        "recipients": ["Friend", "Parent", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1548907040-4d42e3f2b6d5?w=600",
        "description": "A delicious chocolate collection for a sweet surprise.",
        "age": ["13-17", "18-25", "26-40", "Above 40"]
    },
    {
        "name": "Travel Journal",
        "price": 480,
        "interests": ["Travel", "Writing", "Photography"],
        "occasions": ["Birthday", "Graduation", "Christmas"],
        "recipients": ["Friend", "Sibling", "Partner"],
        "image": "https://images.unsplash.com/photo-1517842645767-c639042777db?w=600",
        "description": "A journal for recording travel adventures.",
        "age": ["13-17", "18-25", "26-40"]
    },
    {
        "name": "Scented Candle",
        "price": 400,
        "interests": ["Decoration", "Self-care", "Nature"],
        "occasions": ["Birthday", "Anniversary", "Housewarming"],
        "recipients": ["Friend", "Parent", "Partner"],
        "image": "https://images.unsplash.com/photo-1603006905003-be475563bc59?w=600",
        "description": "A beautiful candle for a peaceful atmosphere.",
        "age": ["18-25", "26-40", "Above 40"]
    }
]

# ================= RECOMMENDATION ENGINE =================

def recommend_gifts(profile):

    recommendations = []

    for gift in gifts:

        if gift["price"] > profile["budget"]:
            continue

        if profile["age"] not in gift["age"]:
            continue

        interest_match = set(profile["interests"]) & set(gift["interests"])

        score = 0
        reasons = []

        if interest_match:
            score += 40
            reasons.append("Interest match")

        if profile["occasion"] in gift["occasions"]:
            score += 25
            reasons.append("Occasion match")

        if profile["recipient"] in gift["recipients"]:
            score += 20
            reasons.append("Recipient match")

        if score > 0:

            score += 15

            recommendations.append({
                **gift,
                "score": score,
                "reasons": reasons
            })

    return sorted(
        recommendations,
        key=lambda x: (-x["score"], x["price"])
    )

# ================= CHATBOT GIFT CARDS =================
def get_chat_recommendations(chat_profile):
    profile = {
        "recipient": chat_profile["recipient"],
        "occasion": chat_profile["occasion"],
        "budget": chat_profile["budget"],
        "age": chat_profile.get("age", "18-25"),
        "interests": chat_profile["interests"]
    }

    recipient_map = {
        "brother": "Sibling",
        "sister": "Sibling",
        "mother": "Parent",
        "father": "Parent",
        "friend": "Friend"
    }

    occasion_map = {
        "birthday": "Birthday",
        "anniversary": "Anniversary",
        "graduation": "Graduation",
        "christmas": "Christmas"
    }

    profile["recipient"] = recipient_map.get(
        profile["recipient"], profile["recipient"]
    )
    profile["occasion"] = occasion_map.get(
        profile["occasion"], profile["occasion"]
    )

    return recommend_gifts(profile)
def display_chat_gifts(recommended_gifts):

    columns = st.columns(2)

    for index, gift in enumerate(recommended_gifts):

        with columns[index % 2]:

            with st.container(border=True):

                st.image(gift["image"], use_container_width=True)

                st.markdown(f"### {gift['name']}")

                st.markdown(
                    f"<h3 style='color:#b45b91;'>₹{gift['price']}</h3>",
                    unsafe_allow_html=True
                )

                st.write(gift["description"])

                with st.expander("✨ Why this gift?"):
                    st.write(
                        f"This is a thoughtful choice because "
                        f"it suits the recipient's interests and occasion."
                    )
# ================= NAVIGATION =================
# ================= HOME PAGE =================


if "page" not in st.session_state:
    st.session_state.page = "Home"

if "page_navigation" not in st.session_state:
    st.session_state.page_navigation = st.session_state.page

def change_page():
    st.session_state.page = st.session_state.page_navigation

def navigate_to(page):
    st.session_state.page = page
    st.session_state.page_navigation = page

def select_home_occasion(occasion):
    st.session_state.home_occasion = occasion
    navigate_to("Find Gifts")
with st.sidebar:
    st.markdown("# 🎁 Giftora")
    st.caption("SMART GIFTING ASSISTANT")
    st.divider()

    pages = [
        "Home",
        "Find Gifts",
        "Gift Combos",
        "Surprise Planner",
        "Greeting Studio",
        "Giftora Chat"
    ]

    st.radio(
        "NAVIGATION",
        pages,
        key="page_navigation",
        on_change=change_page
    )

    st.divider()
    st.markdown("### 💗 Made for every moment")
    st.caption("Thoughtful gifts. Beautiful memories.")


if st.session_state.page == "Home":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #fce4ec, #ede7f6);
        padding: 55px 35px;
        border-radius: 22px;
        text-align: center;
        margin-bottom: 25px;
    ">
        <h1 style="color:#713b68; font-size:42px;">
            Find the Perfect Gift ✨
        </h1>
        <p style="color:#654b66; font-size:18px;">
            Every gift tells a story. Let Giftora help you create one.
        </p>
        <p style="color:#765d75;">
            Discover thoughtful gifts, personalized surprises and
            beautiful ideas for every special moment.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Welcome to Giftora 💝")
    st.write(
        "Your personal smart gifting assistant. Explore creative gift "
        "ideas and discover something meaningful for everyone you love."
    )

    st.markdown("## 🎉 Explore by Occasion")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.button("🎂 Birthday", use_container_width=True,
                  on_click=select_home_occasion, args=("Birthday",))

    with col2:
        st.button("💑 Anniversary", use_container_width=True,
                  on_click=select_home_occasion, args=("Anniversary",))

    with col3:
        st.button("💍 Wedding", use_container_width=True,
                  on_click=select_home_occasion, args=("Wedding",))

    with col4:
        st.button("🎓 Graduation", use_container_width=True,
                  on_click=select_home_occasion, args=("Graduation",))

    st.write("")

    st.markdown("## 🎁 Discover Gift Categories")

    g1, g2, g3 = st.columns(3)

    with g1:
        st.image(
            "https://images.unsplash.com/photo-1549465220-1a8b9238cd48?w=600",
            use_container_width=True
        )
        st.markdown("**Personalized Gifts**")
        st.caption("Make every present unique.")

    with g2:
        st.image(
            "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600",
            use_container_width=True
        )
        st.markdown("**Fashion & Accessories**")
        st.caption("Thoughtful gifts with style.")

    with g3:
        st.image(
            "https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=600",
            use_container_width=True
        )
        st.markdown("**Creative Gifts**")
        st.caption("Bring happiness through creativity.")

    st.write("")

    st.markdown("## ✨ Why Choose Giftora?")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="info-card">
            <h3>🎀 Smart Suggestions</h3>
            Discover gifts based on interests and preferences.
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
            <h3>💰 Budget Friendly</h3>
            Find thoughtful gifts within your budget.
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="info-card">
            <h3>💌 Personalized Touch</h3>
            Create greetings and memorable surprises.
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("## 🌷 How Giftora Works")

    s1, s2, s3 = st.columns(3)

    with s1:
        st.markdown("### 01. Tell Us")
        st.write("Choose the recipient, occasion and budget.")

    with s2:
        st.markdown("### 02. Explore")
        st.write("Get gift recommendations based on your preferences.")

    with s3:
        st.markdown("### 03. Surprise!")
        st.write("Choose a gift and make someone's day special.")

    st.divider()

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#fce4ec,#ede7f6);
        padding:30px;
        border-radius:18px;
        text-align:center;
    ">
        <h2 style="color:#713b68;">Ready to make someone smile? 💗</h2>
        <p style="color:#654b66;">
            Start discovering beautiful gift ideas with Giftora.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    x, y = st.columns(2)

    with x:
        st.button(
            "✨ Discover Gift Ideas",
            use_container_width=True,
            on_click=navigate_to,
            args=("Find Gifts",)
        )

    with y:
        st.button(
            "💌 Create a Greeting",
            use_container_width=True,
            on_click=navigate_to,
            args=("Greeting Studio",)
        )


# ================= FIND GIFTS PAGE =================

# ================= FIND GIFTS PAGE =================

elif st.session_state.page == "Find Gifts":

    st.markdown('<p class="section-title">✨ Find the Perfect Gift</p>',
                unsafe_allow_html=True)

    st.write("Tell us about the person and let Giftora do the thinking.")

    with st.form("gift_preferences"):

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input("Recipient's Name")

            recipient = st.selectbox(
                "Relationship",
                ["Friend", "Parent", "Sibling", "Partner",
                 "Teacher", "Colleague", "Child"]
            )

            age = st.selectbox(
                "Age Group",
                ["Below 13", "13-17", "18-25", "26-40", "Above 40"]
            )

            occasion = st.selectbox(
                "Occasion",
                ["Birthday", "Anniversary", "Graduation",
                 "Valentine's Day", "Christmas",
                 "Housewarming", "Thank You"]
            )

        with col2:

            interests = st.multiselect(
                "Interests and Hobbies",
                ["Music", "Books", "Reading", "Writing",
                 "Art", "Drawing", "Painting", "Technology",
                 "Gaming", "Photography", "Travel", "Fashion",
                 "Beauty", "Skincare", "Self-care", "Nature",
                 "Gardening", "Coffee", "Tea", "Food",
                 "Chocolate", "Sweets", "Stationery",
                 "Crafts", "Decoration", "Memories"]
            )

            budget = st.number_input(
                "Your Budget (₹)",
                min_value=100,
                max_value=100000,
                value=1000,
                step=100
            )

        submit = st.form_submit_button(
            "🎁 Generate Smart Recommendations",
            use_container_width=True
        )

    if submit:

        if not name.strip():
            st.warning("Please enter the recipient's name.")

        elif not interests:
            st.warning("Please select at least one interest.")

        else:

            profile = {
                "name": name.strip(),
                "recipient": recipient,
                "age": age,
                "occasion": occasion,
                "interests": interests,
                "budget": budget
            }

            st.session_state.profile = profile
            st.session_state.results = recommend_gifts(profile)

            st.rerun()

        
    if st.session_state.profile:

        profile = st.session_state.profile
        results = st.session_state.results

        st.divider()

        st.markdown("## 🎀 Your Personalized Gift Collection")

        st.markdown(
            f"Gift ideas specially selected for **{profile['name']}**."
        )

        st.info(
            f"💰 Budget: ₹{profile['budget']}  |  "
            f"🎉 Occasion: {profile['occasion']}"
        )

        if results:

            st.success(f"✨ Found {len(results)} gift recommendations!")

            if "selected_gift" not in st.session_state:
                st.session_state.selected_gift = None

            for start in range(0, len(results), 3):

                columns = st.columns(3)

                for column, gift in zip(columns, results[start:start + 3]):

                    with column:

                        with st.container(border=True):

                            st.image(
                                gift["image"],
                                use_container_width=True
                            )

                            st.markdown(
                                f"### {gift['name']}"
                            )

                            st.markdown(
                                f"<h3 style='color:#b45b91;'>₹{gift['price']}</h3>",
                                unsafe_allow_html=True
                            )

                            st.progress(
                                min(max(gift["score"], 0), 100) / 100
                            )

                            st.caption(
                                f"⭐ {gift['score']}% Match"
                            )

                            st.write(gift["description"])

                            with st.expander("✨ Why this gift?"):
                                st.write(
                                    "This gift matches your preferences because:"
                                )
                                for reason in gift["reasons"]:
                                    st.write(f"• {reason}")

                            if st.button(
                                "💝 Choose This Gift",
                                key=f"choose_{start}_{gift['name']}",
                                use_container_width=True
                            ):
                                st.session_state.selected_gift = gift["name"]

                            if st.session_state.selected_gift == gift["name"]:
                                st.success("Your gift has been selected! 💗")

            if st.session_state.selected_gift:
                st.markdown("---")
                st.markdown(
                    f"### 🎁 Your Selected Gift: "
                    f"{st.session_state.selected_gift}"
                )

        else:

            st.warning(
                "No matching gifts found. Try another interest "
                "or increase your budget."
            )


# ================= GIFT COMBOS =================

elif st.session_state.page == "Gift Combos":

    st.markdown("## 🎁 Create Your Gift Combo")

    if not st.session_state.results:

        st.info("First visit Find Gifts and generate your recommendations.")

    else:

        profile = st.session_state.profile
        results = st.session_state.results

        selected = st.multiselect(
            "Choose gifts for your combo",
            [g["name"] for g in results]
        )

        chosen = [
            g for g in results if g["name"] in selected
        ]

        total = sum(g["price"] for g in chosen)

        st.metric("Total Combo Price", f"₹{total}")

        st.metric("Original Budget", f"₹{profile['budget']}")

        if chosen:

            for gift in chosen:
                st.write(f"🎀 {gift['name']} – ₹{gift['price']}")

            if total <= profile["budget"]:
                st.success("Your gift combo fits your budget!")

            else:
                st.warning("Your combo exceeds the selected budget.")

# ================= SURPRISE PLANNER =================

elif st.session_state.page == "Surprise Planner":

    st.markdown("## 🎉 Plan a Beautiful Surprise")

    occasion = st.selectbox(
        "Select the occasion",
        ["Birthday", "Anniversary", "Graduation",
         "Christmas", "Valentine's Day", "Other"]
    )

    person = st.text_input("Who is the surprise for?")

    theme = st.selectbox(
        "Choose a surprise theme",
        ["Elegant", "Fun and Colourful", "Romantic",
         "Minimal and Simple"]
    )

    if st.button("✨ Create My Surprise Plan"):

        if not person.strip():
            st.warning("Please enter the recipient's name.")

        else:

            st.success(f"Surprise plan for {person}!")

            steps = [
                f"Choose a suitable time for the {occasion}.",
                f"Decorate the space with a {theme.lower()} theme.",
                "Prepare their favourite snacks and refreshments.",
                "Arrange a thoughtful gift.",
                "Add handwritten notes or photographs.",
                "Present the surprise with a personalized greeting."
            ]

            for i, step in enumerate(steps, 1):
                st.write(f"**{i}.** {step}")

# ================= GREETING STUDIO =================

elif st.session_state.page == "Greeting Studio":

    st.markdown("## 💌 Greeting Studio")

    st.write("Create a personalized message for someone special.")

    name = st.text_input("Recipient's Name")

    occasion = st.selectbox(
        "Occasion",
        ["Birthday", "Anniversary", "Graduation",
         "Christmas", "Thank You"]
    )

    tone = st.selectbox(
        "Message Style",
        ["Sweet", "Emotional", "Funny", "Formal"]
    )

    if st.button("💗 Generate My Greeting"):

        if not name.strip():
            st.warning("Please enter a name.")

        else:

            if tone == "Sweet":
                message = (
                    f"Happy {occasion}, {name}! Wishing you a day "
                    "filled with happiness, laughter and beautiful memories. "
                    "May all your dreams come true!"
                )

            elif tone == "Emotional":
                message = (
                    f"Dear {name}, you are truly special. On this "
                    f"{occasion}, I wish you endless happiness, "
                    "love and countless wonderful moments. "
                    "Keep shining always!"
                )

            elif tone == "Funny":
                message = (
                    f"Hey {name}! Happy {occasion}! "
                    "Keep smiling, keep laughing and don't forget "
                    "to enjoy every bit of your special day!"
                )

            else:
                message = (
                    f"Dear {name}, wishing you a wonderful "
                    f"{occasion}. May you continue to achieve "
                    "success and happiness in everything you do."
                )

            st.text_area(
                "Your Personalized Greeting",
                value=message,
                height=150
            )


# ================= CHATBOT =================

elif st.session_state.page == "Giftora Chat":

    import re

    st.markdown("## 💬 Chat with Giftora")
    st.write("Your personal assistant for thoughtful gifting.")

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#fce4ec,#ede7f6);
        padding:18px;
        border-radius:15px;
        margin-bottom:20px;
    ">
        <h3 style="color:#713b68;">Hello! Welcome to Giftora 💗</h3>
        <p style="color:#654b66;">
            Tell me about the person, occasion or budget.
            I'll help you discover thoughtful gift ideas!
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Initialize chatbot data
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chat_profile" not in st.session_state:
        st.session_state.chat_profile = {
            "recipient": None,
            "occasion": None,
            "budget": None,
            "age": "18-25",
            "interests": []
        }

    if "chat_recommendations" not in st.session_state:
        st.session_state.chat_recommendations = []

    if "pending_prompt" not in st.session_state:
        st.session_state.pending_prompt = None

    chat_profile = st.session_state.chat_profile

    # Suggested questions
    st.markdown("### ✨ Try asking")

    col1, col2, col3 = st.columns(3)

    if col1.button("🎂 Birthday gifts", use_container_width=True):
        st.session_state.pending_prompt = "Suggest birthday gifts"
        st.rerun()

    if col2.button("🎧 Music lovers", use_container_width=True):
        st.session_state.pending_prompt = "Suggest gifts for music lovers"
        st.rerun()

    if col3.button("💰 Budget-friendly gifts", use_container_width=True):
        st.session_state.pending_prompt = "Suggest budget-friendly gifts"
        st.rerun()

    # Display conversation
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Display recommendations
    if st.session_state.chat_recommendations:
        st.markdown("### 🎁 Your Gift Recommendations")
        display_chat_gifts(st.session_state.chat_recommendations)

    # Chat input is always available
    prompt = st.session_state.pending_prompt

    if prompt:
        st.session_state.pending_prompt = None
    else:
        prompt = st.chat_input("Ask me for gift ideas...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        question = prompt.lower().strip()

        recipient_mentioned = False
        occasion_mentioned = False

        # Recognize recipient
        if re.search(r"\b(bro|brother)\b", question):
            chat_profile["recipient"] = "brother"
            recipient_mentioned = True

        elif re.search(r"\b(sis|sister)\b", question):
            chat_profile["recipient"] = "sister"
            recipient_mentioned = True

        elif re.search(r"\b(mom|mother|mum|amma)\b", question):
            chat_profile["recipient"] = "mother"
            recipient_mentioned = True

        elif re.search(r"\b(dad|father|appa)\b", question):
            chat_profile["recipient"] = "father"
            recipient_mentioned = True

        elif re.search(r"\b(friend|bestie)\b", question):
            chat_profile["recipient"] = "friend"
            recipient_mentioned = True

        # Recognize occasion
        occasion_keywords = {
            "birthday": "birthday",
            "bday": "birthday",
            "anniversary": "anniversary",
            "graduation": "graduation",
            "christmas": "christmas",
            "thank you": "thank you",
            "housewarming": "housewarming",
            "valentine": "valentine's day"
        }

        for keyword, occasion in occasion_keywords.items():
            if keyword in question:
                chat_profile["occasion"] = occasion
                occasion_mentioned = True
                break

        # Recognize interests
        interest_keywords = {
            "books": "Books",
            "book": "Books",
            "reading": "Reading",
            "writing": "Writing",
            "art": "Art",
            "drawing": "Drawing",
            "painting": "Painting",
            "crafts": "Crafts",
            "music": "Music",
            "technology": "Technology",
            "tech": "Technology",
            "photography": "Photography",
            "nature": "Nature",
            "gardening": "Gardening",
            "beauty": "Beauty",
            "skincare": "Skincare",
            "self-care": "Self-care",
            "coffee": "Coffee",
            "tea": "Tea",
            "food": "Food",
            "gaming": "Gaming",
            "chocolate": "Chocolate",
            "travel": "Travel",
            "decoration": "Decoration",
            "stationery": "Stationery"
        }

        for keyword, interest in interest_keywords.items():
            if re.search(r"\b" + re.escape(keyword) + r"\b", question):
                if interest not in chat_profile["interests"]:
                    chat_profile["interests"].append(interest)

        # Recognize budget
        budget_match = re.search(
            r"(?:₹|rs\.?|rupees?)\s*([\d,]+)|\b(\d[\d,]*)\s*(?:rs\.?|rupees?)",
            question
        )

        if not budget_match and question.replace(",", "").isdigit():
            budget_amount = question.replace(",", "")
        elif budget_match:
            budget_amount = (
                budget_match.group(1) or budget_match.group(2)
            ).replace(",", "")
        else:
            budget_amount = None

        # Generate response
        if question in ["hello", "hi", "hey"]:
            answer = (
                "Hello! 💗 Welcome to Giftora! "
                "Who are you planning to surprise today?"
            )

        elif any(word in question for word in ["thank", "thanks"]):
            answer = "You're welcome! Happy gifting with Giftora! 💗"

        elif any(word in question for word in ["wrap", "wrapping", "package"]):
            answer = (
                "Here are some lovely wrapping ideas! 🎀\n\n"
                "1. Pastel wrapping paper with satin ribbons.\n"
                "2. Kraft paper with dried flowers.\n"
                "3. A transparent gift box with fairy lights.\n"
                "4. A handwritten personalized gift tag."
            )

        elif "combo" in question or "hamper" in question:
            answer = (
                "You can create a beautiful gift combo with chocolates, "
                "a greeting card and a personalized keepsake. "
                "Visit Gift Combos! 🎁"
            )

        elif "surprise" in question:
            answer = (
                "Make the moment memorable with balloons, photographs "
                "and personalized messages. Visit Surprise Planner! ✨"
            )

        else:

            # Save budget when entered
            if budget_amount:
                chat_profile["budget"] = int(budget_amount)

            # If all required details are available, recommend gifts
            if (
                chat_profile["recipient"]
                and chat_profile["occasion"]
                and chat_profile["budget"]
            ):

                recommended_gifts = get_chat_recommendations(chat_profile)

                st.session_state.chat_recommendations = recommended_gifts

                if recommended_gifts:
                    answer = (
                        f"Wonderful! 💗 I found "
                        f"{len(recommended_gifts)} gift ideas "
                        f"within your ₹{chat_profile['budget']} budget."
                    )
                else:
                    answer = (
                        "I couldn't find matching gifts within this budget. "
                        "Try increasing your budget or changing the occasion. 💝"
                    )

            elif not chat_profile["recipient"]:
                answer = (
                    "Who are you buying a gift for? "
                    "For example, your brother, sister, mother, father or friend. 💗"
                )

            elif not chat_profile["occasion"]:
                answer = (
                    "Lovely! 💗 What is the occasion? "
                    "Birthday, anniversary, graduation or Christmas?"
                )

            elif not chat_profile["budget"]:
                answer = (
                    "What is your budget? For example, ₹500 or ₹1000. 💰"
                )

            else:
                answer = (
                    "Tell me more about the recipient's interests "
                    "so I can find a thoughtful gift! 🎁"
                )

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    # Clear chat
    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.session_state.chat_profile = {
            "recipient": None,
            "occasion": None,
            "budget": None,
            "age": "18-25",
            "interests": []
        }

        st.session_state.chat_recommendations = []
        st.session_state.pending_prompt = None

        st.rerun()

# ================= FOOTER =================

st.divider()

st.markdown(
    "<center>🎁 <b>Giftora</b> | Smart Gifting, Thoughtfully Made 💗"
    "<br>Developed using Python and Streamlit</center>",
    unsafe_allow_html=True
)
