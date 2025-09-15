from math import log2

fPlus  = 5
fMinus = 2

total_plus = 29
total_minus = 21
total_count = total_plus + total_minus

while True:

    fPlus, fMinus = map(int, input().split())
    ePlus  = (fPlus + fMinus) * (total_plus/total_count)
    eMinus = (fPlus + fMinus) * (total_minus/total_count)

    d1 = 0 if fPlus  == 0 else fPlus  * log2(fPlus/ePlus)
    d2 = 0 if fMinus == 0 else fMinus * log2(fMinus/eMinus)
    R = 2 * (d1 + d2)

    print(f"e+ = {ePlus:.3g}, e- = {eMinus:.3g}")
    print(f"R  = 2({fPlus}log({fPlus}/{ePlus:.3g}) + {fMinus}log({fMinus}/{eMinus:.3g})")
    print(f"R  = {R:.3g}")
    print("-" * 30)