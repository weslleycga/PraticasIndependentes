# Prática 2 - Conversor de tempo
# Recebe uma quantidade de segundos e mostra em horas, minutos e segundos.

total_segundos = int(input("Digite a quantidade de segundos: "))

horas = total_segundos // 3600            # 1 hora = 3600 segundos
minutos = (total_segundos % 3600) // 60   # o que sobra das horas, dividido em minutos
segundos = total_segundos % 60            # o que sobra dos minutos

print(f"{total_segundos} segundos = {horas}h {minutos}min {segundos}s")
