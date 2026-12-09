import streamlit as st
import random

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(140deg, #17182b, #29204b, #17182b);
        color: #ffffff;
    }
    .block-container {
        max-width: 950px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
}
    h1 {
        color: #ffffff !important;
        text-align: center;
        font-size: 46px !important;
        font-weight: 800 !important;
    }
    h2, h3 {
        color: #ffffff !important;
    }
    p, label {
        color: #e1def5 !important;
    }
    div[data-baseweb=«select»] > div {
        background-color: #292943;
        border: 1px solid #7771bd;
        border-radius: 12px;
        color: white;
    }
    .stButton > button {
        background: linear-gradient(90deg, #f05b75, #ff8067);
        color: white;
        border: none;
        border-radius: 12px;
        min-height: 52px;
        font-size: 17px;
        font-weight: 800;
        width: 100%;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #ff8067, #f05b75);
        color: white;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

st.title("Movie Picker")
st.write("Find something to watch tonight!") 

genre=st.selectbox(
    "Choose your genre:",
    ["Comedy", "Romance", "Mystery", "Drama", "Fantasy"]
)
movies = {
    "Comedy": [
        "The Proposal",
        "13 Going on 30",
        "Easy A",
        "The House Bunny",
        "17 Again",
        "What a Girl Wants",
        "Confessions of a Shopaholic",
        "How to Lose a Guy in 10 Days",
        "Bride Wars",
        "The Intern",
        "Just Go with It",
        "Miss Congeniality",
        "White Chicks",
        "Night at the Museum",
        "21 Jump Street",
        "The Other Woman",
        "The Holiday",
        "Pitch Perfect",
        "Crazy, Stupid, Love",
        "The DUFF",
        "The Wedding Planner",
        "50 First Dates",
        "Quiz lady",
        "The spy who dumped me",
        "Booksmart"
    ],
    
    "Romance": [
        "Love, Rosie",
        "The Hating Game",
        "The Kissing Booth",
        "The First Time",
        "Anyone But You",
        "The Map of Tiny Perfect Things",
        "Set It Up",
        "Along for the Ride",
        "The Choice", 
        "The Lucky One",
        "The Vow",
        "Midnight Sun",
        "Everything, Everything",
        "Endless Love",
        "The Spectacular Now",
        "Words on Bathroom Walls",
        "Chemical Hearts",
        "The Sun Is Also a Star",
        "The Best of Me",
        "The Longest Ride",
        "The Other Zoey",
        "Purple Hearts",
        "The Statistical Probability of Love at First Sight",
        "The Hottest Summer",
        "A Perfect Pairing",
        "Love at First Sight",
        "The In Between"
    ],
    
    "Mystery" : [
        "Death on the Nile",
        "A Simple Favor",
        "Searching",
        "Missing",
        "The Girl on the Train",
        "Gone Girl",  
        "Prisoners",
        "The Invisible Guest",
        "See How They Run",
        "The Weekend Away",
        "Bodies Bodies Bodies",
        "The Menu",
        "The Pale Blue Eye",
        "Where the Crawdads Sing",
        "The Dry",
        "The Da Vinci Code",
        "Angels & Demons",
        "Shutter Island",
        "The Others",
        "Identity",
        "The Prestige",
        "Memento",
        "The Gift",
        "The Little Things",
        "Last Night in Soho",
        "The Woman in the Window",
        "Before I Go to Sleep",
        "Secret Window",
        "The Loft",
        "The Call"
    ],

    "Drama" : [
        "The Fault in Our Stars",
        "Me Before You",
        "The Pursuit of Happyness",
        "The Shawshank Redemption",   
        "The Green Mile",
        "The Whale",
        "The Social Network",
        "A Star Is Born",
        "The Blind Side",
        "The Help",
        "The Theory of Everything",
        "The Boy in the Striped Pajamas",
        "Room",
        "The Florida Project",
        "Lady Bird",
        "Marriage Story",
        "The Father",
        "Beautiful Boy",
        "All the Bright Places",
        "The Last Song",
        "The Book Thief",
        "The Imitation Game",
        "The Curious Case of Benjamin Button",
        "The Hate U Give",
        "Atonement",
        "The Reader",
        "The Impossible",
        "The Last Black Man in San Francisco",
        "The Life of Chuck",
        "The Road",
        "The Descendants"
    ],

    "Fantasy" : [
        "The House with a Clock in Its Walls",
        "The School for Good and Evil",
        "The Shape of Water",
        "A Monster Calls",
        "The Green Knight",
        "The Secret of Moonacre",
        "The Last Unicorn",
        "The Dark Crystal",
        "Legend",
        "Practical Magic",
        "Hocus Pocus",
        "Hocus Pocus 2",
        "The BFG",
        "The Nutcracker and the Four Realms",
        "A Wrinkle in Time",
        "The Secret Garden",
        "The Adventurer: The Curse of the Midas Box",
        "The House of Flying Daggers",
        "The Boy Who Cried Werewolf",
        "Nightbooks",
        "The Amazing Maurice", 
        "Wolfwalkers",
        "Song of the Sea",
        "Kubo and the Two Strings",
        "The Indian in the Cupboard",
        "The Legend of Ochi",   
        "The 10th Kingdom"
    ]
}

if st.button("PICK A MOVIE") :
    selected_movie = random.choice(movies[genre])
    
    st.divider()
    st.subheader("YOUR MOVIE MATCH")

    st.markdown(f"## {selected_movie}")
    st.caption(f" {genre}")
    st.success(f"Your movie for tonight: {selected_movie}")
        
