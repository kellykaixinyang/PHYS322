import numpy as np
import re
import math

int_time = 1 #seconds
coin_time = 20 * 10**(-9) #seconds

def extract_data(filename):
    with open("/Users/kellyyanggoingharvard/Desktop/" + filename, "r") as f:
        text = f.read()

    rate1 = list(map(int, re.findall(r"rate1\s*=\s*(\d+)", text)))
    rate2 = list(map(int, re.findall(r"rate2\s*=\s*(\d+)", text)))
    uncorrected = list(map(int, re.findall(r"coincidences\s*=\s*(\d+)", text)))

    return rate1, rate2, uncorrected

def corrected_counts(rate1, rate2, uncorrected):
    corrected = []
    for i in range(0,len(uncorrected)):
        corrected.append(uncorrected[i] - math.floor(coin_time * int_time * rate1[i] * rate2[i] + 0.5))
    return corrected

def Ecorr(c_1,c_2,c_3,c_4):
    return (c_1 + c_4 - c_2 - c_3)/(c_1 + c_2 + c_3 + c_4)

def deltaEcorr(c_1,c_2,c_3,c_4, int_time):
    N = c_1 + c_2 + c_3 + c_4
    return 2*np.sqrt((c_1 + c_4)*(c_2 + c_3) / (int_time * N ** 3))

def Scorr(corrected):
    return (Ecorr(corrected[0],corrected[2],corrected[8],corrected[10]) 
            + Ecorr(corrected[4],corrected[6],corrected[12],corrected[14])
             - Ecorr(corrected[1],corrected[3],corrected[9],corrected[11]) 
             + Ecorr(corrected[5],corrected[7],corrected[13],corrected[15]))

def Sbarcorr(corrected):
    return (Ecorr(corrected[0],corrected[2],corrected[8],corrected[10]) 
            - Ecorr(corrected[4],corrected[6],corrected[12],corrected[14])
             - Ecorr(corrected[1],corrected[3],corrected[9],corrected[11]) 
             - Ecorr(corrected[5],corrected[7],corrected[13],corrected[15]))

def deltaScorr(corrected):
    return np.sqrt(deltaEcorr(corrected[0],corrected[2],corrected[8],corrected[10],int_time)**2 + 
                   deltaEcorr(corrected[4],corrected[6],corrected[12],corrected[14],int_time)**2 + 
                   deltaEcorr(corrected[1],corrected[3],corrected[9],corrected[11],int_time)**2 + 
                   deltaEcorr(corrected[5],corrected[7],corrected[13],corrected[15],int_time)**2)

# Calculate S and its uncertainty for entangled data

# 1) Extract entangled data
rate1_1, rate2_1, uncorrected_1 = extract_data("CHSHmeasurement_22.txt")
# 2) Calculate corrected counts
corrected_1 = corrected_counts(rate1_1,rate2_1,uncorrected_1)
print(corrected_1)
# 3) Calculate S/S_bar and its uncertainty (same uncertainty)
S_1_abs = math.fabs(Scorr(corrected_1))
S_bar_1_abs = math.fabs(Sbarcorr(corrected_1))
deltaS_1 = deltaScorr(corrected_1)

if S_1_abs >= S_bar_1_abs:
    print("Entangled data: S = {:.3f} ± {:.3f}".format(S_1_abs, deltaS_1))
else:
    print("Entangled data: S = {:.3f} ± {:.3f}".format(S_bar_1_abs, deltaS_1))
