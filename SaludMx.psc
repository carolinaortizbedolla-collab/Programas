Algoritmo SaludMx
		Definir opcion Como Entero
		
		Escribir "Bienvenido a SaludMx"
		Escribir "Seleccione una opción:"
		Escribir "1. Padres Primerizos"
		Escribir "2. Adultos Mayores"
		Leer opcion
		
		Segun opcion Hacer
			1:
				Escribir "=== Padres Primerizos ==="
				Escribir "Esquema de vacunación"
				Escribir "0 meses: BCG y Hepatitis B"
				Escribir "2 meses: Hexavalente"
			2:
				Escribir "=== Adultos Mayores ==="
				Escribir "Orientación médica"
				Escribir "Tomar suficiente agua"
				Escribir "Realizar actividad física"
			De Otro Modo:
				Escribir "Opción no válida"
		FinSegun
	FinAlgoritmo
	