distance = float(input ("відстань (км):"))
speed = float(input ("(км/ч)") )
hours = distance/speed 
minutes = hours*60

print ("час в годинах (год)",round(hours, 2))
print ("time in minutes (min)",round(minutes, 2))
