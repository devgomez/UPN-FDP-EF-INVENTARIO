Algoritmo Inventario_Mini
	
    Definir opcion Como Entero
    Definir id, stock Como Entero
    Definir nombre Como Cadena
    Definir precio Como Real
    Definir fechaVencimiento Como Cadena
	
    Escribir "Cargando datos desde inventario_mini_a.txt..."
	
    Repetir		
        Escribir "1. Registrar"
        Escribir "2. Reportes"
        Escribir "3. Salir"
        Escribir "Seleccione una opción:"
        Leer opcion		
        Segun opcion Hacer			
            1:
                Escribir "Ingrese ID:"
                Leer id
                Escribir "Ingrese Nombre:"
                Leer nombre
                Escribir "Ingrese Stock:"
                Leer stock
                Escribir "Ingrese Precio:"
                Leer precio
                Escribir "Ingrese Fecha de Vencimiento (aaaa-mm-dd):"
                Leer fechaVencimiento
				
                Escribir "Producto registrado correctamente"				
                Escribir "Guardando en inventario_mini_a.txt..."				
            2:
                Escribir "Generando reportes..."				
                Si stock < 10 Entonces
                    Escribir "Alerta: Stock Crítico"
                FinSi				
                Escribir "Verificar productos próximos a vencer (<30 días)"				
        FinSegun		
    Hasta Que opcion = 3	
    Escribir "Programa finalizado"	
FinAlgoritmo