import openai
import speech_recognition as sr
import pyttsx3

# Initialize the pyttsx3 engine for text-to-speech conversion
engine = pyttsx3.init()
# Initialize the speech recognizer
r = sr.Recognizer()
# Set the OpenAI API key
openai.api_key = " " # Add your OpenAI API key here

# Loop to listen and process user input (will run 10 times)
for i in range(10):
    text = "hi"  # Default value for text in case speech recognition fails
    # Using microphone to capture audio from the user
    with sr.Microphone() as source:
        print("Please speak something...")
        # Listen for audio and store it
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio)
            print("You said: " + text)  # Print the recognized text
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
            continue  # Skip to the next iteration if speech is not recognized
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            continue  # Skip to the next iteration if the request fails
    
    # If the recognized text is "exit", break out of the loop
    if text.lower() == "exit":
        break
    # Send the recognized text to OpenAI's GPT-4 model for a response
    completion = openai.ChatCompletion.create(
        model="gpt-4o",  # Model name for 
        messages=[  {"role": "user", "content": text} ]
    )
    # Extract the response from the model's choices
    message_content = completion.choices[0].message['content']
    # Speak the response aloud using the pyttsx3 engine
    engine.say(message_content)
    engine.runAndWait()
    # Print the response from GPT-4 in the console
    print("ChatGPT: ", message_content)
