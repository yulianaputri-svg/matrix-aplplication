import streamlit as st
import numpy as np

st.title("Matrix Transformation Application")

st.write("""
Aplikasi ini digunakan untuk melakukan transformasi matriks 2D, mencakup:
- **Translation**
- **Scaling**
- **Rotation**
- **Shearing**
- **Reflection**
""")

# Input vektor
st.subheader("Input Vektor (x, y)")
x = st.number_input("x", value=1.0)
y = st.number_input("y", value=1.0)

vector = np.array([[x], [y]])

# Pilih operasi transformasi
st.subheader("Pilih Jenis Transformasi")
operation = st.selectbox(
    "Transformasi:",
    ["Translation", "Scaling", "Rotation", "Shearing", "Reflection"]
)

# Matriks transformasi
transform_matrix = None

if operation == "Translation":
    st.subheader("Parameter Translation")
    tx = st.number_input("Shift x (Tx)", value=1.0)
    ty = st.number_input("Shift y (Ty)", value=1.0)

    st.write("Hasil setelah translasi:")
    result = np.array([[x + tx], [y + ty]])

elif operation == "Scaling":
    st.subheader("Parameter Scaling")
    sx = st.number_input("Scale x (Sx)", value=1.0)
    sy = st.number_input("Scale y (Sy)", value=1.0)

    transform_matrix = np.array([[sx, 0],
                                 [0, sy]])

elif operation == "Rotation":
    st.subheader("Parameter Rotation")
    angle = st.number_input("Angle (derajat)", value=0.0)
    rad = np.radians(angle)

    transform_matrix = np.array([[np.cos(rad), -np.sin(rad)],
                                 [np.sin(rad),  np.cos(rad)]])

elif operation == "Shearing":
    st.subheader("Parameter Shearing")
    shx = st.number_input("Shear x", value=0.0)
    shy = st.number_input("Shear y", value=0.0)

    transform_matrix = np.array([[1, shx],
                                 [shy, 1]])

elif operation == "Reflection":
    st.subheader("Pilih Sumbu Reflect")
    axis = st.selectbox("Refleksi terhadap:", ["Sumbu X", "Sumbu Y", "Origin"])

    if axis == "Sumbu X":
        transform_matrix = np.array([[1, 0],
                                     [0, -1]])
    elif axis == "Sumbu Y":
        transform_matrix = np.array([[-1, 0],
                                     [0, 1]])
    elif axis == "Origin":
        transform_matrix = np.array([[-1, 0],
                                     [0, -1]])

# Jika transformasi NON-TRANSLASI
if operation != "Translation":
    result = np.dot(transform_matrix, vector)
    st.write("### Matriks Transformasi:")
    st.write(transform_matrix)

st.write("### Vektor Hasil (x', y'):")
st.write(result)
