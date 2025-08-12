import pyttsx3

def create_audiobook(input_text_file, output_audio_file):
    try:
        # Initialize the text-to-speech engine
        engine = pyttsx3.init()

        # Set properties (optional)
        engine.setProperty('rate', 125)  # Speed of speech
        engine.setProperty('volume', 1)  # Volume (0.0 to 1.0)

        # Read the text from the file
        with open(input_text_file, 'r', encoding='utf-8') as file:
            text = file.read()

        # Save the speech to an audio file
        engine.save_to_file(text, output_audio_file)

        # Run the engine to process and save the file
        engine.runAndWait()

        print(f"Audiobook created successfully: {output_audio_file}")

    except FileNotFoundError:
         print(f"Error: The file '{input_text_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
if __name__ == "__main__":
    input_file = r"C:\project\example.txt"  # Replace with your text file path
    output_file = "audiobook.mp3"  # Replace with desired output file path
    create_audiobook(input_file, output_file)
    
