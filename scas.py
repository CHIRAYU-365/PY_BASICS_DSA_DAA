def recommend_crop(temp,rain,ph):
    if rain>150 and temp>25 and ph>=5.5 and ph<=7.5:
        return "Rice"
    if rain<100 and temp<25 and ph>=6 and ph<=7.5:
        return "Wheat"
    if rain>=100 and temp>=20 and ph>=5.5 and ph<=7:
        return "Maize"
    if rain<80 and temp>20 and ph>=6 and ph<=8:
        return "Millet"
    return "No suitable crop found"

def irrigation_need(rain):
    if rain>150: return "Low"
    if rain>80: return "Medium"
    return "High"

def fertilizer(ph):
    if ph<5.5: return "Apply Lime"
    if ph>7.5: return "Apply Gypsum"
    return "Balanced NPK"

def main():
    print("="*60)
    print(" SMART CROP ADVISORY SYSTEM ")
    print("="*60)
    try:
        temp=float(input("Temperature (°C): "))
        rain=float(input("Rainfall (mm): "))
        ph=float(input("Soil pH: "))
    except:
        print("Invalid input")
        return
    crop=recommend_crop(temp,rain,ph)
    irrigation=irrigation_need(rain)
    fert=fertilizer(ph)
    print("\nAdvisory Report")
    print("-"*40)
    print("Recommended Crop :",crop)
    print("Irrigation Level :",irrigation)
    print("Fertilizer Advice:",fert)

if __name__=="__main__":
    main()
