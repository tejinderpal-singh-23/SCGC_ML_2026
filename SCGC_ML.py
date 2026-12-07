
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
st.write('Self compacting geopolymer concrete properties predictor:')
FAsh=st.number_input('Fly ash content in kg/cum')
GGBS=st.number_input('GGBS content in kg/cum')
GGBSbPr=(GGBS/(GGBS+FAsh))
st.write("GGBS/Total Precursor:"+ str(GGBSbPr) + "(Recommended 0.2 to 0.6)")
SS=st.number_input('Sodium silicate solution content in kg/cum')
SSS=st.number_input('Percentage solids in sodium silicate solution (Range 0.2 to 0.6)')
SH=st.number_input('Sodium hydroxide solution content in kg/cum')
AlbPr=((SS+SH)/(FAsh+GGBS))
st.write("Alkali/Precursor:"+ str(AlbPr) + "(Recommended 0.55 to 0.7)")
SSbSH=(SS/SH)
st.write("Sodium Silicate/Sodium Hydroxide:"+ str(SSbSH) + "(1.5 to 3)")
M=st.number_input('Sodium hydroxide solution Molarity in Moles/lt (Range 8 to 16)')
FAgg=st.number_input('Fine Aggregates content in kg/cum')
CAgg=st.number_input('Coarse Aggregates content in kg/cum')
FAbCA=(FAgg/CAgg)
st.write("Fine Aggregates/Coarse Aggregates:"+ str(FAbCA) + "(Recommended 0.9 to 1.1)")
Water=st.number_input('Water contnet in kg/cum')
WbS=(Water+(M/3330)*SH+SS*SSS)/(FAsh+GGBS+(1-(M/3330))*SH+SSS*SS)
st.write("Water/Solids:"+ str(WbS) + "(Recommended 0.28 to 0.35)")
st.write("here water includes extra water and water in activator, and solids include precursors as well as solids in activator")
Spz=st.number_input('Superplasticizer content in kg/cum')
SpbPr=(Spz/(FAsh+GGBS))
st.write("Superplasticizer/Precursor:"+ str(SpbPr) + "(Recommended 0.01 to 0.08)")

if st.button('Predict properties'):
  Pr=(GGBS+FAsh)
  input1 = [Pr,GGBSbPr,AlbPr,SSbSH,M,FAbCA,WbA,SpbPr]
  input1 = np.array(input1).reshape(1, -1)
  SFV = SF.predict(input1)
  T500V= T500.predict(input1)
  VFV = VF.predict(input1)
  LBV = LB.predict(input1)
  CSV = CS.predict(input1)
  STSV = STS.predict(input1)
  FSV = FS.predict(input1)
  WAV = WA.predict(input1)
  ERV = ER.predict(input1)

  st.write("Predcited compressive strength is:"+ str(CSV) + "MPa")

  if 520<SFV<670:
    st.write("The concrete is likely to fall in EFNARC-SF1 Slump flow class (Slump flow value between 520mm to 700mm.)")
  else:
      if 670<SFV<870:
        st.write("The concrete is likely to fall in EFNARC-SF2 Slump flow class (Slump flow value between 640mm to 800mm.)")
      else:
        if 770<SFV<900:
          st.write("The concrete is likely to fall in EFNARC-SF3 Slump flow class (Slump flow value between 740mm to 900mm.)")
        else:
          if SFV>900:
             st.write("The slump flow of concrete is expected to be higher than EFNARC-SF3 class, no class defined.")
          else:
             st.write("The slump flow of concrete is expected lesser than EFNARC-SF1 class. The concrete might not be self compacting.")

  if 0<VFV<8.5:
    st.write("The concrete is likely to fall in EFNARC-VF1 V-funnel class (V-funnel time <10s.)")
  else:
      if 8.5<VFV<27:
        st.write("The concrete is likely to fall in EFNARC-VF2 V-funnel class (V-funnel time between 7s to 27s.)")
      else:
        if VFV>27:
          st.write("The concrete is likely to take V-Funnel time more than 27s (beyond EFNARC-VF2 class).")
        else:
          st.write("Error: V-Funnel time could not be predicted.")
  st.write("Rough prediction of T500 time:"+str(LBV)+"s")
  st.write("Rough prediction of T500 time:"+str(T500V)+"s")
  st.write("Predcited compressive strength is:"+ str(CSV) + "MPa")
  st.write("Predcited split tensile strength is:"+ str(STSV) + "MPa")
  st.write("Predcited flexural strength is:"+ str(FSV) + "MPa")
  st.write("Predcited water absorption is:"+ str(WAV) + "%")
  st.write("Predcited electrical resistivity is:"+ str(ERV) + "k ohm-cm")



st.write("Note:  The predicted values are based on machine learning models deveoped by the author. "
         "The research is in initial stages and the values are just for giving a rough idea of the properties of Self Compacting Recycled Aggregate Concretes."
         " The results shall not be considered as final and experimental assessment of properties shall be done in practice.")
image1=Image.open('developed2.png')
st.image(image1)
