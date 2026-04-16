import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image


st.title('Note Summary and Quiz Generator')
st.markdown('Upload upto three images to generate Note summaries and Quizzes.')
st.divider()

with st.sidebar:
    st.header('Controls')
    
    # File uploader for images
    
    images = st.file_uploader('Upload the photos of your notes here', type=['jpg', 'jpeg', 'png'], accept_multiple_files=True, key='file_uploader')
    
    if images:
        if len(images) > 3:
            st.error('Please upload a maximum of three images.')
        else:
            st.subheader('Your Uploaded Images')    
            
            col = st.columns(len(images))

            for i, img in enumerate(images):
                col[i].image(img, caption=f'Image {i+1}')
            st.success(f'{len(images)} image(s) uploaded successfully!')
     
    # difficulty level selection
    
    selected_option = st.selectbox('Select the difficulty level for the quiz', ['Easy', 'Medium', 'Hard'], index=None )
    pressed= st.button('Generate', type='primary')
    

if pressed:
    if not images:
        st.error('Please upload at least one image to generate the summary and quiz.')
    if not selected_option:
        st.error('Please select a difficulty level for the quiz.')
        
    if images and selected_option:
        #convert to pil images
        pil_images = [Image.open(image) for image in images]
        # note section
        with st.container(border = True):
            st.subheader('Note Summary')
            with st.spinner('Generating notes...'):
                generated_notes = note_generator(pil_images)
                st.text(generated_notes)
        
         # audio section
        
        with st.container(border = True):
            st.subheader('Audio Transcription')
            with st.spinner('Generating audio transcription...'):
                generated_notes = generated_notes.replace('#', '').replace('*', '').replace('-', '')
                audio_buffer = audio_transcription(generated_notes)
                st.audio(audio_buffer, format='audio/mp3')
            
              
        # quiz section
        with st.container(border = True):
            st.subheader(f'Quiz - {selected_option} Level')
            with st.spinner('Generating quizzes...'):
                quizzes = quiz_generator(pil_images, selected_option)
                if 'Answers:' in quizzes:
                    question_part, answer_part = quizzes.split('Answers:', 1)
                    st.markdown(question_part)
                    with st.expander('Show answers'):
                        st.markdown('**Answers:**' + answer_part)
                else:
                    st.markdown(quizzes)   