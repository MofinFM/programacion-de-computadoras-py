from datetime import date

NOMBRE = "Mafer"        #constante por convencion - str
edad = 20               #variable - int
voltaje = 4.2828        #variable - float
activo = True        #variable - bool
hoy = date.today()

print (f"{hoy}\n Buenas tardes ingeniero Hugo, \n para informarle que el volaje de la maquina esta mañana es de {voltaje}, por lo tanto la maquina esta operativa le contacto nuevamente si ocurre un cambio en el volaje.\n Atentamente {NOMBRE}")