print("Welcome to the house inspection app!")
address=input("Address is:\n")


print("\n\ninspect the bathroom first\n")
clean_bath=input("Is the Bathroom clean? yes or no\n")
if clean_bath.lower() == "no":
    clean_bath="fail"
    notes_bath1=input("additional notes:\n")
    clean_bath = clean_bath + " " + notes_bath1
elif clean_bath.lower() == "yes":
    clean_bath="pass"
else:
    print("invalid result")
    clean_bath=input("new answer:(fail or pass)")
mould_bath=input("Is there mould? yes or no\n")
if mould_bath.lower() == "yes":
    mould_bath="fail"
    notes_bath2=input("additional notes:\n")
    mould_bath = mould_bath +" "+ notes_bath2
elif mould_bath.lower() == "no":
    mould_bath="pass"
else:
    print("invalid result")
    mould_bath=input("new answer:(fail or pass)")
plumb_bath=input("Is the plumbing working? yes or no\n")
if plumb_bath.lower() == "no":
    plumb_bath="fail"
    notes_bath3=input("additional notes:\n")
    plumb_bath = plumb_bath +" "+ notes_bath3
elif plumb_bath.lower() == "yes":
    plumb_bath="pass"
else:
    print("invalid result")
    plumb_bath=input("new answer:(fail or pass)")


print("\n\nnow inspect the kitchen\n")
clean_kit=input("Is the Kitchen clean? yes or no\n")
if clean_kit.lower() == "no":
    clean_kit = "fail"
    notes_kit1=input("additional notes:\n")
    clean_kit=clean_kit+" "+notes_kit1
elif clean_kit.lower() == "yes":
    clean_kit = "pass"
else:
    print("invalid result")
    clean_kit=input("new answer:(fail or pass)")
leak_kit=input("Are there any leaks? yes or no\n")
if leak_kit.lower() == "yes":
    leak_kit="fail"
    notes_kit2=input("additional notes:\n")
    leak_kit=leak_kit+" "+notes_kit2
elif leak_kit.lower()=="no":
    leak_kit="pass"
else:
    print("invalid result")
    leak_kit=input("new answer:(fail or pass)")
safe_kit=input("Are the appliances safe? yes or no\n")
if safe_kit.lower()=="no":
    safe_kit="fail"
    notes_kit3=input("additional notes:\n")
    safe_kit=safe_kit+" "+notes_kit3
elif safe_kit.lower()=="yes":
    safe_kit="pass"
else:
    print("invalid result")
    safe_kit=input("new answer:(fail or pass)")


print("\n\nnow inspect the living room\n")
clean_liv=input("Is the Living Room clean? yes or no\n")
if clean_liv.lower() == "no":
    clean_liv = "fail"
    notes_liv1=input("additional notes:\n")
    clean_liv+clean_liv+" "+notes_liv1
elif clean_liv.lower() == "yes":
    clean_liv = "pass"
else:
    print("invalid result")
    clean_liv=input("new answer:(fail or pass)")
safe_liv=input("Are the windows safe? yes or no\n")
if safe_liv.lower() == "no":
    safe_liv = "fail"
    notes_liv2=input("additional notes:\n")
    safe_liv=safe_liv+" "+notes_liv2
elif safe_liv.lower() == "yes":
    safe_liv = "pass"
else:
    print("invalid result")
    safe_liv=input("new answer:(fail or pass)")
heat_liv=input("Does the heating work? yes or no\n")
if heat_liv.lower() == "no":
    heat_liv = "fail"
    notes_liv3=input("additional notes:\n")
    heat_liv=heat_liv+" "+notes_liv3
elif heat_liv.lower() == "yes":
    heat_liv = "pass"
else:
    print("invalid result")
    heat_liv=input("new answer:(fail or pass)")


print("\n\nnow inspect the bedroom\n")
clean_bed=input("Is the Bedroom clean? yes or no\n")
if clean_bed.lower() == "no":
    clean_bed = "fail"
    notes_bed1=input("additional notes:\n")
    clean_bed=clean_bed+" "+notes_bed1
elif clean_bed.lower() == "yes":
    clean_bed = "pass"
else:
    print("invalid result")
    clean_bed=input("new answer:(fail or pass)")
light_bed=input("Do the lights work? yes or no\n")
if light_bed.lower() == "no":
    light_bed = "fail"
    notes_bed2=input("additional notes:\n")
    light_bed=light_bed+" "+notes_bed2
elif light_bed.lower() == "yes":
    light_bed = "pass"
else:
    print("invalid result")
    light_bed=input("new answer:(fail or pass)")
fire_bed=input("Is there a smoke alarm nearby? yes or no\n")
if fire_bed.lower() == "no":
    fire_bed = "fail"
    notes_bed3=input("additional notes:\n")
    fire_bed=fire_bed+" "+notes_bed3
elif fire_bed.lower() == "yes":
    fire_bed = "pass"
else:
    print("invalid result")
    fire_bed=input("new answer:(fail or pass)")


print("\n\n\n\noverall review:\n")
print("Address is: " + address)
print("\n\nBathroom cleanliness: "+str(clean_bath)+"\nBathroom mould: "+str(mould_bath)+"\nPlumbing status: "+str(plumb_bath))
print("\n\nKitchen cleanliness: "+str(clean_kit)+"\nKitchen leaks: "+str(leak_kit)+"\nAppliances safety: "+str(safe_kit))
print("\n\nLiving room cleanliness: "+str(clean_liv)+"\nWindow safety: "+str(safe_liv)+"\nHeating status: "+str(heat_liv))
print("\n\nBedroom cleanliness: "+str(clean_bed)+"\nLights status:"+str(light_bed)+"\nSmoke alarm status: "+str(fire_bed))
