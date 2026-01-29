




import streamlit as st
import speech_recognition as sr


tourist_dict ={
    "hello": "سلام",
    "how are you": "آپ کیسے ہیں؟",
    "thank you": "شکریہ",
    "how much": "کتنا ہے؟",
    "where is the bathroom": "باتھ روم کہاں ہے؟",
    "help": "مدد",
    "water": "پانی",
    "food": "کھانا",
    "goodbye": "خدا حافظ",
    "excuse me": "معاف کیجئے گا",
    "yes": "ہاں",
    "no": "نہیں",
}

st.title(" English to Urdu - Tourist Phrase Translator")

st.write("Click below and speak a tourist-related English phrase. It will be translated to Urdu if found.")

if st.button(" Start Recording"):
    st.info("Recording... Speak clearly now.")

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1.5)  # Better calibration
            st.write("🎧 Listening (up to 5 seconds)...")
            audio = recognizer.listen(source, phrase_time_limit=5)

        with st.spinner(" Recognizing..."):
            text = recognizer.recognize_google(audio)
            st.success(f"You said: `{text}`")

            key = text.lower().strip()
            if key in tourist_dict:
                urdu = tourist_dict[key]
                st.markdown(f"### Urdu Translation:\n**{urdu}**")
            else:
                st.warning(" Phrase not found in the dictionary.")
    except sr.UnknownValueError:
        st.error(" Sorry, could not understand what you said. Try again clearly.")
    except sr.WaitTimeoutError:
        st.error("Listening timed out. Try speaking sooner.")
    except sr.RequestError as e:
        st.error(f" Could not reach recognition service: {e}")
    except Exception as ex:
        st.error(f"Unexpected error: {ex}")

