import streamlit as st
from pypdf import PdfReader, PdfWriter
from io import BytesIO
import zipfile

# -------------------------------------
# PAGE CONFIG
# -------------------------------------

st.set_page_config(
    page_title="PDF Merger & Splitter Pro",
    page_icon="📄",
    layout="wide"
)

# -------------------------------------
# HEADER
# -------------------------------------

st.title("📄 PDF Merger & Splitter Pro")
st.markdown("Merge, Split, Extract, Rotate and Protect PDF files.")

st.divider()

# -------------------------------------
# SIDEBAR
# -------------------------------------

tool = st.sidebar.selectbox(
    "Choose Tool",
    [
        "Merge PDFs",
        "Split PDF",
        "Extract Pages",
        "Rotate Pages",
        "Password Protect PDF"
    ]
)

# -------------------------------------
# MERGE PDFS
# -------------------------------------

if tool == "Merge PDFs":

    st.header("📚 Merge Multiple PDFs")

    uploaded_files = st.file_uploader(
        "Upload PDF Files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        if st.button("Merge PDFs"):

            writer = PdfWriter()

            for pdf_file in uploaded_files:
                reader = PdfReader(pdf_file)

                for page in reader.pages:
                    writer.add_page(page)

            output = BytesIO()
            writer.write(output)
            output.seek(0)

            st.success("PDFs merged successfully!")

            st.download_button(
                "⬇ Download Merged PDF",
                output,
                file_name="merged.pdf",
                mime="application/pdf"
            )

# -------------------------------------
# SPLIT PDF
# -------------------------------------

elif tool == "Split PDF":

    st.header("✂ Split PDF")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        reader = PdfReader(uploaded_pdf)
        total_pages = len(reader.pages)

        st.info(f"Total Pages: {total_pages}")

        pages_per_file = st.number_input(
            "Pages per Split File",
            min_value=1,
            value=1
        )

        if st.button("Split PDF"):

            zip_buffer = BytesIO()

            with zipfile.ZipFile(
                zip_buffer,
                "w",
                zipfile.ZIP_DEFLATED
            ) as zip_file:

                part = 1

                for start in range(
                    0,
                    total_pages,
                    pages_per_file
                ):

                    writer = PdfWriter()

                    end = min(
                        start + pages_per_file,
                        total_pages
                    )

                    for page_num in range(start, end):
                        writer.add_page(
                            reader.pages[page_num]
                        )

                    pdf_buffer = BytesIO()
                    writer.write(pdf_buffer)

                    zip_file.writestr(
                        f"split_part_{part}.pdf",
                        pdf_buffer.getvalue()
                    )

                    part += 1

            zip_buffer.seek(0)

            st.success("PDF split successfully!")

            st.download_button(
                "⬇ Download ZIP",
                zip_buffer,
                file_name="split_pdfs.zip",
                mime="application/zip"
            )

# -------------------------------------
# EXTRACT PAGES
# -------------------------------------

elif tool == "Extract Pages":

    st.header("📑 Extract Specific Pages")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        reader = PdfReader(uploaded_pdf)

        total_pages = len(reader.pages)

        st.info(f"Total Pages: {total_pages}")

        pages = st.text_input(
            "Enter pages (Example: 1,3,5,7)"
        )

        if st.button("Extract Pages"):

            try:

                selected_pages = [
                    int(x.strip()) - 1
                    for x in pages.split(",")
                ]

                writer = PdfWriter()

                for page_num in selected_pages:

                    if 0 <= page_num < total_pages:
                        writer.add_page(
                            reader.pages[page_num]
                        )

                output = BytesIO()
                writer.write(output)
                output.seek(0)

                st.success("Pages extracted!")

                st.download_button(
                    "⬇ Download Extracted PDF",
                    output,
                    file_name="extracted_pages.pdf",
                    mime="application/pdf"
                )

            except:
                st.error("Invalid page numbers.")

# -------------------------------------
# ROTATE PDF
# -------------------------------------

elif tool == "Rotate Pages":

    st.header("🔄 Rotate PDF Pages")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        angle = st.selectbox(
            "Rotation Angle",
            [90, 180, 270]
        )

        if st.button("Rotate PDF"):

            reader = PdfReader(uploaded_pdf)

            writer = PdfWriter()

            for page in reader.pages:
                page.rotate(angle)
                writer.add_page(page)

            output = BytesIO()

            writer.write(output)

            output.seek(0)

            st.success("PDF rotated successfully!")

            st.download_button(
                "⬇ Download Rotated PDF",
                output,
                file_name="rotated.pdf",
                mime="application/pdf"
            )

# -------------------------------------
# PASSWORD PROTECTION
# -------------------------------------

elif tool == "Password Protect PDF":

    st.header("🔐 Password Protect PDF")

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if uploaded_pdf and password:

        if st.button("Protect PDF"):

            reader = PdfReader(uploaded_pdf)

            writer = PdfWriter()

            for page in reader.pages:
                writer.add_page(page)

            writer.encrypt(password)

            output = BytesIO()

            writer.write(output)

            output.seek(0)

            st.success("PDF protected successfully!")

            st.download_button(
                "⬇ Download Protected PDF",
                output,
                file_name="protected.pdf",
                mime="application/pdf"
            )

# -------------------------------------
# FOOTER
# -------------------------------------

st.divider()

st.caption(
    "PDF Merger & Splitter Pro • Built with Python & Streamlit"
)