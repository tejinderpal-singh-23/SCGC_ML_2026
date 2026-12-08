
import streamlit as st; from PIL import Image
import joblib
import pandas as pd
import numpy as np
CS = joblib.load('Stack3_CS.joblib')
SF = joblib.load('Stack3_SF.joblib')
T500 = joblib.load('ADA_T500.joblib')
VF =joblib.load('Stack3_VF.joblib')
LB =joblib.load('Stack3_LB.joblib')
STS = joblib.load('Stack3_STS.joblib')
FS = joblib.load('Stack3_FS.joblib')
WA = joblib.load('Stack3_WA.joblib')
ER = joblib.load('Stack3_ER.joblib')
st.markdown(
    """
    <h1 style="
        font-family: 'Times New Roman', Times, serif;
        text-align: center;
        font-size: 36px;
        font-weight: bold;
    ">
        Self-Compacting Geopolymer Concrete Properties Predictor
    </h1>
    """,
    unsafe_allow_html=True
)

# Input parameters
FAsh = st.number_input('Fly ash content in kg/cum', min_value=0.0)
GGBS = st.number_input('GGBS content in kg/cum', min_value=0.0)
# Calculate ratios safely
Pr = FAsh + GGBS
GGBSbPr = GGBS / Pr if Pr > 0 else None
st.write("GGBS/Total Precursor:",
         f"{GGBSbPr:.3f}" if GGBSbPr is not None else "Enter fly ash/GGBS")

SS = st.number_input('Sodium silicate solution content in kg/cum', min_value=0.0)
SSS = st.number_input('Percentage solids in sodium silicate solution (Range 0.2 to 0.6)', min_value=0.0, max_value=1.0)

SH = st.number_input('Sodium hydroxide solution content in kg/cum', min_value=0.0)
M = st.number_input('Sodium hydroxide solution Molarity in Moles/lt (Range 8 to 16)', min_value=0.0)

AlbPr = (SS + SH) / Pr if Pr > 0 else None
SSbSH = SS / SH if SH > 0 else None
st.write("Alkali/Precursor:",
         f"{AlbPr:.3f}" if AlbPr is not None else "Enter fly ash/GGBS")

st.write("Sodium Silicate/Sodium Hydroxide:",
         f"{SSbSH:.3f}" if SSbSH is not None else "Enter sodium hydroxide content")


FAgg = st.number_input('Fine Aggregates content in kg/cum', min_value=0.0)
CAgg = st.number_input('Coarse Aggregates content in kg/cum', min_value=0.0)
FAbCA = FAgg / CAgg if CAgg > 0 else None
st.write("Fine Aggregates/Coarse Aggregates:",
         f"{FAbCA:.3f}" if FAbCA is not None else "Enter coarse aggregate content")

Water = st.number_input('Water content in kg/cum', min_value=0.0)
# Water/Solids ratio
WbS_denominator = (
    FAsh + GGBS
    + (1 - (M / 3330)) * SH
    + SSS * SS
)

WbS_numerator = (
    Water
    + (M / 3330) * SH
    + SS * SSS
)

WbS = (
    WbS_numerator / WbS_denominator
    if WbS_denominator > 0 else None
)


st.write("Water/Solids:",
         f"{WbS:.3f}" if WbS is not None else "Enter valid binder and activator contents")

st.write(
    "Here water includes extra water and water in activator, "
    "and solids include precursors as well as solids in activator."
)
Spz = st.number_input('Superplasticizer content in kg/cum', min_value=0.0)





SpbPr = Spz / Pr if Pr > 0 else None



st.write("Superplasticizer/Precursor:",
         f"{SpbPr:.3f}" if SpbPr is not None else "Enter fly ash/GGBS")



if st.button('Predict properties'):

    # Validate essential inputs
    if Pr <= 0:
        st.error("Please enter a positive value for fly ash and/or GGBS.")
    
    elif SH <= 0:
        st.error("Please enter a positive sodium hydroxide solution content.")
    
    elif CAgg <= 0:
        st.error("Please enter a positive coarse aggregate content.")
    
    elif WbS is None:
        st.error("Invalid water/solids ratio. Please check your input values.")

    else:
        input1 = [
            Pr, GGBSbPr, AlbPr, SSbSH,
            M, FAbCA, WbS, SpbPr
        ]

        input1 = np.array(input1).reshape(1, -1)

        # Predictions converted to scalar values
        SFV = float(SF.predict(input1)[0])
        T500V = float(T500.predict(input1)[0])
        VFV = float(VF.predict(input1)[0])
        LBV = float(LB.predict(input1)[0])
        CSV = float(CS.predict(input1)[0])
        STSV = float(STS.predict(input1)[0])
        FSV = float(FS.predict(input1)[0])
        WAV = float(WA.predict(input1)[0])
        ERV = float(ER.predict(input1)[0])

        st.write("Predicted compressive strength:", CSV, "MPa")

        # EFNARC slump flow classification
        if 520 < SFV < 670:
            st.write("The concrete is likely to fall in EFNARC-SF1 Slump flow class.")
        elif 670 <= SFV < 770:
            st.write("The concrete is likely to fall in EFNARC-SF2 Slump flow class.")
        elif 770 <= SFV <= 900:
            st.write("The concrete is likely to fall in EFNARC-SF3 Slump flow class.")
        elif SFV > 900:
            st.write("The slump flow is higher than EFNARC-SF3 class.")
        else:
            st.write("The slump flow is below EFNARC-SF1 class. The concrete might not be self compacting.")

        # EFNARC V-funnel classification
        if 0 < VFV < 8.5:
            st.write("The concrete is likely to fall in EFNARC-VF1 V-funnel class.")
        elif 8.5 <= VFV <= 27:
            st.write("The concrete is likely to fall in EFNARC-VF2 V-funnel class.")
        elif VFV > 27:
            st.write("The V-funnel time is beyond EFNARC-VF2 class.")
        else:
            st.write("Error: V-funnel time could not be predicted.")

        # Display predicted properties
        st.write("Predicted L-box value:", LBV)
        st.write("Predicted T500 time:", T500V, "s")
        st.write("Predicted compressive strength:", CSV, "MPa")
        st.write("Predicted split tensile strength:", STSV, "MPa")
        st.write("Predicted flexural strength:", FSV, "MPa")
        st.write("Predicted water absorption:", WAV, "%")
        st.write("Predicted electrical resistivity:", ERV, "k ohm-cm")



st.write("Note:  The predicted values are based on machine learning models deveoped by the author. "
         "The research is in initial stages and the values are just for giving a rough idea of the properties of Self Compacting Geopolymer Concretes."
         " The results shall not be considered as final and experimental assessment of properties shall be done in practice.")
image1=Image.open('developed2.png')
st.image(image1)
