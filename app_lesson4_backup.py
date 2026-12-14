import streamlit as st
import pymupdf
import re

# ---------------------------------
# Step 1: Application heading
# ---------------------------------

st.title("Enterprise Knowledge Assistant")
st.write(
    "Upload a PDF document and search for information."
)

# ---------------------------------
# Step 2: Upload PDF
# ---------------------------------

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

# ---------------------------------
# Step 3: Accept user question
# ---------------------------------

question = st.text_input(
    "Ask a question about the document"
)

# ---------------------------------
# Step 4: Search button
# ---------------------------------

if st.button("Search"):

    if uploaded_file is None:
        st.warning("Please upload a PDF document.")

    elif not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            # Read uploaded PDF directly from memory
            document = pymupdf.open(
                stream=uploaded_file.getvalue(),
                filetype="pdf"
            )

            # Extract keywords from question
            stop_words = {
                "what", "when", "where",
                "which", "how", "many",
                "much", "do", "does",
                "is", "are", "the",
                "a", "an", "of", "to"
            }

            words = re.findall(
                r"\b\w+\b",
                question.lower()
            )

            keywords = {
                word for word in words
                if word not in stop_words
            }

            matches = []

            # Search each PDF page
            for page_number, page in enumerate(
                document,
                start=1
            ):
                text = page.get_text()

                # Search each line
                for line in text.splitlines():

                    line_words = set(
                        re.findall(
                            r"\b\w+\b",
                            line.lower()
                        )
                    )

                    score = len(
                        keywords.intersection(line_words)
                    )

                    if score > 0:
                        matches.append(
                            (score, page_number, line)
                        )

            document.close()

            # Display search results
            if not keywords:
                st.warning(
                    "Please enter a more specific question."
                )

            elif matches:
                # Sort by match score
                matches.sort(
                    key=lambda item: item[0],
                    reverse=True
                )

                st.success("Relevant information found!")
                st.subheader("Search Results")

                for score, page_number, line in matches[:5]:
                    st.write(line)

                    st.caption(
                        f"Source: {uploaded_file.name} | "
                        f"Page: {page_number} | "
                        f"Match score: {score}"
                    )

                    st.divider()

            else:
                st.info(
                    "No matching information found."
                )

        except Exception:
            st.error(
                "Unable to read the PDF. "
                "Please check that it is a valid document."
            )


#--------------------------------------------#
"""
import streamlit as st

st.title("Enterprise Knowledge Assistant")
st.write("Welcome to my first Python web application!")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write("Hello,", name)
 """



#--------------------------------------------#
"""project = "enterprise knowledge assistant"
language = "python"
version = "1"
print("project:" ,project)
print("programming language:" ,language)
print("application version:" ,version)
name = "sai"
print("developer:", name)
print("project: enterprise RAG assistant") """





