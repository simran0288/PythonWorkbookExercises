#ask user for number of widgets and gizmos
widgets = int(input("Enter number of widgets: "))
gizmos = int(input("Enter number of gizmos: "))
#compute and display the total weight of parts widget = 75 grams, gizmos = 112 grams
widgetWeight = widgets*75
gizmosWeight = gizmos*112
print("Weight of widgets = ", widgetWeight, "grams", "\n""Weight of Gizmos = ", gizmosWeight,"grams", "\n""Total weight = ", widgetWeight+gizmosWeight, "grams")