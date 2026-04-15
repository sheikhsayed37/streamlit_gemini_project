import streamlit as st
from api_calling import note_genarator,audio_transcription,quize_genarator
from PIL import Image 
st.title("Not Summary and Quize Genarator")
st.markdown("Upload at least three images to make Summary and Quize Genarator")
st.divider()

# sidebar 
with st.sidebar:
    st.header("Controls")
    # images part 
    images=st.file_uploader("upload three images",
                            type=["jpg","jpeg","png"],
                            accept_multiple_files=True)
    pil_images=[]
   
    if images:
        if len(images)>3:
            st.error("max images upload 3 possible")
        else:
            for img in images:
               pil_img=Image.open(img)
               pil_images.append(pil_img)
               
            col=st.columns(len(images))
            st.subheader("Your uoloaded images")
            for i,img in enumerate(images):
                with col[i]:
                    st.image(images)    
# difficulty part

    select_option=st.selectbox("select your difficulty",
                               ("Easy","Medium","Hard"),index=None)
    #if select_option:
     #   st.markdown(f"you selected option **{select_option}** as difficulty")
    #else:
        #st.error("at least select one difficulty")

    pressed=st.button("Click the button to initiate AI",type="primary")


#main page
if pressed:
    if not images:
        st.error("Please upload an image")
    if not select_option:
        st.error("Please select one option")
    
    if images and select_option:
        #note
        with st.container(border=True):
            st.subheader("Your note")

            with st.spinner("AI is writting for you"):
               note_genarated=note_genarator(pil_images)
               st.markdown(note_genarated)# it will replaced by api call

        #audio trancription

        with st.container(border=True):
            st.subheader("topic based audio")

            with st.spinner("Gnerating your audio"):
               note_genarated=note_genarated.replace(":","")
               note_genarated=note_genarated.replace("#","")
               note_genarated=note_genarated.replace("@","")
               note_genarated=note_genarated.replace(".","")
               note_genarated=note_genarated.replace("`","")
               note_genarated = note_genarated.replace("•", "")
               note_genarated = note_genarated.replace("●", "")
               note_genarated = note_genarated.replace("○", "")

               audio_transcript=audio_transcription(note_genarated)
               st.audio(audio_transcript)

        #quize  
        with st.container(border=True):

            st.subheader(f"Quize option {select_option} as difficulty")

            with st.spinner("generating quizess"):
                quizess=quize_genarator(pil_images,select_option)
                st.markdown(quizess)  # it will replaced by api call      
    


    
